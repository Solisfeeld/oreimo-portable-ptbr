#!/usr/bin/env python3
"""Atribuição: Solisfeeld = nome próprio do GRUPO responsável pela tradução brasileira (S maiúsculo, f minúsculo; nunca "SolisFeeld");
usar sempre essa grafia nas atribuições (GLOSSARIO.md §1). URLs/nomes de arquivo mantêm a grafia própria.
Manifesto ISOLADO atualizado (18/11) — só LÊ traducao/PRE_INTEGRACAO_ATUALIZADA_17NOV/MANIFESTO_IMAGENS_ESCOLHIDAS.tsv
(506 linhas) e VALIDACAO_TECNICA.tsv desta pasta; grava MANIFESTO_IMAGENS_FINAIS_18NOV.tsv aqui. Nada oficial é alterado.
  * substitui as 9 linhas CUT_ORN dos Records 102/103/120/123/124/126/146/149/155 (agora sobre o ícone traduzido);
  * acrescenta as candidatas desta rodada (ícones 128 e 64×48 dos 9 Records, CG201C, CG302A–311A, KIFK_0028TD,
    et_bg/et_bg2, fl_info2, créditos tt_cesa/PIC1, ICON0), com md5/sha256 e o estado de aprovação de cada uma.
  python3 atualizar_manifesto_final.py
"""
import csv, hashlib
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
BASE = ROOT / "traducao/PRE_INTEGRACAO_ATUALIZADA_17NOV/MANIFESTO_IMAGENS_ESCOLHIDAS.tsv"
VAL = OUT / "VALIDACAO_TECNICA.tsv"

APROVADO_PODRE = "PODRE — APROVADO — ARTE EDITADA MANUALMENTE PELO USUÁRIO (Mike, 18/11): versão final fornecida/editada pelo usuário — usar exatamente esta arte"
APROVADO_ALUNA = ("APROVADO DEFINITIVO (Mike, 18/11): '{}' na estrutura do EN (spray, brilho, altura e entrelinha do EN; Saira peso 636); "
                  "marca '{}' em duas linhas, mesmo tamanho nos ORN102/103 — 2 px de margem, vão de 1 px entre letras (versal 32,3 px), "
                  "distância entre as linhas reduzida em 2 px (12,5 px)")
ESTADO = {
    149: (APROVADO_PODRE, "derivado da arte aprovada do Mike"),
    120: ("APROVADO (Mike, 18/11: 'continua sendo a base aprovada') + ajuste pontual de 5 px no raio", "derivado do ícone aprovado — conferir"),
    126: ("TEXTO APROVADO 'Garotas otaku, unidas!' (uma linha); POSIÇÃO: decisão pendente (recuo)", "derivado — conferir"),
    102: (APROVADO_ALUNA.format("ALUNA DO / FUNDAMENTAL", "FUNDA / MENTAL"), "derivado do ícone aprovado (pequeno-base EN)"),
    103: (APROVADO_ALUNA.format("ALUNA DO / ENSINO MÉDIO", "ENSINO / MÉDIO"), "derivado do ícone aprovado (pequeno-base EN)"),
    123: ("CÓPIA DO EN (decisão do Mike) — aguarda conferência", "derivado — conferir"),
    124: ("CÓPIA DO EN (decisão do Mike) — aguarda conferência", "derivado — conferir"),
    146: ("CÓPIA DO EN (decisão do Mike) — aguarda conferência", "derivado — conferir"),
    155: ("CANDIDATA — aguarda avaliação (GOLPE ESPECIAL na fonte do LUTAR/DEFENDER 14 px)", "derivado — conferir"),
}
OUTROS = {
    "CG201C.gim": "CÓPIA DO LETTERING 'Gya—' DESENHADO PELO MIKE — aguarda conferência",
    "KIFK_0028TD.gim": "CANDIDATA — contorno verde → laranja da borda (pedido do Mike) — aguarda avaliação",
    "et_bg2.gim.gz": "CANDIDATA — D2 (20/11, tipografia aprovada pelo Mike): mesma fonte de pixel e acabamento do D1, romanização do EN do D2 com 'nai_omake' ('_' como no JP e no D1, mesmo glifo e kerning), 1 px entre letras e 4 entre palavras; placa rosa do JP até x 238 e trecho lilás do JP (x 239–317); resto = JP — d2_extras_lettering.py — aguarda aprovação final",
    "et_bg.gim.gz": "CANDIDATA — D1 (20/11, aprovada visualmente pelo Mike como referência): lettering pixel a pixel (fonte de pixel no estilo do EN do D2, romanização do EN do D1 sem mudança, núcleo/sombra do EN do D2, 1 px entre letras e 3 entre palavras) sobre a placa do JP — d1_extras_lettering.py; D2 et_bg: versão de 17/11 — aguarda aprovação final",
    "fl_info2.gim + fl_info2.gim.gz": "APROVADO (Mike, 18/11) quanto a fonte, tamanho, espaçamento, comprimento e posição de 'Informações' (geometria do JP); a borda pontilhada é a moldura original do painel (idêntica ao JP) — mantida",
    "first.dat:logo/tt_cesa.gim": "CANDIDATA (20/11) — tela de aviso da tradução: versão aprovada (endereço em 1 linha) com 'realizada pela equipe Solisfeeld.' no lugar de 'feita pelo projeto Solisfeeld.' (Solisfeeld = equipe de tradução) — tt_cesa_pt.py — aguarda avaliação",
    "ISO:PSP_GAME/PIC1.PNG": "CANDIDATA — créditos PT-BR no fundo do menu do PSP: 'Tradução brasileira de fã' / 'por Solisfeeld' (18/11: 2 linhas sem link, estilo/cor do EN; grafia do grupo corrigida para Solisfeeld — pic1_creditos.py) — aguarda avaliação",
    "ISO:PSP_GAME/ICON0.PNG": "APROVADO (Mike, 18/11) — 'DADOS DE INSTALAÇÃO' da referência do Figma sobre o ícone JP, peso dos kanas, corpo +1 px (cedilha original encostada no traço)",
}


def sha(p, alg="sha256"):
    return hashlib.new(alg, Path(p).read_bytes()).hexdigest()


def destino(chave):
    if chave.startswith("first.dat:"):
        return ("first.dat › logo/tt_cesa.gim (GIM 5) — mecanismo pronto (18/11): construir.py --first-png logo/tt_cesa.gim=<PNG> "
                "(ferramentas/first_raiz.py; teste testes/teste_first_raiz.py 36/36)")
    if chave.startswith("ISO:"):
        return (f"raiz da ISO {chave[4:]} (PNG) — mecanismo pronto (18/11): construir.py --raiz-iso /{chave[4:]}=<PNG> "
                "(ferramentas/first_raiz.py; teste testes/teste_first_raiz.py)")
    return "RES.DAT: todas as entradas " + " e ".join(f"'{c.strip()}'" for c in chave.split("+")) + ", codificadas no formato da textura JP (P8)"


def main():
    man = list(csv.DictReader(open(BASE, encoding="utf-8"), delimiter="\t")); campos = list(man[0])
    val = list(csv.DictReader(open(VAL, encoding="utf-8"), delimiter="\t"))
    por_chave = {(v["disco"], v["chave(s) de destino"]): v for v in val}
    novos_cut = {}
    for v in val:
        c = v["chave(s) de destino"]
        if c.startswith("CUT_ORN"):
            novos_cut[(v["disco"], c)] = v
    out = []; trocadas = 0
    for r in man:
        r = dict(r)
        if (r["disco"], r["recurso"]) in novos_cut:
            v = novos_cut[(r["disco"], r["recurso"])]; k = int(r["recurso"][7:-4]); arq = OUT / v["candidata"]
            r.update(candidata_escolhida=str(arq.relative_to(ROOT)), caminho_completo=str(arq), md5=sha(arq, "md5"), sha256=sha(arq),
                     aprovacao_visual="'Pegou!' FINAL (aprovado) sobre o ícone traduzido · ícone: " + ESTADO[k][1],
                     observacao=f"18/11: substitui o cut-in com ícone JP · validação técnica {v['técnico']} · ciclo GIM {v['ciclo GIM: px ≠']} px")
            trocadas += 1
        out.append(r)
    acrescentadas = 0
    for v in val:
        c = v["chave(s) de destino"]
        if c.startswith("CUT_ORN"):
            continue
        arq = OUT / v["candidata"]
        if c.startswith("image_ornament/") or c.startswith("image_main/"):
            k = int(c.split("ORN")[1][:-4]); est = ESTADO[k][0] if c.startswith("image_ornament/") else ESTADO[k][1]
            grupo = "R. Records do Disco 2 (auditoria 17/11)"
        elif c.startswith("CG3"):
            est = "CANDIDATA — 'Mudança de perspectiva / Visão de…' (F14 + correção dos defeitos) — aguarda avaliação"; grupo = "S. CGs de perspectiva (F14)"
        else:
            est = OUTROS.get(c, "CANDIDATA — aguarda avaliação"); grupo = "T. auditoria JP×EN×PT 17/11"
        r = {k_: "" for k_ in campos}
        r.update(disco=v["disco"], recurso=c, grupo=grupo, original_jp="", candidata_escolhida=str(arq.relative_to(ROOT)), caminho_completo=str(arq),
                 md5=sha(arq, "md5"), sha256=sha(arq), aprovacao_visual=est, ppsspp="não testado no jogo (só textura)", destino_integracao=destino(c),
                 observacao=f"validação técnica {v['técnico']}: {v['tamanho']}, {v['cores']} cores, ciclo GIM {v['ciclo GIM: px ≠']}")
        out.append(r); acrescentadas += 1
    with open(OUT / "MANIFESTO_IMAGENS_FINAIS_18NOV.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=campos, delimiter="\t"); w.writeheader(); w.writerows(out)
    print(f"{len(man)} linhas de base; {trocadas} cut-ins substituídos; {acrescentadas} linhas acrescentadas → {len(out)} linhas")


if __name__ == "__main__":
    main()
