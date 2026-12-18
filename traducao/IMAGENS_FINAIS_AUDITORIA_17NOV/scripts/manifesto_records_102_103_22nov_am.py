#!/usr/bin/env python3
"""Manifesto 22NOV_am (02/12): = 22NOV_al + Records ORN102 / ORN103 APROVADOS DEFINITIVAMENTE (Mike, 02/12) — os seis arquivos EXATOS da folha
folhas/RECORDS_ORN102_ORN103_final_02dez.png (sha256 conferidos; nada regenerado):
  ORN102 (ALUNA DO FUNDAMENTAL): fundo do JP (luz radial, cantos arredondados) + distribuição tonal LEVE (−6%), marca FUNDAMENTAL numa linha (Saira
         ExtraCondensed 900, M corrigido, D/A com peso óptico), cor da tipografia pelo JP, marca clareada (equilíbrio do clareamento leve);
         ícone + pequeno = candidatas/d2/records/aluna_en/orn102_distribuicao_02dez/leve/; cut-in = records_102_103_final_02dez/CUT_ORN102.png
         ("Pegou!" definitivo recomposto sobre o ícone).
  ORN103 (ALUNA DO ENSINO MÉDIO): idem com marca ENSINO MÉDIO numa linha (mesma tipografia/tamanho de FUNDAMENTAL), laranja do JP, marca
         clareada no centro da luz, distribuição tonal MODERADA (−25%); ícone + pequeno = orn103_distribuicao_02dez/moderada/; cut-in =
         records_102_103_conferencia_02dez/CUT_ORN103.png.
Linhas substituídas (aprovação anterior preservada no texto + nova): image_ornament/ORN102, image_main/ORN102, image_ornament/ORN103,
image_main/ORN103, CUT_ORN102, CUT_ORN103. Demais linhas byte a byte."""
import hashlib
from pathlib import Path
IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]; A = "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/records/aluna_en"
AL = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_al.tsv"; AM = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_am.tsv"
assert hashlib.sha256(AL.read_bytes()).hexdigest() == "b4ac11bc4105a2d61fd3eefb7ac6e6136e6b7c4002c59fd61b61af0f1e0a13c2"
assert not AM.exists()
NOVOS = {  # recurso: (arquivo, sha256 esperado = o da folha final, texto da aprovação)
    "image_ornament/ORN102.gim": (f"{A}/orn102_distribuicao_02dez/leve/ORN102_ornament_dist_leve.png", "0466b40efe11bd68",
                                  "APROVADO DEFINITIVO (Mike, 02/12): fundo do JP (luz radial, cantos arredondados, verde-azulado do JP) com distribuição tonal leve (−6%); marca 'FUNDAMENTAL' numa linha (Saira wdth 50/900, M corrigido, peso óptico de D/A); cor da tipografia e sombra pelo JP; marca clareada (equilíbrio do clareamento leve); texto branco intacto"),
    "image_main/ORN102.gim": (f"{A}/orn102_distribuicao_02dez/leve/ORN102_main_dist_leve.png", "804e4634baa1fda5",
                              "APROVADO DEFINITIVO (Mike, 02/12): derivado do ícone aprovado (pequeno-base EN, records_pequenos)"),
    "CUT_ORN102.gim": (f"{A}/records_102_103_final_02dez/CUT_ORN102.png", "90c798020d3f30d2",
                       "APROVADO DEFINITIVO (Mike, 02/12): 'Pegou!' definitivo (lote_final_c_30nov) recomposto ('sobre') sobre o ícone aprovado; 'Pegou!' opaco byte a byte"),
    "image_ornament/ORN103.gim": (f"{A}/orn103_distribuicao_02dez/moderada/ORN103_ornament_dist_moderada.png", "cf3c1d1e5d72ab74",
                                  "APROVADO DEFINITIVO (Mike, 02/12): fundo do JP (luz radial, cantos arredondados, laranja do JP) com distribuição tonal moderada (−25%); marca 'ENSINO MÉDIO' numa linha (mesma tipografia e tamanho de FUNDAMENTAL; M corrigido; peso óptico de D/O), clareada no centro da luz; cor da tipografia e sombra pelo JP; texto branco intacto"),
    "image_main/ORN103.gim": (f"{A}/orn103_distribuicao_02dez/moderada/ORN103_main_dist_moderada.png", "ed5d3c43750b45d2",
                              "APROVADO DEFINITIVO (Mike, 02/12): derivado do ícone aprovado (pequeno-base EN, records_pequenos)"),
    "CUT_ORN103.gim": (f"{A}/records_102_103_conferencia_02dez/CUT_ORN103.png", "574e05ad8cad9e88",
                       "APROVADO DEFINITIVO (Mike, 02/12): 'Pegou!' definitivo (lote_final_c_30nov) recomposto ('sobre') sobre o ícone aprovado; 'Pegou!' opaco byte a byte"),
}
md5 = lambda b: hashlib.md5(b).hexdigest()
linhas = AL.read_text(encoding="utf-8").rstrip("\n").split("\n"); out = []; feitos = set()
for l in linhas:
    c = l.split("\t")
    if len(c) >= 12 and c[0] == "2" and c[1] in NOVOS:
        rel, sha16, txt = NOVOS[c[1]]; p = ROOT / rel; b = p.read_bytes()
        assert hashlib.sha256(b).hexdigest().startswith(sha16), (c[1], hashlib.sha256(b).hexdigest())
        assert p.stat().st_mode & 0o222 == 0, f"{p} não está 0444"
        assert c[1] not in feitos; ant_md5, ant_cam = c[6], c[4]
        c[4], c[5], c[6], c[7] = rel, str(p), md5(b), hashlib.sha256(b).hexdigest()
        c[8] = (c[8] + " | " + txt).strip(" |")
        c[11] = (c[11] + f" | 22NOV_am: versão final Records 02/12; anterior {ant_cam} md5 {ant_md5}").strip(" |")
        feitos.add(c[1])
    out.append("\t".join(c))
assert feitos == set(NOVOS), set(NOVOS) - feitos
AM.write_text("\n".join(out), encoding="utf-8"); AM.chmod(0o444)        # sem quebra final, como o 22NOV_al
assert len(AM.read_text(encoding="utf-8").rstrip("\n").split("\n")) == len(linhas)
print(AM, "sha256", hashlib.sha256(AM.read_bytes()).hexdigest())
