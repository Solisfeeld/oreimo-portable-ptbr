#!/usr/bin/env python3
"""G-6 (15/12/2026): cut-in PEGOU! do ORN120 (D2) = versão traduzida do lote 30/11 (manifesto 22NOV_ap, linha 453) + correção E5 A
(só o RGB dos texels de alfa 0 recebe a cor dominante dos transparentes do JP; texels visíveis e alfa intactos). Mesma técnica da
candidata A do E5 (`AG/scripts/e5_transparencias_07dez.py`). Verifica: visíveis/alfa idênticos à versão de 30/11, codificador da A3
(encode_to_gim P8) decodifica idêntico, e a simulação bilinear 2× do E5 (JP / 30/11 / final). Grava só em SAIDA.
Uso: build/venv/bin/python g6_orn120_cutin_e5_15dez.py SAIDA_DIR"""
import hashlib, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import e5_transparencias_07dez as e5  # noqa: E402

ROOT = e5.ROOT
SRC = ROOT / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_c_30nov/D2/CUT_ORN120.png"
SRC_MD5 = "6aa646f26aecddcbd371857bb592eb86"
JP_RES = ROOT / "build/extraido/disco2_jp/RES.DAT"
CHAVE = "image_cutin/CUT_ORN120.gim"


def main(saida):
    saida = Path(saida); saida.mkdir(parents=True, exist_ok=True)
    b = SRC.read_bytes(); assert hashlib.md5(b).hexdigest() == SRC_MD5, "origem 30/11 mudou"
    P = np.array(Image.open(SRC).convert("RGBA"))
    jp = [g for k, g in e5.percorrer(JP_RES.read_bytes()) if k.endswith(CHAVE)]
    J = e5.rgba(jp[0])
    cor = e5.cor_jp(J)
    alvo = cor[0][0]
    tr = P[..., 3] == 0
    antes = sorted(set(map(tuple, P[tr][:, :3].tolist())))
    C = P.copy(); C[tr, :3] = alvo
    pb, g3, vis_ok, a3_ok = e5.verificar_a3(C, P)
    out = saida / "CUT_ORN120_G6_FINAL_traduzido_30nov_E5A.png"
    out.write_bytes(pb)
    _, mj = e5.metricas(J); _, mp = e5.metricas(P); _, mc = e5.metricas(C)
    vis = P[..., 3] > 0
    print(f"origem 30/11 md5 {SRC_MD5} (ok) · {P.shape[1]}×{P.shape[0]}")
    print(f"cor dos transparentes do JP: {cor} · alvo {alvo}")
    print(f"RGB dos transparentes antes: {antes[:5]}{' …' if len(antes) > 5 else ''} ({int(tr.sum())} texels)")
    print(f"texels visíveis: {int(vis.sum())} · visíveis RGBA e alfa idênticos à 30/11: {vis_ok}")
    print(f"diferenças só em texels de alfa 0: {bool(np.array_equal((C != P).any(-1), (C != P).any(-1) & tr))}"
          f" ({int((C != P).any(-1).sum())} texels)")
    print(f"A3 (encode_to_gim P8 → decodifica idêntico): {a3_ok}")
    print(f"simulação 2× franja escura/clara (pior fundo): JP {mj[0]}/{mj[1]} · 30/11 {mp[0]}/{mp[1]} · final {mc[0]}/{mc[1]}")
    print(f"cores RGBA: final {len(set(map(tuple, C.reshape(-1, 4).tolist())))}")
    print(f"{out.name} md5 {hashlib.md5(pb).hexdigest()} sha256 {hashlib.sha256(pb).hexdigest()}")
    assert vis_ok and a3_ok


if __name__ == "__main__":
    main(sys.argv[1])
