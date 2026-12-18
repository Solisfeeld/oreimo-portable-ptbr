#!/usr/bin/env python3
"""PENDÊNCIAS GRÁFICAS EM 3 BLOCOS (22/11, após a aprovação da CG201A) — para resolver em poucas rodadas, sem repetir análises.
  A = PRONTO PARA APROVAÇÃO CONJUNTA (candidata existe, verificações técnicas já feitas, nenhum defeito conhecido)
  B = DEPENDE SÓ DE DECISÃO EDITORIAL (escolha entre versões / manter × localizar)
  C = DEFEITO CONCRETO QUE EXIGE RECONSTRUÇÃO MANUAL
Saída: PENDENCIAS_EM_BLOCOS_22NOV.tsv
"""
import csv, collections
from pathlib import Path
P = Path(__file__).resolve().parent.parent
F = "PREPARACAO_FINAL_21NOV/folhas/"; I = "IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/"; AU = "AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/"
L = [
 # bloco, sub, itens, arquivos, o que basta dizer, folha, observação
 ("A", "formalização", "D1 et_bg; D2 et_bg2; pequenos ORN102/103/120/149; CUT_ORN102/103/120/149", 10, "“formalizo os 10”", F + "FORMALIZACAO_CONJUNTA_22nov.png",
  "verificações existentes: hashes, ciclo GIM 0, pequenos = derivação do 128 aprovado (0 px), cut-ins = 128 aprovado (Δ ~2)"),
 ("A", "ícones do sistema (novos, 22/11)", "D1 save/ICON0 'DADOS DE SALVAMENTO'; D2 INSDIR/ICON0 e D2 save/ICON1 'DADOS DE INSTALAÇÃO' (1 imagem, 2 destinos); D2 save/ICON0 'DADOS DE SALVAMENTO'", 4,
  "aprovar as 3 imagens (V e M montados com traços aprovados)", I + "SEIS_ARQUIVOS_localizacao_nova_22nov.png", "legenda aprovada do D1 reaproveitada; só V e M são novos"),
 ("A", "destino interno (sem imagem nova)", "D1 save/ICON1 = ICON0 do D1 JP byte a byte → recebe o ICON0 APROVADO", 1, "confirmar o destino", I + "SEIS_ARQUIVOS_localizacao_nova_22nov.png",
  "depende da ampliação da A3 (PNG dentro do first.dat)"),
 ("A", "Records D2", "ORN123, ORN124, ORN146 (cópias do EN, decisão sua) — ícone 128 + pequeno + cut-in", 9, "aprovar as 3 cópias", "IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/avaliacao/1–3_records_D2*.png", ""),
 ("A", "Records D2", "ORN155 GOLPE ESPECIAL — 128 + pequeno + cut-in", 3, "aprovar", "idem", ""),
 ("A", "Records D2", "ORN100 / ORN101 (はい/いいえ) — 128 + pequeno (imagem do construtor)", 4, "aprovar ou apontar o defeito", AU + "contato/30_image_ornament_2.png",
  "sem aprovação registrada; 04/11 a revisão do D2 ficou suspensa"),
 ("A", "CG/balão", "CG201C 'Gya—' (cópia do seu lettering); KIFK_0028TD (contorno laranja)", 2, "aprovar", "IMAGENS_FINAIS_AUDITORIA_17NOV/folhas (CG201C, avaliacao/5_interface.png)", ""),
 ("A", "Fluxograma D2", "fl_info2.gim + fl_info2.gim.gz (halo corrigido) + image_main/fl_info.gim do D2", 3, "aprovar", "IMAGENS_FINAIS_AUDITORIA_17NOV/folhas (fl_info2)", ""),
 ("A", "Aviso/créditos", "tt_cesa D1 e D2 ('realizada pela equipe Solisfeeld')", 2, "aprovar", "IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/avaliacao/6_creditos_icone.png", ""),
 ("A", "PIC1", "PIC1 D1 e D2 (2 imagens) → raiz + INSDIR + first.dat save/PIC1 (6 destinos)", 6, "aprovar as 2 imagens", AU + "SISTEMA_D1_ICON0_PIC1_save.png; SISTEMA_D2_…",
  "destinos já decididos por você; save/PIC1 depende da A3 tratar PNG no first.dat"),
 ("A", "Minijogo D2", "bd_tbg do D2 (só a linha em romaji, rosa)", 1, "aprovar", AU + "contato/41_image_block_4.png", ""),
 ("A", "A10 (avaliação específica)", "letreiros de missão D1 v1 (4) e D2 v5 (4); glifo Á (deslocado 2 px)", 9, "confirmar ou escolher a alternativa guardada",
  "IMAGENS_FINAIS_AUDITORIA_17NOV/folhas (letreiros); Á: comparação com os outros acentuados a preparar só se você pedir", "alternativas guardadas: D2 v3/v4/v2; D1 = PT da entrega; Á 3 px"),
 ("B", "escolha de versão", "bd_thelp01 D1 e D2 (o mesmo GIM): PT atual (construtor) × corrigida 20/11", 2, "“atual” ou “corrigida”", AU + "BD_THELP01_escolha.png", "depois: 2 linhas no manifesto"),
 ("B", "escolha de versão", "ORN126 'Garotas otaku, unidas!' — recuo do texto", 3, "qual recuo", "IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/avaliacao/1_records_D2.png", "texto já aprovado"),
 ("B", "escolha de versão", "Disco 1 / Disco 2 — 'Disco' NÃO cabe no corpo original (precisa de ~37 px; o círculo dá 32)", 2,
  "V1 (mesma família de fonte, corpo −20 %) · ou manter 'Disc' · ou outra solução", I + "SEIS_ARQUIVOS_localizacao_nova_22nov.png", "V2 (letras originais apertadas) descartada: não cabe / sobrepõe"),
 ("B", "manter × localizar", "BG90A 'きりりん＆くろにゃん 劇場' (título de segmento na arte)", 1, "manter ou localizar", AU + "ampliacoes/letreiros_1x_3.png", ""),
 ("B", "manter × localizar", "CUT_PCUT06–10 cartão de pontos 田村屋 (cut-in exibido)", 5, "manter ou localizar o título do cartão", AU + "ampliacoes/objetos_texto_3x.png", ""),
 ("B", "manter × localizar", "ORN199 '槇島沙織' (uso não determinado)", 2, "manter ou romanizar", "idem", ""),
 ("B", "manter × localizar", "bd_item1 '1up' (D1 e D2)", 2, "manter ou trocar", "idem", ""),
 ("B", "manter × localizar", "START/SELECT (sg_psp_button e first.dat sg_button, D1 e D2)", 4, "recomendação: manter", AU + "contato/33_image_main_2.png; 47_first.dat_1.png", ""),
 ("B", "manter × localizar", "vídeos OP/ED (D1 2, D2 3): cartões de nome e créditos em JP", 5, "manter (como o EN) ou legendar", AU + "videos/*.png", "legendar = reencodar como GEB01/02"),
 ("B", "conteúdo", "9 balões reservados do D2 (Fase 14)", 9, "decisão de conteúdo", AU + "contato/46_image_tukkomi_1.png", ""),
 ("C", "reconstrução manual", "D2 et_bg — cabeçalho dos Extras ainda com o lettering do EN, sem '_' (fora do padrão aprovado em 20/11)", 1,
  "autorizar a refação no padrão do et_bg2 (preservando o fundo do et_bg)", AU + "ET_BG_tres_ocorrencias.png", "+ corrigir o registro copiado do D1 (linha 520 do manifesto)"),
 ("C", "ferramenta (não é imagem)", "ampliar a A3 para trocar PNG dentro do first.dat (save/ICON0, ICON1, PIC1 dos 2 discos)", 6, "autorizar quando quiser integrar", "—",
  "registrado; não executado"),
]


def main():
    o = P / "PENDENCIAS_EM_BLOCOS_22NOV.tsv"
    with open(o, "w", encoding="utf-8", newline="") as fo:
        w = csv.writer(fo, delimiter="\t", lineterminator="\n"); w.writerow(["bloco", "grupo", "itens", "arquivos_ou_destinos", "o_que_basta_dizer", "folha", "observacao"]); w.writerows(L)
    c = collections.Counter(); n = collections.Counter()
    for x in L:
        c[x[0]] += 1; n[x[0]] += x[3]
    print(o, dict(c), "arquivos/destinos:", dict(n))


if __name__ == "__main__":
    main()
