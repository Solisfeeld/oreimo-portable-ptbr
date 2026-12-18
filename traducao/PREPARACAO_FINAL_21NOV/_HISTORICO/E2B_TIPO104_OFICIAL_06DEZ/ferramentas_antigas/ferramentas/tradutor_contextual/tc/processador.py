"""Processador de lotes com checkpoint, retomada e gravação atômica.

Arquivos de trabalho (todos ao lado da SAÍDA; a ENTRADA nunca é gravada):
  SAIDA                       TSV traduzido (regenerado a partir da entrada + checkpoint a cada lote)
  SAIDA.checkpoint.jsonl      diário de resultados (1 JSON por linha, fsync a cada unidade; o último vence)
  SAIDA.trabalho.json         parâmetros da execução (entrada, perfil, provedor, modelo…) para `retomar`
  SAIDA.erros.jsonl           registro técnico de falhas (provedor, validação, exceções)
  SAIDA.relatorio.json        cobertura e listas de pendências/avisos
  SAIDA.backups/              cópias anteriores do TSV de saída
  SAIDA.lock                  trava contra duas execuções simultâneas na mesma saída
"""
from __future__ import annotations

import datetime as dt
import fcntl
import json
import os
import time
import traceback
from dataclasses import dataclass, field
from pathlib import Path

from . import codigos as cod
from . import contexto as ctxmod
from . import revisao, validador, verificador
from .perfis import Perfil
from .planilha import Planilha, gravar_atomico, sha
from .provedores import ErroProvedor, Provedor  # noqa: F401

TRADUZIDA, PENDENTE = "traduzida", "pendente"


def agora() -> str:
    return dt.datetime.now().isoformat(timespec="seconds")


class Checkpoint:
    def __init__(self, caminho: str | Path):
        self.caminho = Path(caminho)
        self.registros: dict[str, dict] = {}
        self.descartadas = 0
        if self.caminho.exists():
            with open(self.caminho, encoding="utf-8") as f:
                for lin in f:
                    lin = lin.strip()
                    if not lin:
                        continue
                    try:
                        r = json.loads(lin)
                    except json.JSONDecodeError:
                        self.descartadas += 1      # linha final truncada por interrupção: ignorada
                        continue
                    self.registros[r["chave"]] = r

    def registrar(self, r: dict) -> None:
        self.caminho.parent.mkdir(parents=True, exist_ok=True)
        dados = (json.dumps(r, ensure_ascii=False) + "\n").encode("utf-8")
        fd = os.open(self.caminho, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
        try:
            # se a última gravação foi interrompida no meio, começa numa linha nova
            if os.fstat(fd).st_size:
                with open(self.caminho, "rb") as f:
                    f.seek(-1, os.SEEK_END)
                    if f.read(1) != b"\n":
                        os.write(fd, b"\n")
            os.write(fd, dados)
            os.fsync(fd)
        finally:
            os.close(fd)
        self.registros[r["chave"]] = r


@dataclass
class Opcoes:
    limite: int | None = None            # máximo de unidades a processar nesta execução
    tamanho_lote: int = 10               # unidades entre gravações do TSV de saída
    refazer: bool = False                # retraduz unidades já traduzidas pelo programa
    repetir_pendentes: bool = False      # tenta de novo pendências não transitórias
    tentativas_rede: int = 3
    tentativas_validacao: int = 2        # pedidos ao provedor por unidade quando a resposta é inválida
    estado_traduzida: str = "AGUARDANDO REVISÃO"
    marcar_observacoes: bool = True
    estilo: str = ""
    vizinhos: int = 2
    filtro: set[str] | None = None       # só estas chaves
    pausa: float = 0.0
    receita: str | None = None           # receita de prompt (None = a do provedor; ver prompt.RECEITAS)
    blocos: str = "segmentar"            # "segmentar" (bloco alinhado à frase é traduzido sozinho) | "tags"
    verificar: tuple = ("heuristicas",)  # verificação linguística: "heuristicas", "bloco"
    segmento_com_linha: bool = True      # segmentos de bloco recebem a linha inteira como contexto
    estrategia: str = "direta"           # "direta" (receita) | "en_pt_revisao_jp" (rascunho EN→PT + revisão pelo JP)
    revisao: str = "sempre"              # en_pt_revisao_jp: "sempre" | "condicional" (só com sinal/código/termo)
    lote_etapas: int = 25                # unidades por rodada de rascunhos antes das revisões (troca de modelo)
    receita_fallback: str = "completo_sem_estilo"   # sem EN válido: rascunho JP→PT com esta receita


@dataclass
class Resultado:
    processadas: int = 0
    traduzidas: int = 0
    pendentes: int = 0
    interrompido: bool = False
    saida: str = ""
    detalhes: list = field(default_factory=list)


class Trava:
    def __init__(self, caminho: Path):
        self.caminho = caminho
        self.fd = None

    def __enter__(self):
        self.caminho.parent.mkdir(parents=True, exist_ok=True)
        self.fd = os.open(self.caminho, os.O_RDWR | os.O_CREAT, 0o644)
        try:
            fcntl.flock(self.fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            os.close(self.fd)
            raise RuntimeError(f"outra execução já está usando esta saída ({self.caminho})") from None
        os.ftruncate(self.fd, 0)
        os.write(self.fd, str(os.getpid()).encode())
        return self

    def __exit__(self, *a):
        fcntl.flock(self.fd, fcntl.LOCK_UN)
        os.close(self.fd)


def caminhos(saida: str | Path) -> dict[str, Path]:
    s = Path(saida)
    return {k: s.with_name(s.name + suf) for k, suf in
            (("checkpoint", ".checkpoint.jsonl"), ("trabalho", ".trabalho.json"), ("erros", ".erros.jsonl"),
             ("etapas", ".etapas.jsonl"),
             ("relatorio", ".relatorio.json"), ("lock", ".lock"))} | {"saida": s}


def _log_erro(arq: Path, dados: dict) -> None:
    with open(arq, "a", encoding="utf-8") as f:
        f.write(json.dumps({"data": agora(), **dados}, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())


def montar_saida(entrada: Planilha, perfil: Perfil, ck: Checkpoint, opc: Opcoes) -> tuple[Planilha, list[str]]:
    """Entrada + registros traduzidos do checkpoint → planilha de saída. Nunca sobrescreve PT existente."""
    out = entrada.copia()
    problemas = []
    for i in range(len(out.linhas)):
        chave = "|".join(out.valor(i, c) for c in perfil.id) if perfil.id else str(i + 2)
        r = ck.registros.get(chave)
        if not r or r.get("status") != TRADUZIDA:
            continue
        if r.get("jp_sha") != sha(out.valor(i, perfil.jp)):
            problemas.append(f"{chave}: JP mudou desde a tradução; registro ignorado")
            continue
        if out.valor(i, perfil.pt).strip():
            continue    # PT já existente na entrada: intocado
        out.definir(i, perfil.pt, r["pt"])
        if perfil.estado and opc.estado_traduzida:
            out.definir(i, perfil.estado, opc.estado_traduzida)
        if perfil.observacoes and opc.marcar_observacoes:
            marca = f"tradução automática ({r['provedor']}, {r['data'][:10]}) — revisar contra o JP"
            if r.get("avisos"):
                marca += "; avisos: " + " / ".join(r["avisos"])
            if r.get("verificacao"):
                marca += "; VERIFICAR SENTIDO: " + " / ".join(r["verificacao"])
            antigo = out.valor(i, perfil.observacoes).strip()
            out.definir(i, perfil.observacoes, (antigo + " | " if antigo else "") + marca.replace("\t", " "))
    return out, problemas


def _pedir(u, prov: Provedor, opc: Opcoes, correcao):
    """Uma resposta do provedor para a unidade. Com blocos alinhados à frase, traduz segmento por segmento e
    monta a resposta com as tags <fN> no lugar certo (associação bloco ↔ texto garantida pela construção)."""
    seg = cod.segmentos(u.jp) if opc.blocos == "segmentar" else None
    u.segmento_com_linha = opc.segmento_com_linha
    if not seg:
        return prov.traduzir(u, opc.estilo, correcao, opc.receita), False
    partes, campos, meta = [], set(), {"segundos": 0.0, "segmentos": len(seg)}
    textos = []
    for n, txt in seg:
        if cod.so_pontuacao(txt):
            pt = cod.pontuacao_pt(txt).strip()
        else:
            r = prov.traduzir(u, opc.estilo, correcao, opc.receita, cod.para_modelo(txt))
            pt = r.texto.strip()
            campos |= set(r.campos_enviados)
            meta["segundos"] += (r.meta or {}).get("segundos") or 0
            meta.update({k: v for k, v in (r.meta or {}).items() if k not in ("segundos", "tokens_prompt", "tokens_saida")})
        if not pt:
            continue
        textos.append(pt)
        partes.append(f"<f{n}>{pt}</f{n}>" if n else pt)
    # um segmento não pode conter a tradução de outro (o modelo traduziu a linha inteira num fragmento)
    from .verificador import _palavras
    for i, a in enumerate(textos):
        for j, b in enumerate(textos):
            pb = _palavras(b)
            if i != j and pb and len(pb) <= len(_palavras(a)) and pb <= _palavras(a) and len(textos[i]) > len(b) + 8:
                raise ErroProvedor(f"segmento {i + 1} repete a tradução do segmento {j + 1} ('{b[:40]}')",
                                   transitoria=False)
    from .provedores import Resposta
    meta["segundos"] = round(meta["segundos"], 2)
    return Resposta(" ".join(partes), sorted(campos), meta), True


def _traduzir_unidade(u, prov: Provedor, opc: Opcoes, arq_erros: Path, caixas=None) -> dict:
    base = {"chave": u.chave, "ids": u.ids, "linha": u.linha + 2, "jp_sha": u.jp_sha,
            "provedor": prov.identificacao(), "data": agora()}
    correcao, ultimo_erro, tentativas, transitoria = None, "", 0, False
    for tv in range(max(1, opc.tentativas_validacao)):
        resp = None
        for tr in range(max(1, opc.tentativas_rede)):
            tentativas += 1
            try:
                resp, segmentada = _pedir(u, prov, opc, correcao)
                break
            except ErroProvedor as e:
                ultimo_erro, transitoria = f"provedor: {e}", e.transitoria
                _log_erro(arq_erros, {"chave": u.chave, "tipo": "provedor", "erro": str(e), "tentativa": tentativas})
                if not e.transitoria:
                    break
                time.sleep(min(30, 2 ** tr))
        if resp is None:
            break
        pt, erros, avisos = validador.validar_resposta(u, resp.texto)
        if not erros and caixas:
            avisos += caixas.avisos(pt, bool(u.falantes) and not u.narracao)
        if not erros:
            sinais = []
            if "heuristicas" in opc.verificar:
                sinais += verificador.heuristicas(u.jp, pt)
            if "bloco" in opc.verificar and not segmentada:
                sinais += verificador.checar_blocos(u, pt, prov, opc.estilo, opc.receita)
            if segmentada:
                avisos.append("blocos de fonte traduzidos por segmento (alinhados à frase)")
            return base | {"status": TRADUZIDA, "pt": pt, "avisos": avisos, "verificacao": sinais, "bruto": resp.texto,
                           "campos_enviados": resp.campos_enviados, "meta": resp.meta, "tentativas": tentativas}
        ultimo_erro, transitoria = "validação: " + "; ".join(erros), False
        _log_erro(arq_erros, {"chave": u.chave, "tipo": "validacao", "erros": erros, "bruto": resp.texto,
                              "tentativa": tentativas})
        correcao = "; ".join(erros)
    return base | {"status": PENDENTE, "pt": "", "motivo": ultimo_erro, "transitoria": transitoria,
                   "tentativas": tentativas}


def processar(entrada_arq: str | Path, saida_arq: str | Path, perfil: Perfil, prov: Provedor,
              gloss: ctxmod.Glossario | None = None, opc: Opcoes | None = None, cenas=None, caixas=None,
              ao_progredir=None, revisor: Provedor | None = None) -> Resultado:
    opc = opc or Opcoes()
    cam = caminhos(saida_arq)
    if Path(entrada_arq).resolve() == cam["saida"].resolve():
        raise ValueError("a saída não pode ser o próprio arquivo de entrada")
    entrada = Planilha.ler(entrada_arq)
    falta = perfil.conferir(entrada.cabecalho)
    if falta:
        raise ValueError(f"colunas ausentes: {falta}")
    res = Resultado(saida=str(cam["saida"]))
    with Trava(cam["lock"]):
        ck = Checkpoint(cam["checkpoint"])
        uns = ctxmod.preparar(entrada, perfil, gloss, cenas, opc.vizinhos)
        chaves = [u.chave for u in uns]
        dup = {c for c in chaves if chaves.count(c) > 1}
        if dup:
            raise ValueError(f"identificadores duplicados na entrada: {sorted(dup)[:10]}")
        alvo = []
        for u in uns:
            if u.pt_existente or not u.jp.strip():
                continue
            if opc.filtro is not None and u.chave not in opc.filtro:
                continue
            r = ck.registros.get(u.chave)
            if r and r.get("jp_sha") == u.jp_sha:
                if r["status"] == TRADUZIDA and not opc.refazer:
                    continue
                if r["status"] == PENDENTE and not (r.get("transitoria") or opc.repetir_pendentes or opc.refazer):
                    continue
            alvo.append(u)
        if opc.limite is not None:
            alvo = alvo[:opc.limite]
        gravar_atomico(cam["trabalho"], json.dumps({
            "entrada": str(Path(entrada_arq).resolve()), "saida": str(cam["saida"].resolve()), "perfil": perfil.nome,
            "provedor": prov.nome, "modelo": prov.modelo, "atualizado": agora(),
            "revisor": revisor.identificacao() if revisor else None,
            "opcoes": {k: v for k, v in opc.__dict__.items() if k not in ("filtro", "estilo")},
            "estilo_sha": sha(opc.estilo) if opc.estilo else None,
            "glossarios": gloss.arquivos if gloss else []}, ensure_ascii=False, indent=1).encode())
        try:
            if opc.estrategia == "en_pt_revisao_jp":
                if revisor is None:
                    raise ValueError("estratégia en_pt_revisao_jp exige um revisor (ver config 'revisor')")
                _processar_em_etapas(alvo, prov, revisor, opc, cam, ck, res, caixas, ao_progredir,
                                     lambda: _gravar_saida(entrada, perfil, ck, opc, cam))
                alvo = []
            for k, u in enumerate(alvo):
                try:
                    r = _traduzir_unidade(u, prov, opc, cam["erros"], caixas)
                except (KeyboardInterrupt, SystemExit):
                    raise
                except Exception as e:  # erro do programa: registra e segue para a próxima unidade
                    _log_erro(cam["erros"], {"chave": u.chave, "tipo": "excecao", "erro": repr(e),
                                             "traceback": traceback.format_exc()})
                    r = {"chave": u.chave, "ids": u.ids, "linha": u.linha + 2, "jp_sha": u.jp_sha,
                         "provedor": prov.identificacao(), "data": agora(), "status": PENDENTE,
                         "pt": "", "motivo": f"exceção: {e!r}", "transitoria": True}
                ck.registrar(r)
                res.processadas += 1
                res.traduzidas += r["status"] == TRADUZIDA
                res.pendentes += r["status"] == PENDENTE
                res.detalhes.append(r)
                if ao_progredir:
                    ao_progredir(k + 1, len(alvo), u, r)
                if (k + 1) % opc.tamanho_lote == 0:
                    _gravar_saida(entrada, perfil, ck, opc, cam)
                if opc.pausa:
                    time.sleep(opc.pausa)
        except KeyboardInterrupt:
            res.interrompido = True
        finally:
            _gravar_saida(entrada, perfil, ck, opc, cam)
            gravar_atomico(cam["relatorio"], json.dumps(relatorio(entrada, perfil, ck), ensure_ascii=False,
                                                        indent=1).encode())
    return res


# ---------------------------------------------------------------- estratégia en_pt_revisao_jp
def _com_rede(fn, opc, arq_erros, chave, etapa):
    ultimo = None
    for tr in range(max(1, opc.tentativas_rede)):
        try:
            return fn()
        except ErroProvedor as e:
            ultimo = e
            _log_erro(arq_erros, {"chave": chave, "tipo": f"provedor_{etapa}", "erro": str(e)})
            if not e.transitoria:
                break
            time.sleep(min(30, 2 ** tr))
    raise ultimo


def _rascunho(u, prov, opc, cam) -> dict:
    """Etapa A. → registro de etapa {status: rascunho|falha, rascunho, base, ...}."""
    base = {"chave": u.chave, "jp_sha": u.jp_sha, "data": agora(), "provedor": prov.identificacao()}
    pedido = revisao.montar_rascunho(u, opc.estilo)
    try:
        if pedido is None:                         # fallback explícito: sem EN válido
            r, _seg = _com_rede(lambda: _pedir(u, prov, opc, None), opc, cam["erros"], u.chave, "rascunho")
            texto, origem = r.texto, "jp"
        else:
            r = _com_rede(lambda: prov.conversar(pedido[0]), opc, cam["erros"], u.chave, "rascunho")
            texto, origem = r.texto, "en"
    except ErroProvedor as e:
        return base | {"status": "falha", "motivo": f"rascunho: {e}", "transitoria": e.transitoria}
    t, _av = validador._limpar_envoltorio(texto, u.jp)
    t = " ".join(x.strip() for x in t.replace("\r", "").split("\n") if x.strip())
    erros = []
    if not t:
        erros.append("rascunho vazio")
    if validador.RX_JA.search(cod.RX_FONTE.sub("", t)) and origem == "en":
        erros.append("rascunho com japonês")
    if validador.RX_NAO_TRADUCAO.search(t):
        erros.append("o provedor não devolveu uma tradução")
    if erros:
        _log_erro(cam["erros"], {"chave": u.chave, "tipo": "rascunho", "erros": erros, "bruto": texto})
        return base | {"status": "falha", "motivo": "rascunho: " + "; ".join(erros), "transitoria": False}
    return base | {"status": "rascunho", "rascunho": t, "base": origem, "meta_a": r.meta}


def _revisar(u, rasc: dict, revisor, opc, cam, caixas) -> dict:
    """Etapas B–D. → registro final (traduzida | pendente) com o diagnóstico completo em `etapas`."""
    base = {"chave": u.chave, "ids": u.ids, "linha": u.linha + 2, "jp_sha": u.jp_sha, "data": agora(),
            "provedor": f"{rasc['provedor']} + revisão {revisor.identificacao()}"}
    diag = {"base": rasc["base"], "rascunho": rasc["rascunho"], "meta_a": rasc.get("meta_a")}
    rascunho = rasc["rascunho"]
    if opc.revisao == "condicional" and not revisao.precisa_codigos(u):
        sinais = verificador.heuristicas(u.jp, rascunho)
        falta_termo = [t for t in u.glossario if t.pt.lower() not in rascunho.lower()]
        if not sinais and not falta_termo and rasc["base"] == "en":
            pt, erros, avisos = validador.validar_resposta(u, rascunho)
            if not erros:
                diag["revisao"] = {"executada": False, "motivo": "condicional: sem sinal, termo ou código"}
                return base | {"status": TRADUZIDA, "pt": pt, "avisos": avisos + ["não revisado pelo JP (condicional)"],
                               "verificacao": ["NÃO REVISADO pelo JP (modo condicional)"], "etapas": diag,
                               "bruto": rascunho, "campos_enviados": ["en"], "meta": rasc.get("meta_a") or {}}
    msgs, campos = revisao.montar_revisao(u, rascunho, opc.estilo)
    tentativas, ultimo = [], ""
    for tv in range(max(1, opc.tentativas_validacao)):
        try:
            r = _com_rede(lambda: revisor.conversar(msgs, revisao.ESQUEMA), opc, cam["erros"], u.chave, "revisao")
        except ErroProvedor as e:
            diag["revisao_tentativas"] = tentativas
            return base | {"status": PENDENTE, "pt": "", "motivo": f"revisão: {e}", "transitoria": e.transitoria,
                           "etapas": diag}
        try:
            it = revisao.interpretar(u, rascunho, r.texto)
        except (ValueError, json.JSONDecodeError) as e:
            ultimo = f"revisão malformada: {e}"
            tentativas.append({"bruto": r.texto[:2000], "erro": ultimo, "meta": r.meta})
            continue
        pt, erros, avisos = validador.validar_resposta(u, it["pt_final"])
        tentativas.append({"bruto": r.texto[:2000], "interpretacao": it, "erros": erros, "meta": r.meta})
        if not erros:
            sinais = verificador.heuristicas(u.jp, pt)
            if caixas:
                avisos += caixas.avisos(pt, bool(u.falantes) and not u.narracao)
            if it["problemas_invalidos"]:
                avisos.append(f"{len(it['problemas_invalidos'])} justificativa(s) do revisor não verificável(is) (ignoradas)")
            sinais += it.get("sinais", [])
            diag["revisao"] = {"executada": True, **{k: it[k] for k in ("mudou", "refazer", "similaridade", "motivo",
                                                                           "problemas_validos", "problemas_invalidos")}}
            diag["revisao_tentativas"] = len(tentativas)
            seg = round(((rasc.get("meta_a") or {}).get("segundos") or 0) +
                        sum((x.get("meta") or {}).get("segundos") or 0 for x in tentativas), 2)
            return base | {"status": TRADUZIDA, "pt": pt, "avisos": avisos, "verificacao": sinais, "etapas": diag,
                           "bruto": it["pt_final"], "campos_enviados": campos,
                           "meta": {"segundos": seg, "estrategia": "en_pt_revisao_jp"}, "tentativas": len(tentativas)}
        ultimo = "validação: " + "; ".join(erros)
        msgs = msgs + [{"role": "assistant", "content": r.texto},
                       {"role": "user", "content": f"Your pt_final was rejected because {'; '.join(erros)}. "
                                                   "Return the corrected JSON."}]
    diag["revisao_tentativas"] = tentativas
    return base | {"status": PENDENTE, "pt": "", "motivo": ultimo, "transitoria": False, "etapas": diag}


def _processar_em_etapas(alvo, prov, revisor, opc, cam, ck, res, caixas, ao_progredir, gravar):
    """Rascunhos de um bloco de unidades com o tradutor, depois as revisões com o revisor (troca de modelo por bloco,
    não por unidade). Os rascunhos ficam em SAIDA.etapas.jsonl: uma interrupção retoma sem refazê-los."""
    etapas = Checkpoint(cam["etapas"])
    n, k = len(alvo), 0
    for ini in range(0, n, max(1, opc.lote_etapas)):
        bloco = alvo[ini:ini + opc.lote_etapas]
        for u in bloco:
            e = etapas.registros.get(u.chave)
            if e and e.get("jp_sha") == u.jp_sha and e["status"] == "rascunho" and not opc.refazer:
                continue
            etapas.registrar(_rascunho(u, prov, opc, cam))
        for u in bloco:
            e = etapas.registros[u.chave]
            if e["status"] != "rascunho":
                r = {"chave": u.chave, "ids": u.ids, "linha": u.linha + 2, "jp_sha": u.jp_sha, "data": agora(),
                     "provedor": prov.identificacao(), "status": PENDENTE, "pt": "", "motivo": e.get("motivo", ""),
                     "transitoria": e.get("transitoria", False)}
            else:
                try:
                    r = _revisar(u, e, revisor, opc, cam, caixas)
                except (KeyboardInterrupt, SystemExit):
                    raise
                except Exception as ex:  # noqa: BLE001
                    _log_erro(cam["erros"], {"chave": u.chave, "tipo": "excecao", "erro": repr(ex),
                                             "traceback": traceback.format_exc()})
                    r = {"chave": u.chave, "ids": u.ids, "linha": u.linha + 2, "jp_sha": u.jp_sha, "data": agora(),
                         "provedor": prov.identificacao(), "status": PENDENTE, "pt": "",
                         "motivo": f"exceção: {ex!r}", "transitoria": True}
            ck.registrar(r)
            k += 1
            res.processadas += 1
            res.traduzidas += r["status"] == TRADUZIDA
            res.pendentes += r["status"] == PENDENTE
            res.detalhes.append(r)
            if ao_progredir:
                ao_progredir(k, n, u, r)
        gravar()


def _gravar_saida(entrada, perfil, ck, opc, cam):
    out, problemas = montar_saida(entrada, perfil, ck, opc)
    v = validador.comparar(entrada, out, perfil, ck.registros)
    if v["erros"]:
        # nunca grava uma saída estruturalmente inválida
        _log_erro(cam["erros"], {"tipo": "saida_invalida", "erros": v["erros"][:50]})
        raise RuntimeError(f"saída inválida, não gravada: {v['erros'][:3]}")
    for p in problemas:
        _log_erro(cam["erros"], {"tipo": "montagem", "erro": p})
    out.salvar(cam["saida"])


def relatorio(entrada: Planilha, perfil: Perfil, ck: Checkpoint) -> dict:
    tot = len(entrada.linhas)
    ja_pt, trad, pend, falt, avisos, pends = 0, 0, 0, 0, [], []
    for i in range(tot):
        chave = "|".join(entrada.valor(i, c) for c in perfil.id) if perfil.id else str(i + 2)
        if entrada.valor(i, perfil.pt).strip():
            ja_pt += 1
            continue
        r = ck.registros.get(chave)
        if r and r.get("jp_sha") != sha(entrada.valor(i, perfil.jp)):
            r = None
        if r and r["status"] == TRADUZIDA:
            trad += 1
            if r.get("avisos") or r.get("verificacao"):
                avisos.append({"chave": chave, "avisos": r.get("avisos", []), "verificacao": r.get("verificacao", [])})
        elif r:
            pend += 1
            pends.append({"chave": chave, "motivo": r.get("motivo", "")})
        else:
            falt += 1
    return {"gerado": agora(), "entrada": entrada.origem, "total": tot, "pt_preexistente": ja_pt,
            "traduzidas_pelo_programa": trad, "pendentes_com_falha": pend, "nao_processadas": falt,
            "cobertura_das_vazias": f"{trad}/{tot - ja_pt}", "com_avisos": len(avisos),
            "com_sinal_linguistico": sum(bool(a["verificacao"]) for a in avisos),
            "pendencias": pends, "avisos": avisos,
            "registros_corrompidos_ignorados": ck.descartadas}
