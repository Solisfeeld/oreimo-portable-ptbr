#!/usr/bin/env python3
"""Regressão do T-8 (Dicas O.R.E.), APROVADO DEFINITIVAMENTE pelo Mike em 17/12/2026 (v4); v5 aprovada em 26/12/2026
(só as reticências de 18 Dicas do D1). Referência somente leitura: traducao/AUDITORIA_GLOBAL_06DEZ/T8_APROVADO_V5_26DEZ/.

Uso: python3 testes/teste_t8_dicas_aprovado.py <disco 1|2> <ISO>
Confere na ISO (sem extrair nada para o disco):
 1. as 285 strings das Dicas (120 títulos + 165 páginas; D1 151, D2 134) = as aprovadas, inclusive quebras de linha (_) e título em 2 linhas;
 2. os números do envpsp da faixa da lista O.R.E. (do 1º token das Dicas ao fim do bloco de layout) = os aprovados, salvo os 3 números do
    rodapé Dicas / Voltar, que seguem o padrão único dos rodapés aprovado em 26/12/2026 (RODAPE: escala 0,600 e x 476);
 3. o bloco de layout (figura 296,40 128×128; título 55,42 escala 0,82; descrição 56,80 escala 0,7) = LAYOUT_DICAS.json;
 4. D1: os bytes do patch do EBOOT (jal 0x6b9f8 → 0x21b150 e o código na área livre) = os aprovados.
Sai com 0 se tudo confere; 1 se algo diverge (lista os tokens/faixas)."""
import csv
import json
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import envpsp  # noqa: E402
import isofs  # noqa: E402

REF = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T8_APROVADO_V5_26DEZ"
F = lambda v: round(struct.unpack("<f", struct.pack("<I", v))[0], 4)  # noqa: E731
# rodapé da Lista O.R.E.: token -> valor aprovado em 26/12/2026 (o .dat de referência do T-8, de 17/12, fica com 0,70 e 470)
E060 = struct.unpack("<I", struct.pack("<f", 0.6))[0]
RODAPE = {1: {2778: E060, 2785: E060, 2786: 476}, 2: {2833: E060, 2840: E060, 2841: 476}}


def main(d, iso):
    falhas = []
    toks = [int(r["token"]) for r in csv.DictReader(open(REF / "TOKENS_DICAS.tsv", encoding="utf-8"), delimiter="\t") if r["disco"] == str(d)]
    lay = json.load(open(REF / "LAYOUT_DICAS.json", encoding="utf-8"))[str(d)]
    t_ref = envpsp.tokenize((REF / f"envpsp_D{d}_T8_v5.dat").read_bytes())[1]
    t_iso = envpsp.tokenize(isofs.read_file(iso, "/PSP_GAME/USRDIR/envpsp.dat"))[1]
    if len(t_iso) != len(t_ref):
        falhas.append(f"estrutura do envpsp: {len(t_iso)} tokens × {len(t_ref)} aprovados")
    else:
        dif = [i for i in toks if t_iso[i] != t_ref[i]]
        falhas += [f"string {i} diverge: {t_iso[i][1][:60]!r} × aprovado {t_ref[i][1][:60]!r}" for i in dif]
        a, b = min(toks), lay["tokens"][1]
        num = {i: ("n", RODAPE[d][i]) if i in RODAPE[d] else t_ref[i] for i in range(a, b + 1) if t_ref[i][0] != "s"}
        falhas += [f"número {i} diverge: {t_iso[i]} × {v}" for i, v in num.items() if t_iso[i] != v]
        i = lay["tokens"][0]
        got = {"figura_x_y_l_a": [t_iso[i + k][1] for k in range(4)], "titulo_x_y_escala": [t_iso[i + 4][1], t_iso[i + 5][1], F(t_iso[i + 6][1])],
               "descricao_x_y_escala": [t_iso[i + 9][1], t_iso[i + 10][1], F(t_iso[i + 11][1])]}
        falhas += [f"layout {k}: {got[k]} × {lay[k]}" for k in got if got[k] != lay[k]]
    n_eboot = 0
    if d == 1:
        eb = isofs.read_file(iso, "/PSP_GAME/SYSDIR/EBOOT.BIN")
        for fx in json.load(open(REF / "EBOOT_D1_PATCH_T8.json"))["faixas"]:
            x, y = int(fx["inicio"], 16), int(fx["fim"], 16)
            n_eboot += 1
            if eb[x:y].hex() != fx["aprovado"]:
                falhas.append(f"EBOOT {fx['inicio']}–{fx['fim']}: " + ("patch AUSENTE (bytes da entrega)" if eb[x:y].hex() == fx["entrega"]
                                                                     else "bytes diferentes dos aprovados"))
    print(json.dumps({"disco": d, "iso": str(iso), "strings_dicas": len(toks), "faixas_eboot": n_eboot,
                      "resultado": "OK" if not falhas else "FALHA", "falhas": len(falhas),
                      "por_tipo": {k: sum(f.startswith(k) for f in falhas) for k in ("estrutura", "string", "número", "layout", "EBOOT")}},
                     ensure_ascii=False))
    for f in falhas[:40]:
        print("  -", f)
    return 0 if not falhas else 1


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("1", "2"):
        sys.exit(__doc__)
    sys.exit(main(int(sys.argv[1]), Path(sys.argv[2])))
