#!/usr/bin/env python3
"""Pré-integração 17/11 — MANIFESTO DAS TRADUÇÕES TEXTUAIS ESCOLHIDAS (só leitura).
Uma linha por componente textual/técnico a integrar, com origem, caminho, sha256, estado e passo do procedimento.
  python3 manifesto_texto.py"""
import csv, hashlib, sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo"); OUT = Path(__file__).resolve().parent.parent
AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
D1C = ROOT / "build/d1retomada/raiz"; F14 = ROOT / "build/fase14/raiz"


def sha(p):
    p = Path(p)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else ("PASTA" if p.is_dir() else "AUSENTE")


L = []


def add(disco, comp, origem, caminho, estado, passo, obs=""):
    L.append([disco, comp, origem, str(caminho), sha(caminho), estado, passo, obs])


# ---------------- Disco 1
add("1", "ISO PT-BR entregue (base, intocada)", "entrega 01/11", ROOT / "entrega/Oreimo_Disco1_PTBR.iso", "INTEGRADO OFICIALMENTE (entrega)", "—", "md5 53eab2987b900657fc51d702f92518aa; só leitura")
for r in csv.DictReader(open(ROOT / "traducao/RETOMADA_13NOV/CORRECOES_DISCO1.tsv", encoding="utf-8"), delimiter="\t"):
    if r["tipo"] == "texto":
        add("1", f"correção de texto {r['cena']} @{r['idx_jp']}", "auditoria 10/11 + retomada 13/11", D1C / f"traducao/disco1/cenas/{r['cena']}.txt",
            "CANDIDATA (Claude); aguarda decisão do Mike", "D1-3", (r.get("corrigido_na_candidata") or "")[:120])
    else:
        add("1", f"Record (1301) {r['cena']} @{r['idx_jp']}", "estrutura_d1.py (13/11)", D1C / "ferramentas/oreimo_script.py",
            "CANDIDATA; validado no jogo só o Record 53 (EMAN_0041A)", "D1-2", "efeito do patch do construtor; a cena não muda")
add("1", "patch dos Records no construtor (oreimo_script.py)", "Fase 9 (D2), reaproveitado", D1C / "ferramentas/oreimo_script.py", "CANDIDATA; MUDANÇA DE CONSTRUTOR (autorização)", "D1-2 / D2-3", "mesmo arquivo nas raízes D1 e F11/F13/F14 (sha256 d6850aa5…)")
add("1", "candidata textual do Disco 1 (ISO, referência)", "retomada 13/11", D1C / "build/iso_teste/D1_candidata_retomada.iso", "CANDIDATA (testada em parte)", "referência de comparação", "md5 9158d9c2…; deve ser reproduzida pelo build do passo D1-4 antes das imagens")
# ---------------- Disco 2
add("2", "motivos das 2.610 reservas (arquivo de proteção, estratégia B)", "pré-integração 17/11", OUT / "ensaio_2610/motivos_reservas_2610.tsv", "PREPARADO (ensaio OK 2.610/2.610)", "D2-1", "copiar para traducao/disco2/humana/ ANTES de qualquer passo")
add("2", "importação das 2.567 traduções externas", "Fase 11", AP / "FASE11_ENSAIO_IMPORTACAO/IMPORTACAO_SEGURA_2567.tsv", "CANDIDATA (aprovação humana NÃO registrada)", "D2-5", "só chaves vazias; sem --sobrescrever")
add("2", "proteção das 43 (V4) e das 7 restauradas", "Fase 11", AP / "FASE11_ENSAIO_IMPORTACAO/PROTECAO_43_E_7.tsv", "CANDIDATA", "D2-4/D2-5", "")
add("2", "7 falas restauradas (truncamentos)", "Fase 10 (PATCH_RESTAURACAO_7_09NOV)", AP / "PATCH_RESTAURACAO_7_09NOV", "CANDIDATA (testada F10)", "D2-4", "")
add("2", "30 trocas editoriais (29 unidades) + 3 no envpsp", "Fase 13", AP / "FASE13_REVISAO_EDITORIAL_AUTONOMA/ALTERACOES_EDITORIAIS.tsv", "CANDIDATA (Claude)", "D2-6", "16 em cenas já traduzidas por troca condicionada; 13 já embutidas no consolidado")
add("2", "cenas candidatas (269) = F13 + F14", "Fase 13/14", F14 / "traducao/disco2/cenas", "CANDIDATA", "conferência final", "138 diferem do oficial; reprodução esperada após D2-4…D2-6")
add("2", "títulos do Álbum (58 PT + 13 JP reservados)", "Fase 14", AP / "FASE14_RECURSOS_RESTANTES/CANDIDATA_RECURSOS/album.tsv", "CANDIDATA", "D2-8", "copiar após conferir a base do MANIFESTO")
add("2", "envpsp (232 títulos + 3 trocas F13)", "Fase 13/14", AP / "FASE14_RECURSOS_RESTANTES/CANDIDATA_RECURSOS/envpsp.tsv", "CANDIDATA", "D2-7", "sincronizar_envpsp.py --disco 2 deve reproduzir este arquivo")
add("2", "fala @100 de _DSAO_0003T: 'Era só vir como Bajeena, ué.'", "preferência editorial do Mike 14/11", ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/PROPOSTAS_TEXTO/_DSAO_0003T.txt", "ESCOLHIDA (Mike) — NÃO está na F14", "D2-6", "acompanha o balão DSAO_0003TB 'como' do manifesto de imagens")
add("2", "_FAYA_0014A @32 'Eu sou uma garota séria......'", "CORRECOES_TRABALHO_07NOV", AP / "CORRECOES_TRABALHO_07NOV.tsv", "NA CANDIDATA F14; aguarda confirmação do Mike", "—", "decisão pendente (erro real de sentido)")
add("2", "nó do Fluxograma 「彼方のマンション。」 → 'O apartamento da Kanata.'", "retomada 17/11 (lote 01)", ROOT / "traducao/RETOMADA_TRADUCAO_17NOV/lote01_fluxograma_d2/fluxograma_extra.tsv", "CANDIDATA", "D2-10", "exige fluxograma.tabela() ler este arquivo (mudança de ferramenta) ou sobrepor map_lote01.dat")
add("2", "map.dat do Fluxograma (resultado esperado)", "retomada 17/11 (lote 01)", ROOT / "traducao/RETOMADA_TRADUCAO_17NOV/lote01_fluxograma_d2/map_lote01.dat", "CANDIDATA", "D2-10 (conferência)", "= map.dat da F14 com só o nó trocado")
add("2", "candidata F14 (ISO, referência)", "Fase 14", F14 / "build/iso_teste/F14_candidata_recursos.iso", "CANDIDATA (testada em parte)", "referência de comparação", "sha256 d731d2eb…")

with open(OUT / "MANIFESTO_TEXTO.tsv", "w", encoding="utf-8") as fh:
    fh.write("disco\tcomponente\torigem\tcaminho\tsha256\testado\tpasso_do_procedimento\tobservacao\n")
    for x in L: fh.write("\t".join(x) + "\n")
print(len(L), "componentes;", sum(1 for x in L if x[4] == "AUSENTE"), "ausentes")
for x in L:
    if x[4] == "AUSENTE": print("  AUSENTE:", x[1], x[3])
