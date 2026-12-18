#!/usr/bin/env python3
"""T-8 — nova proposta (16/12/2026, noite): título em 2 linhas a 0,82, descrição a 0,7 — SIMULAÇÃO VISUAL (só leitura).

Critérios do Mike (AG/PROMPT_MIKE_16DEZ_T8_NOVA_PROPOSTA_TITULO_2_LINHAS.md):
* título sempre a 0,82 (nenhuma redução); título longo em 2 linhas; entrelinha do título = 24 × 0,82 / 0,7 = 28 px (a entrelinha da
  descrição na proporção da escala);
* descrição sempre a 0,7; desce exatamente o que o título cresceu (28 px por linha extra de título): o espaço entre a última linha do
  título e a 1ª da descrição fica igual ao do layout original do jogo (uma linha em branco); páginas com título de 1 linha ficam
  na posição original (nenhum deslocamento acumulado);
* quebras naturais da descrição (regra do projeto: cada linha leva o maior trecho natural que couber; evita só preposição/artigo no
  fim, expressão partida e palavra solta), recalculadas para a nova área livre: com o título em 2 linhas, as linhas 1–3 da descrição
  ficam ao lado do ícone (limite 360 u, o mesmo da E4/AG06, validado no jogo: 0 px no ícone) e as linhas 4–6 abaixo dele (580 u);
  quebras de parágrafo do texto (`__`) preservadas; o texto (palavras e pontuação) é o vigente, sem nenhuma mudança;
* ícone, selo, rodapé e fundo: reais (capturas da entrega, como na simulação da alternativa C);
* título: renderizador validado nas capturas reais a 0,82 (modo "motor" do script da alternativa C); descrição: simulador E4
  (escala 0,68 calibrada = 0,7 do jogo; base ajustada às linhas reais medidas no teste em memória).
Uso: t8_proposta_titulo_2linhas_16dez.py SAIDA
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import t8_simulacao_alternativa_c_16dez as SC  # noqa: E402  (fundos reais, ícones, título validado, descrição, textos)
import e4_revisao_dicas as E  # noqa: E402  (largura em unidades e regras de quebra do projeto)

S, q = SC.S, E.q
PASSO_TIT, PASSO_DESC = 28, 24
Y_TIT, Y_DESC = 56.5, 91.0           # linhas de base (título validado; descrição: com 91, a tinta (alfa ≥ 80) das 6 linhas medidas no
#                                      teste em memória cai exatamente em y 105–117, 129–141, …, 225–237, como no jogo)
LIM_X, ICX, ICY, RODAPE = 292, 296, 40, 244
# títulos em 2 linhas: 4 com a quebra da diagramação aprovada em 16/12 (folha de 15/12); No. 06 = quebra nova (a folha de 15/12 tinha
# o erro "2536"): a gulosa deixaria "do" no fim da 1ª linha (preposição), então "do" desce — PARA CONFERÊNCIA
TITULOS = {2534: ["Cachoeira casamenteira", "do Kiyomizu-dera"], 2542: ["Quanto mais chance", "de vencer, melhor"],
           2578: ["Papel absorvente", "da tradicional loja de washi"], 2670: ["Nem Buda aguenta", "mais de três vezes"],
           2728: ["Não tem como minha irmã ser", "tão fofa assim"]}
ENTRADAS = {"06": (2534, ["2536", "2537", "2538"]), "08": (2542, ["2544", "2545"]), "18": (2578, ["2580", "2581"]),
            "46": (2670, ["2672"]), "64": (2728, ["2730"])}
PRINCIPAL = {"06": 3, "08": 1, "18": 1, "46": 1, "64": 1}   # página mostrada na folha principal (No. 06: a da folha de 15/12)


def ruim(words, j):
    w = words[j - 1]
    if q._base(w) in q.FRACAS and not re.search(r"[,.;:!?…—]", w):
        return True
    return bool(q._expressao_cruza(words, j - 1))


def quebrar_paragrafo(texto, lims):
    """gulosa natural: o maior trecho que couber; recua só diante de quebra ruim ou de palavra solta na última linha"""
    words, out, i = texto.split(), [], 0
    while i < len(words):
        if not lims[len(out):]:
            return None
        lim = lims[len(out)]
        if E.W(" ".join(words[i:])) <= lim:
            out.append(" ".join(words[i:])); break
        j = i + 1
        while j < len(words) and E.W(" ".join(words[i:j + 1])) <= lim:
            j += 1
        k = j
        while k > i + 1 and ruim(words, k):
            k -= 1
        if k == i + 1 and ruim(words, k):
            k = j                                      # nenhuma alternativa: mantém a gulosa
        out.append(" ".join(words[i:k])); i = k
    return out


def quebrar_descricao(texto, n_tit):
    linhas_ao_lado = 4 - (n_tit - 1)                   # 1 linha de título: 4 linhas ao lado do ícone (E4); 2 linhas: 3
    lims = [360] * linhas_ao_lado + [580] * (7 - (n_tit - 1) - linhas_ao_lado)
    out = []
    for k, par in enumerate(texto.split("__")):
        if k:
            out.append("")                             # parágrafo com linha em branco, como no texto vigente
        r = quebrar_paragrafo(par.replace("_", " "), lims[len(out):])
        if r is None:
            return None, lims
        out += r
    return out, lims


def base_pagina(no, pag, n_pags, C1):
    """fundo real sem texto com o selo/setas da página (pág. 1: ▸ se houver mais; última: ◂)"""
    multi = n_pags > 1
    if no in SC.VAZIO and pag == 1:
        return SC.V[no].copy()
    base = SC.trocar_icone(SC.V["08" if (multi and pag < n_pags) else "46"], no)
    if pag > 1:                                          # selo "página N" e seta ◂ de uma captura real com essa página
        ref = SC.rgb(C1 / ("orig_no06_p3_a.png" if pag == 3 else "orig_no06_p2_a.png"))
        base[:, :52] = ref[:, :52]
    return base


def desenhar_pagina(base, tit_linhas, desc):
    A = np.zeros((272, 480), np.float32)
    for k, l in enumerate(tit_linhas):
        A = np.maximum(A, SC.alfa_titulo(l, 0.82, Y_TIT + PASSO_TIT * k))
    As = np.roll(np.roll(A, 1, 0), 1, 1)
    out = base * (1 - 0.85 * As[..., None])
    out = out * (1 - A[..., None]) + A[..., None] * np.array([250, 249, 25], np.float32)
    y0 = Y_DESC + PASSO_TIT * (len(tit_linhas) - 1)
    im = SC.u8(out); tinta = Image.new("L", (480, 272), 0)
    for k, l in enumerate(desc):
        if l:
            S.desenhar_texto(im, l, 55, y0 + PASSO_DESC * k, 0.68, cor=(40, 40, 40))
            tm = Image.new("RGB", (480, 272)); S.desenhar_texto(tm, l, 55, y0 + PASSO_DESC * k, 0.68, cor=(255, 255, 255))
            tinta = Image.fromarray(np.maximum(np.asarray(tinta), np.asarray(tm.convert("L"))))
    t_tit = (A > 0.02) | (As > 0.02); t_desc = np.asarray(tinta) > 0
    return np.asarray(im, np.float32), t_tit, (t_desc, np.asarray(tinta) >= 80)


def medir(t_tit, td):
    """área do ícone: qualquer tinta (alfa > 0, critério estrito); rodapé e extensão vertical: tinta com alfa ≥ 80, o limiar em que o
    simulador reproduz a extensão vertical medida no jogo"""
    t_desc, t_forte = td
    reserv = np.zeros((272, 480), bool); reserv[ICY:ICY + 128, LIM_X:ICX + 128] = True
    t = t_tit | t_desc
    return dict(titulo_fim_x=int(np.where(t_tit.any(0))[0].max()), titulo_fim_y=int(np.where(t_tit.any(1))[0].max()),
                desc_ini_y=int(np.where(t_forte.any(1))[0].min()) if t_forte.any() else None,
                desc_fim_y=int(np.where(t_forte.any(1))[0].max()) if t_forte.any() else None,
                tinta_area_icone=int((t & reserv).sum()), tinta_rodape=int((t_tit | t_forte)[RODAPE:].sum()),
                tinta_rodape_qualquer_alfa=int(t[RODAPE:].sum()))


def main():
    sai = Path(sys.argv[1]); sai.mkdir(parents=True, exist_ok=True)
    TX, PT, _ = SC.textos()
    reg, linhas, anexo = [], [], []
    for no, (ttok, paginas) in ENTRADAS.items():
        n = int(no); tit = TITULOS[ttok]
        assert " ".join(tit) == PT[str(ttok)], ttok
        jp_tit, jp_pags = TX[("jp", n)]; en_tit, en_pags = TX[("en", n)]
        for pag, dtok in enumerate(paginas, 1):
            desc, lims = quebrar_descricao(PT[dtok], len(tit))
            assert desc is not None, dtok
            assert " ".join(w for l in desc for w in l.split()) == " ".join(PT[dtok].replace("_", " ").split()), dtok   # texto intacto
            base = base_pagina(no, pag, len(paginas), SC.C1)
            img, tt, td = desenhar_pagina(base, tit, desc)
            m = medir(tt, td)
            larg = [round(E.W(l), 1) for l in desc]
            reg.append(dict(no=no, pagina=pag, n_paginas=len(paginas), titulo=tit, descricao_token=dtok, descricao=desc,
                            larguras_u=larg, limites_u=lims[:len(desc)], **m))
            assert m["tinta_area_icone"] == 0 and m["tinta_rodape"] == 0, (no, pag, m)
            real_p = SC.C1 / (f"orig_no{no}_p{pag}_a.png" if no == "06" else f"orig_no{no}_a.png")
            real = SC.rgb(real_p) if (pag == PRINCIPAL[no] or no == "06") and real_p.exists() else None
            rot_p = SC.rotular(SC.u8(img), f"No. {no} pág. {pag}/{len(paginas)} — NOVA PROPOSTA (SIMULAÇÃO)",
                               f"título 0,82 em 2 linhas; descrição 0,7 desde y {m['desc_ini_y']}; ícone/rodapé: 0 px", cor=(255, 255, 120))
            if pag == PRINCIPAL[no]:
                jp_img, _ = SC.desenhar_titulo(SC.desenhar_descricao(base, jp_pags[pag - 1].split("_"), Y_DESC), jp_tit, 0.82)
                base_en = SC.trocar_icone(SC.V["46"], no) if no in ("06", "08", "18") else SC.V[no].copy()
                en_img, _ = SC.desenhar_titulo(SC.desenhar_descricao(base_en, en_pags[0].split("_"), Y_DESC, SC.G_EN), en_tit, 0.82, SC.G_EN)
                cols = [SC.rotular(SC.u8(jp_img), f"No. {no} — JP original (SIMULAÇÃO)", f"pág. {pag}/{len(jp_pags)}"),
                        SC.rotular(SC.u8(en_img), f"No. {no} — EN original (SIMULAÇÃO, fonte EN)", "pág. única do EN"),
                        SC.rotular(SC.u8(real), f"No. {no} — PT-BR vigente (CAPTURA REAL)", "título em 1 linha (passa do ícone)"),
                        rot_p]
                linhas.append(cols)
            else:
                anexo.append([SC.rotular(SC.u8(real), f"No. {no} pág. {pag} — PT-BR vigente (CAPTURA REAL)", "")
                              if real is not None else SC.rotular(Image.new("RGB", (480, 272), (40, 40, 40)),
                                                                  f"No. {no} pág. {pag} — vigente", "sem captura desta página"), rot_p])
    def folha(grade, titulo, nome, z=1):
        cw, ch = grade[0][0].width, grade[0][0].height
        F = Image.new("RGB", (len(grade[0]) * (cw + 6), 40 + len(grade) * (ch + 6)), (14, 14, 14))
        ImageDraw.Draw(F).text((8, 10), titulo, fill=(255, 255, 255), font=SC.FB)
        for r, row in enumerate(grade):
            for c, im in enumerate(row):
                F.paste(im, (c * (cw + 6), 40 + r * (ch + 6)))
        if z > 1:
            F = F.resize((F.width * z, F.height * z), Image.NEAREST)
        F.save(sai / nome)
    T = ("T-8 · nova proposta: título 0,82 em 2 linhas, descrição 0,7 uma linha de título abaixo — SIMULAÇÃO "
         "(só o PT vigente é captura real). Nada alterado no EBOOT, fontes, textos, manifesto ou ISOs.")
    folha(linhas, T, "FOLHA_T8_proposta_2linhas_JP_EN_PT_vigente_proposta_1x.png")
    for k, row in enumerate(linhas):   # ampliada 2× por título (vizinho mais próximo, sem suavização)
        folha([row], T, f"FOLHA_T8_proposta_2linhas_2x_No{list(ENTRADAS)[k]}.png", z=2)
    folha(anexo, "T-8 · nova proposta — demais páginas das mesmas entradas (o título aparece em todas as páginas da entrada)",
          "FOLHA_T8_proposta_2linhas_demais_paginas_1x.png")
    json.dump(reg, open(sai / "medidas_proposta_2linhas.json", "w"), ensure_ascii=False, indent=1)
    for r in reg:
        print(r["no"], r["pagina"], "tit fim x", r["titulo_fim_x"], "y", r["titulo_fim_y"], "| desc y", r["desc_ini_y"], "–", r["desc_fim_y"],
              "| ícone", r["tinta_area_icone"], "rodapé", r["tinta_rodape"], "|", " / ".join(r["descricao"]))


if __name__ == "__main__":
    main()
