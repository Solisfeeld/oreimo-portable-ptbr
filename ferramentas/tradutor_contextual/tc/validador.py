"""Validação da resposta de cada unidade e da planilha de saída inteira contra a de entrada.

ERRO  = a tradução não é aceita (a unidade fica pendente; o PT da planilha continua vazio).
AVISO = aceita, mas sinalizada para a revisão humana (possível omissão, termo do glossário ausente, caixa ruim…).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from . import codigos as cod
from .contexto import Unidade
from .perfis import NAO_SE_APLICA, Perfil, pessoas
from .planilha import Planilha, sha

RX_JA = re.compile(r"[぀-ヿ㐀-䶿一-鿿ｦ-ﾟ]")
RX_ROTULO = re.compile(r"(^|\s)(context for this line|translation rules|formatting rules|speaker:|listener:|"
                       r"english reference|spanish reference|mandatory terminology|japanese text to translate|"
                       r"tradução:|translation:|portuguese:|português:)", re.I)
RX_NAO_TRADUCAO = re.compile(r"\b(i can(no|')t|i am unable|i'm unable|as an ai|i won't|não posso traduzir|"
                             r"não consigo traduzir|sorry,? (but )?i)\b", re.I)
_EN_COMUNS = re.compile(r"\b(the|and|you|is|are|what|this|that|with|have|it's|i'm|don't|of)\b", re.I)
_PT_COMUNS = re.compile(r"\b(o|a|os|as|que|não|é|eu|você|um|uma|de|do|da|com|isso|se|mas|pra|para)\b", re.I)
_FIM_JP = re.compile(r"[。！？!?]+|…+(?=[　\s]|$)")
_FIM_PT = re.compile(r"[.!?]+(?=\s|$|｝)|…+(?=\s|$)")


def _limpar_envoltorio(t: str, jp: str) -> tuple[str, list[str]]:
    """Remove só envoltórios evidentes da resposta (aspas em volta de tudo, 'Tradução:' no início)."""
    av = []
    s = t.strip()
    m = re.match(r"^(tradução|translation|portuguese|português|pt-br|pt)\s*:\s*", s, re.I)
    if m:
        s = s[m.end():]
        av.append("prefixo de rótulo removido da resposta")
    for a, b in (('"', '"'), ("“", "”"), ("「", "」"), ("『", "』"), ("'", "'")):
        if len(s) > 2 and s.startswith(a) and s.endswith(b) and s.count(a) + (s.count(b) if a != b else 0) == 2 \
                and not jp.strip().startswith(a):
            s = s[1:-1].strip()
            av.append(f"aspas {a}{b} em volta da resposta removidas")
    return s, av


def validar_resposta(u: Unidade, bruto: str) -> tuple[str, list[str], list[str]]:
    """→ (pt, erros, avisos). pt já restaurado no formato do projeto."""
    texto, avisos = _limpar_envoltorio(bruto or "", u.jp)
    pt, av2 = cod.restaurar(texto, u.codigos, {t.jp: t.pt for t in u.glossario})
    avisos += av2
    erros = []
    if not pt.strip():
        return "", ["resposta vazia"], avisos
    erros += cod.conferir(pt, u.codigos)
    sem_codigo = cod.RX_FONTE.sub(lambda m: m.group(2), pt)
    if re.search(r"[\uff10-\uff19\uff21-\uff3a\uff41-\uff5a]", sem_codigo):
        erros.append(f"letras/dígitos de largura total na resposta (romanização não traduzida): "
                     f"{''.join(re.findall(r'[\uff10-\uff19\uff21-\uff3a\uff41-\uff5a]+', sem_codigo))[:20]}")
    if RX_JA.search(sem_codigo):
        erros.append(f"caracteres japoneses na resposta: {''.join(RX_JA.findall(sem_codigo))[:20]}")
    eco = re.search(r"(?<![\w])([\wÀ-ú][\wÀ-ú'\"“”-]*(?: [\wÀ-ú'\"“”-]+){0,3}) \(\1\)", sem_codigo)
    if eco:
        erros.append(f"repetição entre parênteses ('{eco.group(0)}'): eco da leitura do rubi/resposta malformada")
    if RX_ROTULO.search(pt):
        erros.append("a resposta repete rótulos do pedido (resposta malformada)")
    if RX_NAO_TRADUCAO.search(pt):
        erros.append("a resposta não é uma tradução (o provedor respondeu outra coisa)")
    if u.en and pt.strip().lower() == u.en.strip().lower() and len(u.en) > 12:
        erros.append("a resposta é idêntica à referência EN")
    n_en, n_pt = len(_EN_COMUNS.findall(pt)), len(_PT_COMUNS.findall(pt))
    if n_en >= 3 and n_en > 2 * n_pt:
        erros.append("a resposta parece estar em inglês")
    # --- avisos (não bloqueiam)
    jp_txt = cod.RX_FONTE.sub(lambda m: m.group(2), u.jp).replace("＿", "")
    jp_len = len(re.sub(r"[\s　…‥・、。！？「」『』（）]", "", jp_txt))
    pt_len = len(re.sub(r"[\s.,!?…;:—\"“”'()]", "", sem_codigo))
    if jp_len >= 6 and pt_len < 0.8 * jp_len:
        avisos.append(f"possível omissão: PT {pt_len} letras para {jp_len} caracteres JP")
    if u.en and len(u.en) >= 25:
        r = len(sem_codigo) / max(1, len(u.en))
        if r < 0.45:
            avisos.append(f"possível omissão: PT tem {r:.0%} do tamanho do EN")
        elif r > 2.4:
            avisos.append(f"possível acréscimo: PT tem {r:.0%} do tamanho do EN")
    fj, fp = len(_FIM_JP.findall(jp_txt.strip())), len(_FIM_PT.findall(sem_codigo.strip()))
    if fj >= 3 and fp < (fj + 1) // 2:
        avisos.append(f"possível omissão: {fj} frases no JP, {fp} no PT")
    for t in u.glossario:
        if t.pt and t.pt.lower() not in pt.lower() and not t.genero:
            avisos.append(f"glossário: {t.jp} → '{t.pt}' não aparece no PT (conferir)")
        elif t.genero and t.pt.lower() not in pt.lower():
            avisos.append(f"nome {t.jp} → '{t.pt}' não aparece no PT (pode ter virado pronome; conferir)")
    if re.search(r"\w\((a|as|o|os)\)", sem_codigo):
        avisos.append("forma dupla de gênero (o(a)): escolher pelo contexto ou reformular de modo neutro")
    if u.codigos_coluna:
        decl = set(re.findall(r"｛\d+：|[①♪【】]", u.codigos_coluna))
        reais = set(re.findall(r"｛\d+：|[①♪【】]", u.jp))
        if decl != reais:
            avisos.append(f"coluna codigos ({' '.join(sorted(decl))}) difere dos códigos do JP ({' '.join(sorted(reais))})")
    return pt, erros, avisos


# ---------------------------------------------------------------- caixas (opcional, projeto Oreimo)
class CaixasOreimo:
    """Usa construir.layout + quebra.auditar do projeto para sinalizar caixas ruins (só aviso)."""

    def __init__(self, raiz: str | Path | None = None):
        raiz = Path(raiz) if raiz else Path(__file__).resolve().parents[3]
        sys.path.insert(0, str(raiz / "ferramentas"))
        import construir  # noqa: E402
        import quebra  # noqa: E402
        self.c, self.q = construir, quebra

    def avisos(self, pt: str, fala: bool) -> list[str]:
        boxes = self.c.layout(pt, fala)
        g = self.c._LAYOUT.n_lines(pt.split(), fala) if "¶" not in pt and "＿" not in pt else 0
        sig = self.q.auditar(boxes, g)
        return [f"caixas: {'; '.join(sig)} ({len(boxes)} caixa(s))"] if sig else []


# ---------------------------------------------------------------- planilha inteira
def comparar(entrada: Planilha, saida: Planilha, perfil: Perfil, registros: dict | None = None,
             caixas: CaixasOreimo | None = None) -> dict:
    """Confere a saída contra a entrada. `registros` = {chave: registro do checkpoint} (opcional)."""
    erros, avisos = [], []
    if entrada.cabecalho != saida.cabecalho:
        erros.append(("-", "cabeçalho alterado"))
    if len(entrada.linhas) != len(saida.linhas):
        erros.append(("-", f"número de linhas: entrada {len(entrada.linhas)}, saída {len(saida.linhas)}"))
    edit = {saida.col(c) for c in perfil.editaveis if saida.tem(c)}
    i_pt = saida.col(perfil.pt)
    vistos: dict[str, int] = {}
    n_pt_novo = n_pt_vazio = n_pt_antigo = 0
    for i, (a, b) in enumerate(zip(entrada.linhas, saida.linhas)):
        ln = i + 2
        chave = "|".join(b[saida.col(c)] for c in perfil.id) if perfil.id else str(ln)
        if chave in vistos:
            erros.append((chave, f"identificador duplicado (linhas {vistos[chave]} e {ln})"))
        vistos[chave] = ln
        for k, (x, y) in enumerate(zip(a, b)):
            if k not in edit and x != y:
                erros.append((chave, f"linha {ln}: coluna não editável '{saida.cabecalho[k]}' alterada"))
        if a[i_pt].strip() and a[i_pt] != b[i_pt]:
            erros.append((chave, f"linha {ln}: PT que já existia foi sobrescrito"))
        pt = b[i_pt].strip()
        if not pt:
            n_pt_vazio += 1
            continue
        if a[i_pt].strip():
            n_pt_antigo += 1
        else:
            n_pt_novo += 1
            if registros is not None:
                r = registros.get(chave)
                if not r or r.get("status") != "traduzida" or r.get("pt") != b[i_pt]:
                    erros.append((chave, f"linha {ln}: PT novo sem registro correspondente no checkpoint"))
                elif r.get("jp_sha") != sha(b[saida.col(perfil.jp)]):
                    erros.append((chave, f"linha {ln}: checkpoint de outro JP (unidade trocada?)"))
        c = cod.analisar(b[saida.col(perfil.jp)])
        for e in cod.conferir(pt, c):
            erros.append((chave, f"linha {ln}: {e}"))
        if caixas:
            fal, narr = pessoas(saida.valor(i, perfil.falante), saida.valor(i, perfil.genero_falante))
            fala = bool(fal) and not narr and fal[0].genero != NAO_SE_APLICA
            for av in caixas.avisos(pt, fala):
                avisos.append((chave, f"linha {ln}: {av}"))
    return {"erros": erros, "avisos": avisos, "linhas": len(saida.linhas), "pt_novos": n_pt_novo,
            "pt_preexistentes": n_pt_antigo, "pt_vazios": n_pt_vazio}
