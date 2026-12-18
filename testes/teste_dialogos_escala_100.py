#!/usr/bin/env python3
"""Regressão permanente do T-5 (padrão definitivo do Mike, 17/12/2026 —
traducao/AUDITORIA_GLOBAL_06DEZ/PROMPT_MIKE_17DEZ_T5_APROVACAO_100_AUDITORIA_LINGUISTICA.md):
todos os diálogos da tradução brasileira, nos dois discos, ficam no tamanho normal (100 %), sem ampliação, redução nem efeito
gradual ｛N：…｝, mesmo onde o JP e o EN usam escala.

Verificações:
 1. arquivos de cena oficiais (traducao/disco1/cenas e traducao/disco2/cenas): nenhum PT com ｛N：｝;
 2. OBJ montados EM MEMÓRIA com o construtor oficial, como no build (D1: reserva EN; D2: --base-jp, reserva JP), e as cenas sem PT
    copiadas da base: nenhum bloco de texto com ｛N：｝, salvo as exceções registradas abaixo (cena de depuração, fora do jogo);
 3. testes NEGATIVOS (cada mutação TEM de ser detectada): escala reinserida no PT (ampliação e redução); escala no OBJ montado;
    PT apagado numa fala com escala no JP (a reserva JP traria a escala de volta).
Não muda nada. Uso: python3 testes/teste_dialogos_escala_100.py
"""
import contextlib
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir  # noqa: E402
import oreimo_script as osc  # noqa: E402
import tradfile  # noqa: E402

ESCALA = re.compile(r"｛(\d+)：")
# cena de depuração (não alcançável no jogo normal; T-7 pendente): o bloco de teste 「ほげほげ」 do D1 vem com escala do JP/EN
EXCECOES = {("1", "AASTARTPOINT")}
FALHAS = []


def ok(cond, msg):
    print(("OK    " if cond else "FALHA ") + msg)
    if not cond:
        FALHAS.append(msg)


def ler_cenas(d):
    return {p.stem: tradfile.parse(p)[1] for p in sorted((ROOT / f"traducao/disco{d}/cenas").glob("*.txt"))}


def v_pt(cenas):
    return [f"{c}@{e.idx}: {ESCALA.findall(e.pt)}" for c, ents in cenas.items() for e in ents if e.pt and ESCALA.search(e.pt)]


def montar(d, cenas, so=None):
    """OBJ de cada cena como o construtor monta no build oficial do disco d."""
    ext = ROOT / "build/extraido"
    rd_jp = osc.ResDat.load(ext / f"disco{d}_jp/RES.DAT")
    rd_base = rd_jp if d == "2" else osc.ResDat.load(ext / f"disco{d}_en/RES.DAT")
    construir.SEM_INGLES = d == "2"
    names = construir.load_names(disco=d)
    out = {}
    for n in (so or rd_base.scene_names()):
        ents = cenas.get(n)
        if ents and any(e.pt for e in ents):
            rep = dict(unidades_pt=0, caixas_extras=0, fallback_en=0, fallback_jp=0, linha_max=0, sem_unidade=[],
                       nome_sem_traducao=set())
            with contextlib.redirect_stdout(io.StringIO()):
                out[n] = construir.build_scene(rd_jp.obj(n), ents, names, rep)
        else:
            out[n] = rd_base.obj(n)
    construir.SEM_INGLES = False
    return out


def v_obj(d, objs):
    p = []
    for n, ob in objs.items():
        try:
            blocos = osc.parse_obj(ob).blocks
        except Exception:  # noqa: BLE001  (arquivos da RES.DAT que não são cena)
            continue
        for j, b in enumerate(blocos):
            t = getattr(b, "text", None)
            if t and ESCALA.search(t) and (d, n.lstrip("_")) not in EXCECOES:
                p.append(f"D{d} {n} bloco {j}: {ESCALA.findall(t)}")
    return p


def main():
    tot = {}
    for d in "12":
        cenas = ler_cenas(d)
        n_pt = sum(1 for ents in cenas.values() for e in ents if e.pt)
        pr = v_pt(cenas)
        ok(not pr, f"D{d}: {n_pt} unidades com PT nos arquivos de cena, nenhuma com ｛N：｝" + (f" — {len(pr)}: {pr[:4]}" if pr else ""))
        objs = montar(d, cenas)
        pr = v_obj(d, objs)
        ok(not pr, f"D{d}: {len(objs)} arquivos montados/base, nenhum bloco de texto com ｛N：｝ (exceção: cena de depuração)"
           + (f" — {len(pr)}: {pr[:4]}" if pr else ""))
        tot[d] = cenas

    print("\n# testes NEGATIVOS controlados (cada mutação TEM de ser detectada)")
    c2 = tot["2"]
    alvo = next((c, e) for c in sorted(c2) for e in c2[c] if e.pt and ESCALA.search(e.jp or ""))
    c, e = alvo
    original = e.pt
    for esc in ("150", "80"):
        e.pt = f"｛{esc}：{original}｝"
        ok(bool(v_pt(c2)), f"detecta: escala ｛{esc}：｝ reinserida no PT ({c}@{e.idx})")
        ok(bool(v_obj("2", montar("2", c2, [c]))), f"detecta: escala ｛{esc}：｝ no OBJ montado ({c})")
    e.pt = ""
    ok(bool(v_obj("2", montar("2", c2, [c]))), f"detecta: PT apagado numa fala com escala no JP — reserva JP com escala ({c}@{e.idx})")
    e.pt = original
    ok(not v_obj("2", montar("2", c2, [c])), f"controle: estado restaurado sem escala ({c})")

    print(f"\nRESUMO: {'TUDO OK' if not FALHAS else f'{len(FALHAS)} FALHA(S)'}")
    sys.exit(1 if FALHAS else 0)


if __name__ == "__main__":
    main()
