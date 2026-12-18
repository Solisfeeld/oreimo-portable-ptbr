#!/usr/bin/env python3
"""Fase 7: monta RESULTADOS_43_ENTRADAS.tsv e copia as capturas decisivas para capturas/<CENA>/ (somente leitura das execuções
em testes/inspecao_v4_f7/). A decisão visual de cada entrada foi feita olhando a captura (Claude, revisão visual); este script
só registra a decisão e a evidência. Uso: python3 montar_resultados.py"""
import csv, json, shutil, glob
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
T = ROOT / "testes/inspecao_v4_f7"
OUT = ROOT / "traducao/disco2/auditoria_pre_integracao/TESTES_INSPECAO_V4"
V = ROOT / "traducao/disco2/auditoria_pre_integracao/BUILD_TESTE_V4/fase6_evidencias/verif43.tsv"

OBJ = "inspeção só-OBJ (construir.py --inspecao)"
PASTA = "inspeção pasta inteira (iso_inspecao_pasta_d2.py --de v4)"
# n -> (execução, tipo de ISO, status visual, status navegação, observação)
D = {}
def ap(ns, exe, iso, sv, sn, obs=""):
    for n in ns: D[n] = (exe, iso, sv, sn, obs)

ap([1, 2], "_CKUR_0017B", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO")
ap([3, 5, 6, 7, 8], "_CKUR_0018A", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO")
ap([4], "pasta_v4__CKUR_0018A_l4c", PASTA, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO",
   "1ª captura (só-OBJ) saiu com o texto em digitação; refeita com espera de estabilidade")
ap([9, 10], "pasta_v4__CKUR_0018B_l4c", PASTA, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO",
   "na só-OBJ a cena travava (JIT 'Jump to invalid address' na obtenção do Record 20); na pasta inteira, 0 erros")
ap([11], "pasta_v4__CKUR_0018B_l4c", PASTA, "APROVADO_VISUALMENTE", "ALCANCADO_RECORD_REAL",
   "Record 20 ('Seguir o instinto') obtido na própria cena (@66) e dado com □ na janela de 1 opção do 1301@77 -> 83,84,85; quebras ＿ conferidas")
ap([12], "pasta_v4__CKUR_0020T_l5", PASTA, "APROVADO_VISUALMENTE", "ALCANCADO_REPLICA_REAL",
   "réplica □ na Conversa a Dois 1400@59 (oráculo 62 -> 65 -> 67, ramo COM 63–71); captura = último quadro antes da troca (modo auto)")
ap([13], "pasta_v4__DSAO_0031A_l4c", PASTA, "NAO_TESTADO", "PENDENTE_GAMEPLAY_RECORD",
   "precisa do Record 21 (obtido em _DSAO_0004A@74); num jogo novo a janela do 1301@16 não abre (sem ícone em @19) e a cena repete o quiz")
ap([14], "pasta_v4__FAYA_0002A_l4c", PASTA, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO",
   "na só-OBJ a automação falhou (WSError) antes do alvo")
ap([15, 17, 18, 19], "_FAYA_0027A", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO")
ap([16], "pasta_v4__FAYA_0027A_l4c", PASTA, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO",
   "1ª captura (só-OBJ) em digitação; refeita")
ap([20], "_FAYA_0032A", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO")
ap([21], "pasta_v4__GSEN_0001T_l5", PASTA, "APROVADO_VISUALMENTE", "ALCANCADO_REPLICA_REAL",
   "réplica □ no 1400@43 (45 -> 48…54, ramo COM 46–56)")
ap([22], "_GSEN_0002A", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO")
ap([23], "_GSEN_0003A", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO")
ap([24, 25], "pasta_v4__GSEN_0003A_l4c", PASTA, "NAO_TESTADO", "PENDENTE_GAMEPLAY_RECORD",
   "precisa do Record 47 (obtido em _GSEN_0000A@85); num jogo novo a janela do 1301@62 não abre (sem ícone em @63)")
ap([26], "pasta_v4__GSEN_0005T_l5", PASTA, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO",
   "na só-OBJ a cena travava (JIT); pasta inteira em modo auto, 0 erros")
ap([27], "_GSEN_0006A", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO",
   "V4@94 (JP@93 +1): associação correta — vizinhas V4@93/@95 conferidas na Fase 7, lote 1")
ap([28], "pasta_v4__GSEN_0009T_l5", PASTA, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO",
   "na só-OBJ a cena travava (JIT); pasta inteira em modo auto")
ap([29], "pasta_v4__GSEN_0013T_l5", PASTA, "APROVADO_VISUALMENTE", "ALCANCADO_REPLICA_REAL",
   "réplica □ no 1400@115 (117 -> 120…124, ramo COM 118–130)")
ap([30], "_GSEN_0014G", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO",
   "título (bloco 700) conferido no cabeçalho do Histórico (△)")
ap([31], "_GSEN_0022A", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO")
ap([32], "pasta_v4__GSEN_0023A_l4c", PASTA, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO",
   "sem escolher o Record 52 no 1301@68 (caminho padrão); na só-OBJ a automação falhou (WSError)")
ap([33], "pasta_v4__GSEN_0025A_l4c", PASTA, "NAO_TESTADO", "PENDENTE_GAMEPLAY_RECORD",
   "precisa do Record 54 (obtido em _GSEN_0024A@83); num jogo novo a janela do 1301@57 não abre (sem ícone em @58)")
ap([34], "_GSEN_0027E", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_ESTADO_JOGO_NOVO",
   "var15 no valor de jogo novo; não prova o estado da rota real")
ap([35], "_GSEN_0027E", OBJ, "NAO_TESTADO", "PENDENTE_GAMEPLAY_VARIAVEL",
   "exclusiva com #34 (var15@11); no jogo novo o bloco @12 é pulado")
ap([36, 37], "_GSEN_0028A", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_ESTADO_JOGO_NOVO",
   "var111@184 no valor de jogo novo executou @185; não prova o estado da rota real")
ap([38], "_KIFK_0003A", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO")
ap([39], "_KIFK_0007A", OBJ, "NAO_TESTADO", "PENDENTE_GAMEPLAY_VARIAVEL",
   "var122@44 desviou de ~43 para depois de 121 no jogo novo; o ｛150：…｝ não foi visto")
ap([40], "pasta_v4__LTAM_0000A_l4c", PASTA, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO",
   "1ª captura (só-OBJ) em digitação; refeita")
ap([41], "_LTAM_0000A", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO")
ap([42], "_LTAM_0001A", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO")
ap([43], "_LTAM_0003A", OBJ, "APROVADO_VISUALMENTE", "ALCANCADO_CAMINHO_PADRAO",
   "título 'Viva os lolicons!' conferido no cabeçalho do Histórico (△)")


def captura(exe, bloco, n):
    base = T / exe
    if (base / "historico").is_dir():
        return base / "historico" / "01_historico.png"
    for sub in ("percorrer/c", "percorrer/u", "execucao/caixas"):
        r = sorted(glob.glob(str(base / sub / f"*_b{bloco:04d}.png")) + glob.glob(str(base / sub / f"*_AKYO_0000A_b{bloco:03d}.png")))
        if r:
            return Path(r[-1]) if sub == "percorrer/u" else Path(r[0])
    return None


linhas = []
for r in csv.DictReader(open(V), delimiter="\t"):
    n = int(r["n"]); exe, iso, sv, sn, obs = D[n]
    b = int(r["idx_v4"])
    cap = captura(exe, b, n) if sv == "APROVADO_VISUALMENTE" else None
    dest = ""
    if cap:
        pasta = OUT / "capturas" / r["cena"]; pasta.mkdir(parents=True, exist_ok=True)
        nome = f"n{n:02d}_V4b{b:03d}_{'pasta' if iso == PASTA else 'obj'}_{cap.name}"
        shutil.copy2(cap, pasta / nome); dest = f"capturas/{r['cena']}/{nome}"
    linhas.append([n, r["cena"], r["idx"], b, r["classificacao"], r["locutor_v4"], r["texto_v4"], sv, sn, iso,
                   f"testes/inspecao_v4_f7/{exe}", dest, obs])
with open(OUT / "RESULTADOS_43_ENTRADAS.tsv", "w", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["n", "cena", "idx_jp", "idx_v4", "classificacao", "locutor_v4", "texto_v4", "status_visual", "status_navegacao",
                "meio", "execucao", "captura", "observacao"])
    w.writerows(linhas)
# folhas de contato das execuções usadas
for exe in sorted({v[0] for v in D.values()}):
    for f in glob.glob(str(T / exe / "*" / "*" / "_folha.png")) + glob.glob(str(T / exe / "*" / "_folha.png")):
        cena = exe.replace("pasta_v4_", "").split("_l")[0] if exe.startswith("pasta") else exe
        cena = cena if cena.startswith("_") else "_" + cena
        p = OUT / "capturas" / cena; p.mkdir(parents=True, exist_ok=True)
        rel = Path(f).relative_to(T / exe)
        shutil.copy2(f, p / f"folha_{exe}_{'_'.join(rel.parts[:-1])}.png")
from collections import Counter
print(Counter(l[7] for l in linhas), Counter(l[8] for l in linhas))
