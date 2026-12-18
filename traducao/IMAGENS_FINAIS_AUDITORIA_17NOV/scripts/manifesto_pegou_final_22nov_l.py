#!/usr/bin/env python3
"""Manifesto 22NOV_l (30/11): = 22NOV_k com o 'Pegou!' FINAL (lote aprovado pelo Mike em 30/11) nas 117 texturas CUT_ORN:
* D1 63 (CUT_ORN01–64 menos o 47) e D2 45 da propagação → arquivo final + APROVADO (definitivo);
* D2 9 Records (102, 103, 120, 123, 124, 126, 146, 149, 155) → arquivo final ('Pegou!' aprovado), estado do ÍCONE preservado (continua pendente no
  seu grupo: derivado/conferir — a A3 segue sem aplicá-los até a aprovação do Record);
* exceções: D1 CUT_ORN47 (edição do Mike) intocado; D2 CUT_ORN100/101 — mesmo arquivo, mas o texto passa a PENDENTE: o 'Sim/Não' antigo é REJEITADO
  (registrado em 29/11) e o 22NOV_k o marcava como aprovado por engano; aguardam os PNGs do SIM/NÃO do Figma.
Demais linhas = k byte a byte. Confere md5 de cada arquivo final contra o MD5SUMS do lote e a proteção contra gravação."""
import hashlib
from pathlib import Path

IF = Path(__file__).resolve().parents[1]; ROOT = IF.parents[1]
K = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_k.tsv"; L = IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_l.tsv"
assert hashlib.sha256(K.read_bytes()).hexdigest() == "177259857186ef405e02b7676120c91373a4e64d4e473ce18cefd7e8ae7627b1"
assert not L.exists(), "22NOV_l já existe"
LOTE = "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_b_30nov"
FIN = LOTE + "/u_miolo/e_olho/simetrico/final"
md5s = {l.split()[1].split("final/")[-1]: l.split()[0] for l in (ROOT / LOTE / "MD5SUMS_lote_final.txt").read_text().splitlines()}
RECORDS = {102, 103, 120, 123, 124, 126, 146, 149, 155}
APROV = ("APROVADO (Mike, 30/11, definitivo) — 'Pegou!' LOTE FINAL: matriz polida (borda geométrica, faixa ≤ 0,38 do GET!, topo do P aplainado) + 'e' 1 px "
         "mais largo + miolo do 'u' limpo + olho do 'e' limpo + topo do olho simétrico; mesma geometria nos 2 discos; PNG → GIM → PNG sem diferença")
linhas = K.read_text(encoding="utf-8").split("\n"); out = []; feitos = {"aprov": 0, "records": 0, "simnao": 0}
for l in linhas:
    c = l.split("\t")
    if len(c) >= 12 and c[1].startswith("CUT_ORN"):
        d, k = c[0], int(c[1][7:].split(".")[0])
        if (d == "2" and k in (100, 101)):
            c[8] = ("CANDIDATA REJEITADA — 'Sim/Não' antigo (rejeitado pelo Mike em 29/11); aguarda os PNGs do SIM/NÃO do Figma para recompor com o 'Pegou!' "
                    "final (30/11). NÃO aplicar.")
            c[11] = (c[11] + " | 22NOV_l: estado corrigido para pendente (o 22NOV_k o marcava como aprovado por engano); arquivo inalterado").strip(" |")
            feitos["simnao"] += 1
        elif not (d == "1" and k == 47):
            rel = f"{FIN}/D{d}/CUT_ORN{k:02d}.png"; b = (ROOT / rel).read_bytes()
            md5 = hashlib.md5(b).hexdigest(); assert md5 == md5s[f"D{d}/CUT_ORN{k:02d}.png"], rel
            assert (ROOT / rel).stat().st_mode & 0o222 == 0, f"{rel} não está protegido"
            ant = c[6]
            c[4] = rel; c[5] = str(ROOT / rel); c[6] = md5; c[7] = hashlib.sha256(b).hexdigest()
            if d == "2" and k in RECORDS:
                icone = c[8].split("·", 1)[1].strip() if "·" in c[8] else c[8]
                c[8] = f"'Pegou!' FINAL (lote aprovado pelo Mike em 30/11) sobre o ícone traduzido · {icone}"
                feitos["records"] += 1
            else:
                c[2] = "'Pegou!' lote final (30/11), aprovado"; c[8] = APROV; feitos["aprov"] += 1
            c[11] = (c[11] + f" | 22NOV_l: lote final 30/11 (anterior md5 {ant})").strip(" |")
    out.append("\t".join(c))
assert feitos == {"aprov": 108, "records": 9, "simnao": 2}, feitos
L.write_text("\n".join(out), encoding="utf-8"); L.chmod(0o444)
print(L, feitos, "sha256", hashlib.sha256(L.read_bytes()).hexdigest())
