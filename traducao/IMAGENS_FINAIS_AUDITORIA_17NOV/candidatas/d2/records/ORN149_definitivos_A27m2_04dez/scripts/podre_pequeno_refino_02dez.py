#!/usr/bin/env python3
"""ORN149 — pequeno 64×48 EXPERIMENTAL (02/12, pedido do Mike: refinar seguindo o acabamento do pequeno EN). Nada formalizado.

Medição (antes de mexer): contra o próprio ícone, o pequeno EN é explicado bem melhor por uma redução BICÚBICA EM LUZ LINEAR
(pré-mult., sRGB → linear → 48×48 → sRGB: erro médio 6,4; nas letras 6,9) do que pela redução sRGB LANCZOS (10,6; letras 14,4).
O pequeno JP é a redução sRGB (3,5). Ou seja: boa parte do "retoque" do EN nas letras é esse modo de redução, que mantém os traços
brancos finos claros (meio-tom 128 → 170–180) em vez de afundá-los no vermelho.
O pequeno atual (podre_derivados_definitivos_02dez) usa o método dos Records (records_pequenos.pequeno) com a redução sRGB nos px em
que o PT difere do EN — por isso as letras PT ficam mais apagadas que as do EN.
Redução linear em TODO o pequeno (ORN149_main_linear.png, só referência — descartada): as letras clareiam como no EN, mas o branco
invade as contraformas do O e do D e o brilho alarga (letras mais pesadas) — não é melhora.
CANDIDATA (ORN149_main_refino.png) = pequeno atual + valores da redução linear SÓ no miolo dos traços das letras: px cuja cobertura do
branco das letras (G/255 dos px opacos da matriz na caixa das letras, média por área 128→48) é ≥ 0,65. Contraformas, bordas,
caveira, personagem e vórtice ficam como no pequeno atual (sem engrossar, sem nitidez geral, mesmo enquadramento).
Redução linear = o MESMO método (base EN; dif. < 2 → px do pequeno EN; 2–8 → EN + dif.; ≥ 8 → redução PT; paleta do pequeno EN), só
trocando a redução (nos dois ícones, PT e EN) pela redução em luz linear bicúbica. Enquadramento 48×48 em x 0, colunas 48–63 vazias.
Saída: candidatas/d2/records/podre_pequeno_refino_02dez/
  build/venv/bin/python podre_pequeno_refino_02dez.py"""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import podre_derivados_final_02dez as DF  # noqa: E402

LIMIAR_MIOLO = 0.65
RP = DF.RP; REC = DF.REC; OUT = REC / "podre_pequeno_refino_02dez"; B = DF.B
MATRIZ = REC / "podre_R_retoque_02dez/ORN149_ornament_R_retoque.png"; ATUAL = REC / "podre_derivados_definitivos_02dez/ORN149_main.png"


def lin(c):
    c = c / 255; return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def srgb(v):
    v = np.clip(v, 0, 1); return 255 * np.where(v <= 0.0031308, v * 12.92, 1.055 * v ** (1 / 2.4) - 0.055)


def reduz_linear(img):
    """pré-mult. em luz linear, BICUBIC 128→48; devolve RGBa (pré-mult. sRGB-codificado como o PIL 'RGBa') em float"""
    a = np.array(img.convert("RGBA")).astype(float); al = a[..., 3] / 255
    r = lambda x: np.array(Image.fromarray(x.astype(np.float32), "F").resize((48, 48), Image.BICUBIC))
    A = np.clip(r(al), 0, 1); rgb = np.stack([r(lin(a[..., i]) * al) for i in range(3)], -1) / np.maximum(A[..., None], 1e-6)
    s = srgb(rgb); return np.dstack([s * A[..., None], A * 255])


def pequeno_linear(base128, base_peq, pt128):
    """= records_pequenos.pequeno com reduz_linear no lugar de RGBa LANCZOS"""
    jb, pb = reduz_linear(base128), reduz_linear(pt128); d = pb - jb
    ps = RP._pm(base_peq); reg = ps[:48, :48] + d
    reg[..., 3] = np.clip(reg[..., 3], 0, 255); reg[..., :3] = np.clip(reg[..., :3], 0, reg[..., 3:4])
    muda = np.abs(d).max(-1) >= 2; forte = np.abs(d).max(-1) >= 8
    reg[forte] = pb[forte]; ps[:48, :48][muda] = reg[muda]
    out = np.array(base_peq); out[:48, :48][muda] = RP._de_pm(ps[:48, :48])[muda]
    return Image.fromarray(out, "RGBA"), dict(px_EN_mantidos=int((~muda).sum()), px_EN_mais_dif=int((muda & ~forte).sum()), px_reducao_PT=int(forte.sum()))


def main():
    OUT.mkdir(exist_ok=False)
    b128 = Image.open(B / "en/image_ornament__ORN149.gim.png").convert("RGBA"); bpq = Image.open(B / "en/image_main__ORN149.gim.png").convert("RGBA")
    ic = Image.open(MATRIZ).convert("RGBA")
    bruto, info = pequeno_linear(b128, bpq, ic); pq = RP.na_paleta(bruto, bpq)
    p = OUT / "ORN149_main_linear.png"; pq.save(p); p.chmod(0o444)
    li = np.array(pq); at = np.array(Image.open(ATUAL).convert("RGBA"))
    mz = np.array(ic).astype(float); w = np.where(mz[..., 3] > 128, mz[..., 1] / 255, 0); caixa = np.zeros((128, 128), bool); caixa[0:80, 50:128] = True
    cob = np.zeros((48, 64)); cob[:, :48] = np.array(Image.fromarray((w * caixa).astype(np.float32), "F").resize((48, 48), Image.BOX))
    miolo = cob >= LIMIAR_MIOLO; h = at.copy(); h[miolo] = li[miolo]
    p = OUT / "ORN149_main_refino.png"; Image.fromarray(h, "RGBA").save(p); p.chmod(0o444)
    info["px_trocados_no_miolo_das_letras"] = int((h != at).any(-1).sum()); info["limiar_cobertura"] = LIMIAR_MIOLO
    a = h
    res = dict(metodo="pequeno atual + redução linear bicúbica (acabamento medido do pequeno EN) só no miolo dos traços das letras", **info,
               referencia_linear_total=dict(arquivo="ORN149_main_linear.png", sha256=hashlib.sha256((OUT / "ORN149_main_linear.png").read_bytes()).hexdigest()),
               dimensoes=list(pq.size), cores=int(len(np.unique(a.reshape(-1, 4), axis=0))),
               colunas_48_63_transparentes=bool((a[:, 48:, 3] == 0).all()), transparentes=int((a[..., 3] == 0).sum()),
               cor_transparente=np.unique(a[a[..., 3] == 0], axis=0).tolist(),
               px_diferentes_do_atual=int((a != at).any(-1).sum()), ciclo_gim=DF.ciclo_gim(p, "image_main/ORN149.gim"),
               sha256=hashlib.sha256(p.read_bytes()).hexdigest(), md5=hashlib.md5(p.read_bytes()).hexdigest())
    (OUT / "medidas.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
