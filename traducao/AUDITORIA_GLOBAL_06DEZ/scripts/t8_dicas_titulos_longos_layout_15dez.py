#!/usr/bin/env python3
"""T-8 / Dicas (15/12/2026): nova DIAGRAMAÇÃO da folha de SIMULAÇÃO dos 6 títulos longos de Dicas do D1 (pedido do Mike: nenhuma letra
dentro da área pontilhada do ícone; título quebrado se preciso). Texto, fonte (FONTE_A_agudo_v1_desl2.pgf), escalas (título 0,81 /
corpo 0,68), cores, contorno, x 55, entrelinha 24, fundo e pontilhado = os da folha de 06/12 (`conferencia_textual_06dez.py` +
`e4_simulacao_dicas.py`); prova: o modo "antes" reproduz a folha de 06/12 pixel a pixel.
Layout novo: o título quebra só em espaço, pelo maior trecho que termine antes do pontilhado (x 296, com 3 px de folga para o contorno),
sem deixar preposição/artigo/conjunção no fim da linha; 2ª linha do título a 28,5 px (= entrelinha do corpo 24 × 0,81/0,68); a descrição
desce exatamente uma linha (24 px) só quando o título ocupa 2 linhas; as quebras da descrição não mudam. Mede a tinta dentro do
pontilhado (x 296–440, y 40–170) e no rodapé (y ≥ 244). SIMULAÇÃO, não captura. Uso: python3 … SAIDA_DIR"""
import csv, hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
AQUI = Path(__file__).resolve().parent; ROOT = AQUI.parents[2]
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(AQUI))
import e4_simulacao_dicas as S  # noqa: E402
import conferencia_textual_06dez as CT  # noqa: E402

CAIXA = (296, 40, 440, 170); RODAPE_Y = 244; LIM_X = CAIXA[0] - 3
ENTRE_TIT = 24.0 * 0.81 / 0.68
NAO_FIM = {"a", "o", "as", "os", "de", "da", "do", "das", "dos", "e", "em", "na", "no", "nas", "nos", "um", "uma", "que", "por", "para",
           "com", "sem", "se", "ao", "à", "mais", "tão", "aonde", "onde"}


def fim_x(s, x0, escala, contorno=True):
    m, _ = S.alfa_linha(s, escala); a = np.asarray(m); cols = np.where(a.max(0) > 0)[0]
    return int(round(x0)) + int(cols.max()) + (1 if contorno else 0)


# Quebras escolhidas onde a quebra gulosa partiria uma expressão (regra do projeto: não partir expressão/nome, não deixar palavra
# solta nem preposição/artigo no fim). Mesmos caracteres do título (conferido: " ".join == título).
QUEBRAS = {"2542": ["Quanto mais chance", "de vencer, melhor"],            # gulosa: "… vencer," / "melhor" (palavra solta)
           "2578": ["Papel absorvente", "da tradicional loja de washi"],   # gulosa: "… da tradicional" / "loja de washi" (parte o nome)
           "2593": ["Irmão mais velho da Kirino,", "não é?"],             # gulosa: "… Kirino, não" / "é?"
           "2670": ["Nem Buda aguenta", "mais de três vezes"]}             # gulosa: "… de três" / "vezes"


def quebrar(t, P, token=None):
    if token in QUEBRAS:
        assert " ".join(QUEBRAS[token]) == t, token
        assert all(fim_x(l, P["x0"], P["escala_tit"]) < LIM_X for l in QUEBRAS[token]), token
        return QUEBRAS[token]
    if fim_x(t, P["x0"], P["escala_tit"]) < LIM_X:
        return [t]
    w = t.split(" "); linhas = []
    while w:
        k = len(w)
        while k > 1 and fim_x(" ".join(w[:k]), P["x0"], P["escala_tit"]) >= LIM_X:
            k -= 1
        while 1 < k < len(w) and w[k - 1].lower().strip(",.") in NAO_FIM:
            k -= 1
        linhas.append(" ".join(w[:k])); w = w[k:]
    return linhas


def pagina(fundo, chave, tit_linhas, desc, P, rotulo):
    """= S.pagina, com o título em N linhas e a descrição deslocada; devolve também a máscara de tinta do texto"""
    im, _ = S.pagina(fundo, fundo, chave, None, [], P, rotulo=rotulo)
    tinta = Image.new("RGB", (480, 272), (0, 0, 0))
    for k, l in enumerate(tit_linhas):
        y = P["y_tit"] + k * ENTRE_TIT
        S.desenhar_texto(im, l, P["x0"], y, P["escala_tit"], cor=(255, 255, 0), contorno=(70, 70, 0))
        S.desenhar_texto(tinta, l, P["x0"], y, P["escala_tit"], cor=(255, 255, 255), contorno=(255, 255, 255))
    dy = 24.0 * (len(tit_linhas) - 1)
    for k, l in enumerate(desc):
        y = P["y0"] + dy + k * P["passo"]
        S.desenhar_texto(im, l, P["x0"], y, P["escala"]); S.desenhar_texto(tinta, l, P["x0"], y, P["escala"], cor=(255, 255, 255))
    return im, np.asarray(tinta.convert("L")) > 0


def main(saida):
    saida = Path(saida); saida.mkdir(parents=True, exist_ok=True)
    env = {r[0]: r for r in csv.reader(open(ROOT / "traducao/disco1/sistema/envpsp.tsv", encoding="utf-8", newline=""), delimiter="\t")}
    rev = list(csv.DictReader(open(CT.REV, encoding="utf-8"), delimiter="\t"))
    desc = {r["token"]: r["pt_revisado"].split("_") for r in rev if r["disco"] == "1"}
    cap_jp, cap_pt = Image.open(S.CAP_JP).convert("RGB"), Image.open(S.CAP_PT).convert("RGB")
    P = dict(escala=0.68, x0=55, y0=92.0, passo=24.0, escala_tit=0.81, y_tit=56.0, cap_pt=cap_pt)
    fundo = S.tile(cap_jp, 0, 0)
    antes, depois, med = [], [], []
    for t in CT.TIT_LONGOS:
        dtok = next((k for k in (str(int(t) + 2), str(int(t) + 3), str(int(t) + 1)) if k in desc), None)
        d = desc.get(dtok, []); tit = env[t][3]; rot = f"D1 título {t} (+ descrição {dtok}) — SIMULAÇÃO"
        ia, ma = pagina(fundo, (1, t), [tit], d, P, rot)
        linhas = quebrar(tit, P, t)
        gulosa = quebrar(tit, P)
        ib, mb = pagina(fundo, (1, t), linhas, d, P, rot + (" — título em 2 linhas" if len(linhas) > 1 else ""))
        antes.append((ia, rot)); depois.append((ib, rot + (" · título em 2 linhas" if len(linhas) > 1 else "")))
        x0, y0, x1, y1 = CAIXA
        med.append(dict(token=t, descricao=dtok, titulo=tit, titulo_linhas=linhas, quebra_gulosa=gulosa,
                        titulo_fim_x=[fim_x(l, P["x0"], P["escala_tit"]) for l in linhas],
                        descricao_linhas=len(d), tinta_no_pontilhado_antes=int(ma[y0:y1 + 1, x0:x1 + 1].sum()),
                        tinta_no_pontilhado_depois=int(mb[y0:y1 + 1, x0:x1 + 1].sum()),
                        tinta_no_rodape_depois=int(mb[RODAPE_Y:].sum()),
                        ultima_linha_tinta_y=int(np.where(mb.any(1))[0].max())))
    titulo = "D1 — títulos longos de Dicas (SIMULAÇÃO; tracejado = região do ícone; fundo da captura D2)"
    g_antes = S.grade(antes, 2, titulo)
    ref = Image.open(S.SAI / "SIM_titulos_longos_D1.png").convert("RGB")
    rep = bool(np.array_equal(np.asarray(g_antes), np.asarray(ref)))
    print("modo 'antes' reproduz a folha de 06/12 pixel a pixel:", rep); assert rep
    out = saida / "SIM_titulos_longos_D1_diagramacao_15dez.png"
    S.grade(depois, 2, titulo + " — título fora do ícone").save(out)
    json.dump(dict(reproduz_folha_06dez=rep, limite_x_titulo=LIM_X, entrelinha_titulo=round(ENTRE_TIT, 2), paginas=med),
              open(saida / "medidas_diagramacao.json", "w"), ensure_ascii=False, indent=1)
    for m_ in med:
        print(m_["token"], m_["titulo_linhas"], m_["titulo_fim_x"], "pontilhado antes/depois", m_["tinta_no_pontilhado_antes"],
              m_["tinta_no_pontilhado_depois"], "rodapé", m_["tinta_no_rodape_depois"], "última y", m_["ultima_linha_tinta_y"])
    print(out.name, hashlib.md5(out.read_bytes()).hexdigest())


if __name__ == "__main__":
    main(sys.argv[1])
