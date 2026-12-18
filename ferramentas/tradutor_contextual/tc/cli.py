"""Interface de terminal do tradutor contextual. Ver README.md."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import contexto as ctxmod
from . import perfis, processador, prompt, validador, xlsx
from .planilha import Planilha
from .provedores import PROVEDORES, criar

AQUI = Path(__file__).resolve().parents[1]
CONFIG_PADRAO = AQUI / "config" / "oreimo.json"


# ---------------------------------------------------------------- configuração
def carregar_config(arq: str | None) -> dict:
    p = Path(arq) if arq else (CONFIG_PADRAO if CONFIG_PADRAO.exists() else None)
    if not p:
        return {"_dir": str(Path.cwd())}
    cfg = json.loads(p.read_text(encoding="utf-8"))
    cfg["_dir"] = str(p.resolve().parent)
    cfg["_arquivo"] = str(p.resolve())
    return cfg


def _rel(cfg: dict, x: str | None) -> Path | None:
    if not x:
        return None
    p = Path(x)
    return p if p.is_absolute() else (Path(cfg["_dir"]) / p).resolve()


def provedor_de(args, cfg):
    nome = args.provedor or cfg.get("provedor", "ollama")
    if nome == "simulado" and not getattr(args, "permitir_simulado", False):
        sys.exit("o provedor 'simulado' não traduz (só testes); use --permitir-simulado se for mesmo isso")
    opcoes = dict(cfg.get(nome, {}))
    return criar(nome, args.modelo or opcoes.pop("modelo", None) or cfg.get("modelo"), **opcoes)


def revisor_de(args, cfg):
    """Provedor da etapa de revisão (estratégia en_pt_revisao_jp); None na estratégia direta."""
    if (getattr(args, "estrategia", None) or cfg.get("estrategia", "direta")) != "en_pt_revisao_jp":
        return None
    rc = dict(cfg.get("revisor") or {"provedor": "ollama", "modelo": "qwen3:8b", "think": False})
    nome = rc.pop("provedor", "ollama")
    modelo = getattr(args, "revisor_modelo", None) or rc.pop("modelo", None)
    rc.pop("modelo", None)
    return criar(nome, modelo, **rc)


def glossario_de(args, cfg) -> ctxmod.Glossario:
    g = ctxmod.Glossario()
    arqs = args.glossario or [str(_rel(cfg, x)) for x in cfg.get("glossarios", [])]
    if getattr(args, "sem_glossario", False):
        arqs = []
    for a in arqs:
        g.carregar_tsv(a)
    md = _rel(cfg, cfg.get("estilos_md")) if not getattr(args, "sem_glossario", False) else None
    if md and md.exists():
        g.carregar_estilos_md(md)
    g.apelidos = dict(cfg.get("estilos_apelidos", {}))
    return g


def estilo_de(args, cfg) -> str:
    arq = getattr(args, "estilo", None) or _rel(cfg, cfg.get("estilo"))
    return prompt.ler_estilo(str(arq)) if arq else ""


def cenas_de(args, cfg):
    d = getattr(args, "cenas", None) or (_rel(cfg, cfg["cenas"]) if cfg.get("cenas") else None)
    return ctxmod.CenasOreimo(d) if d else None


def caixas_de(args):
    if getattr(args, "caixas_oreimo", False):
        return validador.CaixasOreimo()
    return None


def opcoes_de(args, cfg) -> processador.Opcoes:
    return processador.Opcoes(
        limite=getattr(args, "limite", None), tamanho_lote=args.lote or cfg.get("tamanho_lote", 10),
        refazer=getattr(args, "refazer", False), repetir_pendentes=getattr(args, "repetir_pendentes", False),
        estado_traduzida=cfg.get("estado_traduzida", "AGUARDANDO REVISÃO"),
        marcar_observacoes=cfg.get("marcar_observacoes", True), estilo=estilo_de(args, cfg),
        vizinhos=args.vizinhos if args.vizinhos is not None else cfg.get("vizinhos", 2),
        tentativas_validacao=cfg.get("tentativas_validacao", 2),
        filtro=set(args.chave) if getattr(args, "chave", None) else None,
        receita=getattr(args, "receita", None) or cfg.get("receita"),
        blocos=getattr(args, "blocos", None) or cfg.get("blocos", "segmentar"),
        verificar=tuple(getattr(args, "verificar", None) or cfg.get("verificar", ["heuristicas"])),
        segmento_com_linha=cfg.get("segmento_com_linha", True),
        estrategia=getattr(args, "estrategia", None) or cfg.get("estrategia", "direta"),
        revisao=getattr(args, "revisao", None) or cfg.get("revisao", "sempre"),
        lote_etapas=cfg.get("lote_etapas", 25),
        receita_fallback=cfg.get("receita") or prompt.RECEITA_PADRAO)


def _progresso(k, n, u, r):
    if r["status"] == processador.TRADUZIDA:
        extra = r["pt"][:90] + ("…" if len(r["pt"]) > 90 else "")
        if r.get("avisos"):
            extra += f"   [{len(r['avisos'])} aviso(s)]"
        if r.get("verificacao"):
            extra += f"   [{len(r['verificacao'])} sinal(is) de sentido]"
    else:
        extra = "PENDENTE — " + r.get("motivo", "")[:120]
    seg = (r.get("meta") or {}).get("segundos")
    print(f"[{k}/{n}] {u.chave}{f' ({seg}s)' if seg is not None else ''}: {extra}", flush=True)


# ---------------------------------------------------------------- comandos
def cmd_provedores(args, cfg):
    for nome, cls in PROVEDORES.items():
        if nome == "simulado":
            continue
        try:
            p = criar(nome, cfg.get(nome, {}).get("modelo") or (cfg.get("modelo") if nome == cfg.get("provedor") else None),
                      **{k: v for k, v in cfg.get(nome, {}).items() if k != "modelo"})
            ok, msg = p.disponivel()
        except Exception as e:  # noqa: BLE001
            ok, msg = False, repr(e)
        c = cls.capacidades
        print(f"{'✔' if ok else '✘'} {nome:15} {msg}")
        print(f"    local={c.local} contexto={c.contexto} glossário={c.glossario} custo={c.custo} "
              f"testado_aqui={c.testado}")
    return 0


def cmd_inspecionar(args, cfg):
    p = Planilha.ler(args.entrada)
    perf = perfis.obter(args.perfil, p.cabecalho)
    g = glossario_de(args, cfg)
    uns = ctxmod.preparar(p, perf, g, cenas_de(args, cfg), cfg.get("vizinhos", 2))
    vaz = [u for u in uns if not u.pt_existente]
    print(f"{args.entrada}: {len(p.linhas)} linhas, perfil {perf.nome}; PT vazio em {len(vaz)}; "
          f"glossário {len(g.termos)} termos, {len(g.relacoes)} relações, {len(g.estilos)} estilos de personagem")
    print(f"  colunas: {p.cabecalho}")
    print(f"  editáveis: {perf.editaveis}; identificador: {perf.id}")
    print(f"  sem EN: {sum(u.en is None for u in vaz)}; sem ES: {sum(u.es is None for u in vaz)}; "
          f"com códigos: {sum(not u.codigos.vazio for u in vaz)}; com blocos de fonte: {sum(bool(u.codigos.fonte) for u in vaz)}")
    if args.mostrar_pedido:
        u = next((x for x in uns if x.chave == args.mostrar_pedido), None)
        if not u:
            sys.exit(f"chave {args.mostrar_pedido} não encontrada")
        prov = provedor_de(args, cfg)
        fmt = getattr(prov, "formato", "chat")
        rec = args.receita or cfg.get("receita") or prompt.RECEITA_PADRAO
        msgs, campos = prompt.montar(u, fmt, estilo_de(args, cfg), None, rec)
        print(f"\n--- pedido para {args.mostrar_pedido} (formato {fmt}); campos: {campos}")
        for m in msgs:
            print(f"[{m['role']}]\n{m['content']}\n")
    return 0


def cmd_traduzir(args, cfg, amostra=False):
    ent = Planilha.ler(args.entrada)
    perf = perfis.obter(args.perfil, ent.cabecalho)
    prov = provedor_de(args, cfg)
    ok, msg = prov.disponivel()
    print(("✔ " if ok else "✘ ") + msg)
    if not ok:
        return 2
    opc = opcoes_de(args, cfg)
    if amostra:
        opc.limite = args.n
    rev = revisor_de(args, cfg)
    if rev is not None:
        ok, msg = rev.disponivel()
        print(("✔ revisor: " if ok else "✘ revisor: ") + msg)
        if not ok:
            return 2
    g = glossario_de(args, cfg)
    print(f"entrada {args.entrada} ({len(ent.linhas)} linhas, perfil {perf.nome}) → saída {args.saida}; "
          f"estratégia {opc.estrategia}" + (f" (revisão {opc.revisao})" if rev else f", receita {opc.receita or prompt.RECEITA_PADRAO}"))
    res = processador.processar(args.entrada, args.saida, perf, prov, g, opc, cenas_de(args, cfg), caixas_de(args),
                                _progresso, revisor=rev)
    print(f"\nprocessadas {res.processadas}: traduzidas {res.traduzidas}, pendentes {res.pendentes}"
          f"{' — INTERROMPIDO (rode `retomar` para continuar)' if res.interrompido else ''}")
    rel = json.loads(processador.caminhos(args.saida)["relatorio"].read_text(encoding="utf-8"))
    print(f"cobertura das unidades sem PT: {rel['cobertura_das_vazias']} (pendentes com falha: "
          f"{rel['pendentes_com_falha']}; não processadas: {rel['nao_processadas']}); saída: {res.saida}")
    if amostra:
        for r in res.detalhes:
            print(f"\n{r['chave']}  [{r['status']}]")
            print("  JP:", ent.linhas[r["linha"] - 2][ent.col(perf.jp)])
            print("  PT:", r.get("pt") or "—", *(f"\n  aviso: {a}" for a in r.get("avisos", [])))
            if r["status"] != processador.TRADUZIDA:
                print("  motivo:", r.get("motivo"))
    return 130 if res.interrompido else 0


def cmd_retomar(args, cfg):
    t = json.loads(processador.caminhos(args.saida)["trabalho"].read_text(encoding="utf-8"))
    args.entrada = t["entrada"]
    args.perfil = args.perfil or t["perfil"]
    args.provedor = args.provedor or t["provedor"]
    args.modelo = args.modelo or t["modelo"]
    args.estrategia = args.estrategia or (t.get("opcoes") or {}).get("estrategia")
    print(f"retomando: {t['entrada']} → {t['saida']} ({t['provedor']}/{t['modelo']}, perfil {t['perfil']})")
    return cmd_traduzir(args, cfg)


def _trabalho(saida):
    arq = processador.caminhos(saida)["trabalho"]
    if not arq.exists():
        sys.exit(f"{arq} não existe: esta saída não foi gerada pelo tradutor")
    return json.loads(arq.read_text(encoding="utf-8"))


def cmd_progresso(args, cfg):
    t = _trabalho(args.saida)
    ent = Planilha.ler(t["entrada"])
    perf = perfis.obter(t["perfil"], ent.cabecalho)
    ck = processador.Checkpoint(processador.caminhos(args.saida)["checkpoint"])
    rel = processador.relatorio(ent, perf, ck)
    print(f"entrada: {t['entrada']}\nsaída:   {t['saida']}\nprovedor: {t['provedor']}/{t['modelo']}  "
          f"(última execução {t['atualizado']})")
    print(f"total {rel['total']} | PT preexistente {rel['pt_preexistente']} | traduzidas pelo programa "
          f"{rel['traduzidas_pelo_programa']} | pendentes com falha {rel['pendentes_com_falha']} | "
          f"não processadas {rel['nao_processadas']} | com avisos {rel['com_avisos']} | "
          f"com sinal de sentido {rel.get('com_sinal_linguistico', 0)}")
    for p in rel["pendencias"][: args.max]:
        print(f"  pendente {p['chave']}: {p['motivo'][:150]}")
    return 0


def cmd_validar(args, cfg):
    if args.entrada:
        entrada_arq, perf_nome = args.entrada, args.perfil
        ck = None
    else:
        t = _trabalho(args.saida)
        entrada_arq, perf_nome = t["entrada"], args.perfil or t["perfil"]
        ck = processador.Checkpoint(processador.caminhos(args.saida)["checkpoint"]).registros
    ent, sai = Planilha.ler(entrada_arq), Planilha.ler(args.saida)
    perf = perfis.obter(perf_nome, ent.cabecalho)
    v = validador.comparar(ent, sai, perf, ck, caixas_de(args))
    print(f"{args.saida}: {v['linhas']} linhas; PT novos {v['pt_novos']}, preexistentes {v['pt_preexistentes']}, "
          f"vazios {v['pt_vazios']}; erros {len(v['erros'])}; avisos {len(v['avisos'])}")
    for c, e in v["erros"][: args.max]:
        print(f"  ERRO  {c}: {e}")
    for c, a in v["avisos"][: args.max]:
        print(f"  aviso {c}: {a}")
    return 1 if v["erros"] else 0


def cmd_exportar(args, cfg):
    sai = Planilha.ler(args.saida)
    ck = processador.Checkpoint(processador.caminhos(args.saida)["checkpoint"])
    t = _trabalho(args.saida)
    perf = perfis.obter(t["perfil"], sai.cabecalho)
    dest = {}
    for i in range(len(sai.linhas)):
        r = ck.registros.get("|".join(sai.valor(i, c) for c in perf.id))
        if r:
            dest[i] = 2 if r["status"] == processador.TRADUZIDA else 3
    largs = {perf.jp: 50, perf.pt: 60, perf.en or "": 45, perf.es or "": 45, perf.observacoes or "": 40}
    arq = xlsx.gravar(args.xlsx, sai.cabecalho, sai.linhas, largs, dest)
    print(f"XLSX de conferência: {arq} (amarelo = tradução automática; vermelho = pendente). "
          "O arquivo oficial continua sendo o TSV.")
    return 0


def cmd_mostrar(args, cfg):
    t = _trabalho(args.saida)
    ent = Planilha.ler(t["entrada"])
    perf = perfis.obter(t["perfil"], ent.cabecalho)
    ck = processador.Checkpoint(processador.caminhos(args.saida)["checkpoint"])
    n = 0
    for i in range(len(ent.linhas)):
        chave = "|".join(ent.valor(i, c) for c in perf.id)
        r = ck.registros.get(chave)
        if not r or (args.estado and r["status"] != args.estado) or (args.cena and not chave.startswith(args.cena)):
            continue
        print(f"{chave} [{r['status']}] {r['provedor']}")
        print("  JP:", ent.valor(i, perf.jp))
        if perf.en:
            print("  EN:", ent.valor(i, perf.en) or "—")
        et = r.get("etapas") or {}
        if et:
            print(f"  rascunho ({et.get('base')}):", et.get("rascunho"))
            rv = et.get("revisao") or {}
            print(f"  revisão: {rv.get('motivo', '—')}" + "".join(
                f"\n    - [{p['tipo']}] JP「{p['trecho_jp']}」 PT「{p['trecho_pt']}」 → {p['correcao']}"
                for p in rv.get("problemas_validos", [])))
        print("  PT:", r.get("pt") or "—")
        for a in r.get("avisos", []):
            print("  aviso:", a)
        for a in r.get("verificacao", []):
            print("  VERIFICAR SENTIDO:", a)
        if r["status"] != processador.TRADUZIDA:
            print("  motivo:", r.get("motivo"))
        n += 1
        if n >= args.max:
            break
    return 0


# ---------------------------------------------------------------- argumentos
def main(argv=None):
    ap = argparse.ArgumentParser(prog="tradutor.py", description="Tradutor contextual JP→PT-BR para planilhas TSV")
    ap.add_argument("--config", help=f"configuração JSON (padrão: {CONFIG_PADRAO.relative_to(AQUI)} se existir)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def comum(sp, entrada=True, trad=True):
        if entrada:
            sp.add_argument("entrada", help="TSV (ou XLSX) de entrada — nunca é alterado")
        sp.add_argument("--perfil", help=f"perfil de colunas ({', '.join(perfis.EMBUTIDOS)}) ou JSON; padrão: detectar")
        if trad:
            sp.add_argument("--provedor", choices=list(PROVEDORES))
            sp.add_argument("--modelo")
            sp.add_argument("--glossario", action="append", help="TSV de glossário (repetível; substitui o da config)")
            sp.add_argument("--sem-glossario", action="store_true")
            sp.add_argument("--estilo", help="arquivo de regras de estilo do projeto")
            sp.add_argument("--cenas", help="pasta de cenas do projeto para falas vizinhas reais (só leitura)")
            sp.add_argument("--vizinhos", type=int)
            sp.add_argument("--lote", type=int, help="unidades entre gravações do TSV (padrão 10)")
            sp.add_argument("--caixas-oreimo", action="store_true", help="avisos de caixa com o layout do jogo")
            sp.add_argument("--receita", choices=list(prompt.RECEITAS),
                            help=f"o que vai no pedido (padrão: config ou {prompt.RECEITA_PADRAO}; ver README)")
            sp.add_argument("--blocos", choices=["segmentar", "tags"], help="estratégia para ｛N：…｝ (padrão segmentar)")
            sp.add_argument("--estrategia", choices=["direta", "en_pt_revisao_jp"],
                            help="direta = receita (padrão da config); en_pt_revisao_jp = rascunho EN→PT + revisão pelo JP")
            sp.add_argument("--revisao", choices=["sempre", "condicional"], help="en_pt_revisao_jp: quando revisar")
            sp.add_argument("--revisor-modelo", help="modelo do revisor (padrão: config 'revisor', qwen3:8b)")
            sp.add_argument("--verificar", action="append", choices=["heuristicas", "bloco"],
                            help="verificação linguística (repetível; padrão: heuristicas)")
            sp.add_argument("--permitir-simulado", action="store_true", help=argparse.SUPPRESS)

    sp = sub.add_parser("provedores", help="lista provedores, disponibilidade e capacidades")
    sp.set_defaults(f=cmd_provedores)
    sp = sub.add_parser("inspecionar", help="mostra colunas, perfil detectado e (opcional) o pedido de uma unidade")
    comum(sp)
    sp.add_argument("--mostrar-pedido", metavar="CHAVE", help="ex.: CENA|IDX")
    sp.set_defaults(f=cmd_inspecionar)
    sp = sub.add_parser("amostra", help="traduz só as N primeiras pendentes e mostra JP × PT")
    comum(sp)
    sp.add_argument("--saida", required=True)
    sp.add_argument("-n", type=int, default=5)
    sp.set_defaults(f=lambda a, c: cmd_traduzir(a, c, amostra=True))
    sp = sub.add_parser("traduzir", help="processa (ou continua) um lote")
    comum(sp)
    sp.add_argument("--saida", required=True, help="TSV de saída (diferente da entrada)")
    sp.add_argument("--limite", type=int, help="máximo de unidades nesta execução")
    sp.add_argument("--chave", action="append", help="só estas unidades (CENA|IDX; repetível)")
    sp.add_argument("--refazer", action="store_true", help="retraduz o que o programa já traduziu")
    sp.add_argument("--repetir-pendentes", action="store_true", help="tenta de novo pendências não transitórias")
    sp.set_defaults(f=cmd_traduzir)
    sp = sub.add_parser("retomar", help="continua a execução registrada em SAIDA.trabalho.json")
    comum(sp, entrada=False)
    sp.add_argument("--saida", required=True)
    sp.add_argument("--limite", type=int)
    sp.add_argument("--repetir-pendentes", action="store_true")
    sp.set_defaults(f=cmd_retomar, chave=None, refazer=False)
    sp = sub.add_parser("progresso", help="cobertura e pendências de uma saída")
    sp.add_argument("--saida", required=True)
    sp.add_argument("--max", type=int, default=20)
    sp.set_defaults(f=cmd_progresso)
    sp = sub.add_parser("validar", help="confere a saída contra a entrada (ids, ordem, colunas, códigos)")
    sp.add_argument("--saida", required=True)
    sp.add_argument("--entrada", help="padrão: a registrada no trabalho; sem checkpoint, confere só a estrutura")
    sp.add_argument("--perfil")
    sp.add_argument("--caixas-oreimo", action="store_true")
    sp.add_argument("--max", type=int, default=50)
    sp.set_defaults(f=cmd_validar)
    sp = sub.add_parser("exportar", help="gera XLSX de conferência a partir do TSV de saída")
    sp.add_argument("--saida", required=True)
    sp.add_argument("--xlsx", required=True)
    sp.set_defaults(f=cmd_exportar)
    sp = sub.add_parser("mostrar", help="lista resultados do checkpoint (JP/EN/PT/avisos)")
    sp.add_argument("--saida", required=True)
    sp.add_argument("--estado", choices=[processador.TRADUZIDA, processador.PENDENTE])
    sp.add_argument("--cena")
    sp.add_argument("--max", type=int, default=30)
    sp.set_defaults(f=cmd_mostrar)

    args = ap.parse_args(argv)
    cfg = carregar_config(args.config)
    try:
        return args.f(args, cfg) or 0
    except (ValueError, RuntimeError, FileNotFoundError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
