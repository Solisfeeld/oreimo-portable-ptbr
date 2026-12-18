#!/usr/bin/env python3
"""G-7 (15/12/2026): candidata do ORN126 (D2, image_ornament/ORN126.gim) com o recuo do JP (8,7 px da faixa verde à 1ª letra,
medidos ao longo do eixo inclinado por `IF/scripts/medir_recuo_126.py`). Usa o MESMO gerador do ícone aprovado
(`IF/scripts/records_126.py`, 17/11-E: "Garotas otaku, unidas!", Liberation Sans 11 px, 14,9°, mesma cor, mesma linha inclinada
do EN, paleta do JP); a única variável é o início do texto ao longo dessa linha (X_INICIO). Antes, prova que X_INICIO 17 reproduz o
ícone aprovado pixel a pixel. Grava só em SAIDA; não toca no aprovado nem nos derivados (pequeno, cut-in).
Uso: build/venv/bin/python g7_orn126_recuo_jp_15dez.py SAIDA_DIR"""
import hashlib, json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image
IF = Path(__file__).resolve().parents[2] / "IMAGENS_FINAIS_AUDITORIA_17NOV"
sys.path.insert(0, str(IF / "scripts"))
import records_126 as r  # noqa: E402
import medir_recuo_126 as m  # noqa: E402

APROVADO = IF / "candidatas/d2/records/ORN126_ornament.png"
ALVO = 8.7


def gerar(x0):
    """o corpo do records_126.main(), com X_INICIO como parâmetro e sem gravar"""
    j = np.array(Image.open(r.JP).convert("RGBA")); e = np.array(Image.open(r.EN).convert("RGBA"))
    cob_en = r.render(["Otaku Girls Unite"], None); me = r.texto_jp(e); alvo_med = np.median(e[me][:, :3].astype(float))
    melhor = None
    for c in range(40, 160, 2):
        v = 255 * (1 - cob_en) + c * cob_en; sel = v < 225
        err = abs(np.median(v[sel]) - alvo_med) + 0.5 * abs(v.min() - e[me][:, :3].min())
        if melhor is None or err < melhor[0]:
            melhor = (err, c)
    cor = melhor[1]
    mj = r.texto_jp(j)
    buraco = cv2.dilate(mj.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    limpo = cv2.inpaint(np.ascontiguousarray(j[..., :3][..., ::-1]), buraco.astype(np.uint8), 2, cv2.INPAINT_TELEA)[..., ::-1]
    out = j.copy(); out[buraco, :3] = limpo[buraco]
    cob, larg = r.render_linha(r.FRASE, x0, r.ESPAC)
    f3 = out[..., :3].astype(float) * (1 - cob[..., None]) + cor * cob[..., None]
    out[..., :3] = np.clip(np.round(f3), 0, 255).astype(np.uint8)
    mudou = (out.astype(int) != j.astype(int)).any(-1)
    pal = np.unique(j.reshape(-1, 4), axis=0).astype(float)
    idx = ((out[mudou].astype(float)[:, None] - pal[None]) ** 2).sum(2).argmin(1)
    out[mudou] = pal[idx].astype(np.uint8)
    return out, cob, larg, cor


def main(saida):
    saida = Path(saida); saida.mkdir(parents=True, exist_ok=True)
    A = np.array(Image.open(APROVADO).convert("RGBA"))
    R17, _, _, cor = gerar(r.X_INICIO)
    rep = bool(np.array_equal(R17, A))
    print(f"reprodução do aprovado (X_INICIO {r.X_INICIO}): {rep} · cor {cor} · recuo aprovado {m.recuo(A)['recuo']:.2f}")
    assert rep
    # busca o X_INICIO (passo 0,05) cujo recuo medido é o mais próximo de 8,7
    res = []
    for x0 in np.arange(22.5, 25.01, 0.05):
        x0 = round(float(x0), 2); C, cob, larg, _ = gerar(x0); res.append((abs(m.recuo(C)["recuo"] - ALVO), x0, m.recuo(C)["recuo"]))
    res.sort(); _, x0, rec = res[0]
    C, cob, larg, _ = gerar(x0)
    mr = m.recuo(C)
    # corte à direita: cobertura que sairia da textura (render numa tela maior, mesma geometria)
    t = r.FRASE; f_cob_total = None
    out = saida / f"ORN126_ornament_G7_CAND_recuo_JP_8.7px_x{x0}.png"
    Image.fromarray(C, "RGBA").save(out); b = out.read_bytes()
    dif_fora = int(((C.astype(int) != A.astype(int)).any(-1) & ~((cob > 0) | (r.render_linha(t, r.X_INICIO, r.ESPAC)[0] > 0))).sum())
    info = dict(x_inicio=x0, recuo_px=round(rec, 2), recuo_aprovado_px=round(m.recuo(A)["recuo"], 2), ultimo_px_texto=mr["ultimo_px"],
                ultimo_px_aprovado=m.recuo(A)["ultimo_px"], px_diferentes_do_aprovado_fora_da_area_do_texto=dif_fora,
                cores=len(np.unique(C.reshape(-1, 4), axis=0)), md5=hashlib.md5(b).hexdigest(), sha256=hashlib.sha256(b).hexdigest(),
                busca=[(x, round(v, 2)) for _, x, v in sorted(res, key=lambda z: z[1])])
    json.dump(info, open(saida / "medidas_G7.json", "w"), indent=1, ensure_ascii=False)
    print({k: v for k, v in info.items() if k != "busca"})


if __name__ == "__main__":
    main(sys.argv[1])
