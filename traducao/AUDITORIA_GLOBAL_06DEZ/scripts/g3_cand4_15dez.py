#!/usr/bin/env python3
"""G-3 (pedido do Mike de 15/12/2026): CAND4 do lettering ESCOLHER / USAR? do os_icon, refinada a partir da N2. NÃO vigente.

1. gera a textura com `lettering_os_icon_v3.py` (parâmetros fixos abaixo; D2 com os círculos do JP, como a N2);
2. aplica a correção E5 vigente do os_icon nos dois discos (candidata B, sangramento, mesma fórmula de
   `e5_transparencias_07dez.sangramento`), só na zona nova; o resto da textura é a vigente byte a byte (`sangrar_zona`);
3. verifica: células 4–5 (USOU!!) idênticas à textura vigente (v6 + E5 B) byte a byte; fora das faixas dos rótulos (e, no D2, dos
   círculos do JP) idêntica à vigente; ≤ 256 cores; codificador da A3 (P8) decodifica idêntico; métricas pela mesma função das folhas
   de 06/12 (`folha_lettering_v2.metricas`), para JP, EN, vigente, N2 e CAND4;
4. folhas JP × EN × v6 vigente × N2 × CAND4, por disco: 1:1, ×10 sem suavização (com grade) e simulação 2× bilinear (alfa não
   pré-multiplicado, como a filtragem do PPSSPP), sobre branco,
   preto, cinza e transparente (xadrez); mais os PNGs isolados.

  g3_cand4_15dez.py SAIDA
"""
import hashlib
import io
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[3]
AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from e5_transparencias_07dez import sangramento, verificar_a3  # noqa: E402
import folha_lettering_v2 as FL  # noqa: E402

PY = str(ROOT / "build/venv/bin/python")
PARAM = ["--tx", "0.9", "--ty", "0.85", "--pos-usar", "0,5.2,10.2,15.3,21.0", "--q-larg", "5", "--q-haste", "2.65",
         "--pos-escolher", "0,5.2,9,14.25,19,23.2,28,33.25"]
ET = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV"
REF = {
    1: dict(JP=ET / "_trabalho/png/d1/jp/image_main__os_icon.gim.png", EN=ET / "_trabalho/png/d1/en/image_main__os_icon.gim.png",
            v6=AG / "CANDIDATAS_D1_07DEZ/candidatas_sobre_manifesto/D1__image_main__os_icon.gim__CANDIDATA_B_sobre_manifesto.png",
            N2=AG / "P03_P02_lettering_os_icon/candidatas_v21_06dez/d1_os_icon_CAND3_N2_g21_leve_t0.85_ESCOLHER_USAR.png"),
    2: dict(JP=ET / "_trabalho/png/d2/jp/image_main__os_icon.gim.png", EN=ET / "_trabalho/png/d2/en/image_main__os_icon.gim.png",
            v6=AG / "E5_TRANSPARENCIAS_07DEZ/candidatas/D2__image_main__os_icon.gim__CANDIDATA_B.png",
            N2=AG / "P03_P02_lettering_os_icon/candidatas_v21_06dez/d2_os_icon_CAND3_N2_g21_leve_t0.85_ESCOLHER_USAR_circuloJP.png"),
}
FUNDOS = [("branco", (255, 255, 255)), ("preto", (0, 0, 0)), ("cinza", (128, 128, 128)), ("transparente", None)]
FONTE = ImageFont.truetype(str(next((ROOT / "ferramentas/fontes/notosansjp").glob("*.ttf"))), 13)


def rgba(p):
    return np.array(Image.open(p).convert("RGBA"))


def sobre(im, cor, quad=4):
    if cor is None:
        f = Image.new("RGB", im.size, (205, 205, 205)); d = ImageDraw.Draw(f)
        for y in range(0, im.height, quad):
            for x in range(0, im.width, quad):
                if (x // quad + y // quad) % 2:
                    d.rectangle([x, y, x + quad - 1, y + quad - 1], fill=(150, 150, 150))
    else:
        f = Image.new("RGB", im.size, cor)
    f.paste(im, (0, 0), im)
    return f


def bilinear_direto(im, tam):
    """Ampliação bilinear com alfa NÃO pré-multiplicado (cada canal filtrado separadamente), como a filtragem de textura do
    PPSSPP em OpenGL 2×; é assim que o RGB dos texels transparentes (franja / correção E5) aparece. (O resize RGBA do Pillow
    pré-multiplica e esconderia esse efeito.)"""
    return Image.merge("RGBA", [b.resize(tam, Image.BILINEAR) for b in im.split()])


def folha(dest, titulo, versoes, modo):
    """versoes [(rótulo, RGBA 240×64)]; modo: '1x' (ícones inteiros, células 0 e 2), 'zoom' (faixa do rótulo ×10 com grade),
    'bilinear' (ícone inteiro 2× bilinear, mostrado ×2 sem suavização)."""
    blocos = []
    for cel in (0, 2):
        for nome_f, cor in FUNDOS:
            linha = []
            for rot, a in versoes:
                im = Image.fromarray(a, "RGBA")
                if modo == "zoom":
                    c = im.crop((0, cel * 40 + 26, 44, cel * 40 + 40)).resize((440, 140), Image.NEAREST)
                    c = sobre(c, cor, 10)
                    d = ImageDraw.Draw(c)
                    for x in range(0, 440, 10): d.line([(x, 0), (x, 139)], fill=(110, 110, 110))
                    for y in range(0, 140, 10): d.line([(0, y), (439, y)], fill=(110, 110, 110))
                elif modo == "bilinear":
                    c = bilinear_direto(im.crop((0, cel * 40, 64, cel * 40 + 40)), (128, 80))
                    c = sobre(c, cor, 8).resize((256, 160), Image.NEAREST)
                else:
                    c = sobre(im.crop((0, cel * 40, 64, cel * 40 + 40)), cor, 2)
                linha.append(c)
            blocos.append((f"{'ESCOLHER' if cel == 0 else 'USAR?'} — {nome_f}", linha))
    cw, ch = blocos[0][1][0].size
    cw = max(cw, 130)                 # rótulos das colunas legíveis no modo 1:1
    pad, top, lw = 6, 44, 150
    W = lw + len(versoes) * (cw + pad) + pad
    H = top + len(blocos) * (ch + pad) + pad
    o = Image.new("RGB", (W, H), (230, 230, 230)); d = ImageDraw.Draw(o)
    d.text((pad, 4), titulo, fill=(0, 0, 0), font=FONTE)
    for j, (rot, _) in enumerate(versoes):
        d.text((lw + j * (cw + pad), 24), rot, fill=(0, 0, 0), font=FONTE)
    for i, (rot, linha) in enumerate(blocos):
        y = top + i * (ch + pad)
        d.text((pad, y + ch // 2 - 8), rot, fill=(0, 0, 0), font=FONTE)
        for j, c in enumerate(linha):
            o.paste(c, (lw + j * (cw + pad), y))
    o.save(dest)


def sangrar_zona(vig, B, zona):
    """Textura vigente fora da zona; na zona, a textura gerada (visíveis e alfa) com o sangramento da E5 B (mesma fórmula de
    `e5_transparencias_07dez.sangramento`: RGB do transparente vizinho da arte = média ponderada pelo alfa dos visíveis vizinhos,
    diagonais com peso 0,5), dentro do limite de 256 cores da P8: as cores de sangramento novas ocupam as entradas livres
    (median cut); se não houver entradas, cada uma vai para a cor de sangramento já existente mais próxima. Os transparentes da zona
    longe da arte recebem a cor dos transparentes longe da arte da vigente."""
    from collections import Counter
    from e5_transparencias_07dez import viz8
    C = vig.copy()
    C[zona] = B[zona]
    vis = C[..., 3] > 0
    alvo = (C[..., 3] == 0) & viz8(vis) & zona
    A = C.astype(float); H, W = C.shape[:2]
    soma = np.zeros((H, W, 3)); peso = np.zeros((H, W))
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dy == dx == 0:
                continue
            sh = np.zeros_like(A)
            ys, yd = (slice(max(dy, 0), H + min(dy, 0)), slice(max(-dy, 0), H + min(-dy, 0)))
            xs, xd = (slice(max(dx, 0), W + min(dx, 0)), slice(max(-dx, 0), W + min(-dx, 0)))
            sh[yd, xd] = A[ys, xs]
            w = sh[..., 3] / 255.0 * (1.0 if dy == 0 or dx == 0 else 0.5)
            soma += sh[..., :3] * w[..., None]; peso += w
    cores = np.clip(soma[alvo] / np.maximum(peso[alvo], 1e-9)[:, None] + 0.5, 0, 255).astype(np.uint8)
    t_vig = vig[(vig[..., 3] == 0)]
    longe_cor = Counter(map(tuple, t_vig[:, :3].tolist())).most_common(1)[0][0]
    longe = (C[..., 3] == 0) & ~alvo & zona
    C[longe, :3] = longe_cor; C[longe | alvo, 3] = 0
    fixas = {tuple(x) for x in C[~alvo].reshape(-1, 4).tolist()}
    livre = 256 - len(fixas)
    exist = np.array(sorted({x[:3] for x in fixas if x[3] == 0}), float)
    dist = {tuple(x) for x in cores.tolist()}
    if livre >= len(dist):
        novas = cores
    elif livre > 0:
        im = Image.fromarray(cores.reshape(-1, 1, 3), "RGB").quantize(colors=livre, method=Image.Quantize.MEDIANCUT)
        novas = np.array(im.convert("RGB")).reshape(-1, 3)
    else:
        novas = exist[((cores[:, None].astype(float) - exist[None]) ** 2).sum(2).argmin(1)].astype(np.uint8)
    C[alvo, :3] = novas
    return C


def main():
    sai = Path(sys.argv[1]).resolve()
    for sub in ("candidatas", "folhas", "isolados", "_tmp"):
        (sai / sub).mkdir(parents=True, exist_ok=True)
    linhas_met, rel = [], []
    for d in (1, 2):
        bruto = sai / f"_tmp/d{d}_bruto.png"
        cmd = [PY, str(Path(__file__).resolve().parent / "lettering_os_icon_v3.py"), str(d), str(bruto)] + PARAM + \
              (["--circulo-jp"] if d == 2 else [])
        log = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
        B = rgba(bruto)
        vig = rgba(REF[d]["v6"])
        # zona nova = faixas dos rótulos das células 0–3 (linha do topo−2 até o fim da célula, x < 45) e, no D2, os círculos do JP,
        # mais 1 px em volta (transparentes vizinhos); o resto (inclusive as células 4–5, USOU!!) vem da textura VIGENTE, byte a byte.
        # Assim o sangramento (E5 B) dos rótulos novos é o da candidata, e o do resto continua o vigente (a quantização global do
        # sangramento escolheria outras cores para os transparentes do USOU!! se fosse aplicada à textura inteira).
        zona = np.zeros(B.shape[:2], bool)
        for cel, cap in ((0, 31), (1, 31), (2, 30), (3, 30)):
            zona[cel * 40 + cap - 2:cel * 40 + 40, :45] = True
            if d == 2:
                zona[cel * 40:cel * 40 + cap - 1, :] = True
        from scipy.ndimage import binary_dilation
        zona = binary_dilation(zona, np.ones((3, 3), bool)); zona[160:] = False
        res = sangramento(B)            # E5 B na textura inteira, como na etapa E5 (e nas CAND3 com correção de 07/12)
        assert res[0] is not None, res[1]
        C = res[0]
        vis_ok = bool((C[..., 3] == B[..., 3]).all() and (C[B[..., 3] > 0] == B[B[..., 3] > 0]).all())
        usou_igual = bool((C[160:] == vig[160:]).all())
        uv = vig[160:, :, 3] > 0
        usou_vis = bool((C[160:][uv] == vig[160:][uv]).all() and (C[160:, :, 3] == vig[160:, :, 3]).all())
        dt = np.abs(C[160:].astype(int) - vig[160:].astype(int))[..., :3][~uv]
        # simulação 2× bilinear do USOU!! (células 4–5) sobre os 4 fundos: diferença máxima entre candidata e vigente
        sim = []
        for _, cor in FUNDOS:
            f = [np.array(sobre(bilinear_direto(Image.fromarray(x[160:], "RGBA"), (128, 160)), cor, 8)).astype(int)
                 for x in (C, vig)]
            sim.append(int(np.abs(f[0] - f[1]).max()))
        dif_fora = int(((C != vig).any(-1) & ~zona).sum())
        transp_zona = (C[..., 3] == 0) & zona
        _, _, _, a3_ok = verificar_a3(C, C)
        cores = len(np.unique(C.reshape(-1, 4), axis=0))
        dest = sai / f"candidatas/d{d}_os_icon_CAND4_N2refinada_ESCOLHER_USAR{'_circuloJP' if d == 2 else ''}_E5B.png"
        b = io.BytesIO(); Image.fromarray(C, "RGBA").save(b, format="PNG"); dest.write_bytes(b.getvalue())
        rel.append(dict(d=d, dest=dest, md5=hashlib.md5(dest.read_bytes()).hexdigest(),
                        sha=hashlib.sha256(dest.read_bytes()).hexdigest(), usou=usou_igual, fora=dif_fora, cores=cores,
                        a3=a3_ok, log=log, vis=vis_ok, zona=int(zona.sum()), usou_vis=usou_vis, dt=int(dt.max()) if dt.size else 0, sim=sim))
        versoes = [("JP", rgba(REF[d]["JP"])), ("EN", rgba(REF[d]["EN"])), ("v6 vigente (E5 B)", vig),
                   ("N2 (CAND3, 06/12)", rgba(REF[d]["N2"])), ("CAND4 (nova)", C)]
        arqs = [REF[d]["JP"], REF[d]["EN"], REF[d]["v6"], REF[d]["N2"], dest]
        for (rot, a), arq in zip(versoes, arqs):
            tag = rot.split(" ")[0]
            Image.fromarray(a, "RGBA").save(sai / f"isolados/d{d}_{tag}_1x.png")
            Image.fromarray(a, "RGBA").resize((640, 2400), Image.NEAREST).save(sai / f"isolados/d{d}_{tag}_10x.png")
            for cel in (0, 2):
                m = FL.metricas(a[cel * 40:(cel + 1) * 40])
                linhas_met.append([f"D{d}", str(cel), rot, str(Path(arq).relative_to(ROOT))] +
                                  [str(v) for v in m.values()])
                cab = list(m.keys())
        for modo, nome in (("1x", "1x_nativa"), ("zoom", "x10_sem_suavizacao"), ("bilinear", "sim2x_bilinear")):
            folha(sai / f"folhas/D{d}_{nome}.png", f"D{d} os_icon — {nome.replace('_', ' ')} — JP × EN × v6 × N2 × CAND4", versoes, modo)
    with open(sai / "METRICAS_CAND4.tsv", "w", encoding="utf-8") as f:
        f.write("disco\tcelula\tversao\tarquivo\t" + "\t".join(cab) + "\n")
        for l in linhas_met:
            f.write("\t".join(l) + "\n")
    for f in (sai / "_tmp").iterdir(): f.unlink()
    (sai / "_tmp").rmdir()
    for r in rel:
        print(f"D{r['d']}: {r['dest'].relative_to(ROOT)}")
        print(f"   md5 {r['md5']}  sha256 {r['sha']}")
        print(f"   visíveis e alfa = textura gerada: {r['vis']}; zona nova {r['zona']} px; USOU!! (células 4–5): bytes = vigente {r['usou']}, visíveis e alfa = vigente {r['usou_vis']}, RGB dos transparentes difere até {r['dt']}, sim. 2× bilinear difere até {r['sim']} (branco/preto/cinza/xadrez); px ≠ vigente fora da zona nova: {r['fora']}; "
              f"cores {r['cores']}; A3 P8 idêntico: {r['a3']}")
        for l in r["log"].strip().splitlines():
            if "cél.0" in l or "cél.2" in l: print("  ", l.strip())


if __name__ == "__main__":
    main()
