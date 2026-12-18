#!/usr/bin/env python3
"""Auditoria (01/12, pedido do Mike) — SÓ LEITURA: anel colorido ESCURECIDO (degradê) onde o texto PT sai do balão.
No JP o núcleo do anel é sempre opaco e na cor cheia da borda (D2 d79902/ff); só o antisserrilhado externo (semitransparente) se
mistura com a sombra. Defeito procurado: pixel do anel NOVO (≠ JP), fora do corpo do balão JP (JP transparente ou sombra), com matiz
da borda (±30°), α ≥ 240 (núcleo; 01/12: o canto antisserrilhado sobre a sombra tem α < 240, como no JP) e brilho (máx. RGB) < 85 % do tom mais escuro do núcleo opaco do anel do JP (percentil 5) do mesmo balão.
Universo: linhas image_tukkomi do manifesto vigente (D1 e D2, arquivo da coluna caminho_completo) + 9 reservados do D2 (versão com
contorno corrigido quando existe) + 119 candidatas de contorno do D1 (30/11, não autorizadas).
Saída: IF/auditoria_anel_escurecido_01dez/{auditoria.tsv,resumo.json} (recusa sobrescrever).
Uso: build/venv/bin/python auditar_anel_escurecido_01dez.py [MANIFESTO]"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
import auditar_contorno_baloes_30nov as A  # noqa: E402  (hue, classes, cor_borda, JP)

IF = A.IF; MAN = Path(sys.argv[1]) if len(sys.argv) > 1 else IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_ab.tsv"
OUT = IF / "auditoria_anel_escurecido_01dez"; CB = IF / "candidatas/contorno_baloes_30nov"


def jp_de(d, nome):
    for p in A.JP[d]:
        for f in (p / f"image_tukkomi__{nome}.gim.png", p / f"image_tukkomi__{nome}.png"):
            if f.exists():
                return f


def universo():
    u = []
    for l in MAN.read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")
        if len(c) > 5 and ("image_tukkomi/" in c[3] or c[1] == "KIFK_0028TD.gim"):
            u.append((c[0], c[1].replace(".gim", ""), Path(c[5]), "manifesto " + MAN.stem[-8:]))
    for p in sorted((IF / "candidatas/d2/baloes_reservados_29nov/final").glob("*_v1.png")):
        n = p.name.replace("_v1.png", ""); q = CB / "d2" / f"{n}.png"
        u.append(("2", n, q if q.exists() else p, "reservado (contorno 30/11)" if q.exists() else "reservado 29/11"))
    for p in sorted((CB / "d1").glob("*.png")):
        u.append(("1", p.stem, p, "candidata contorno D1 30/11"))
    return u


def auditar(d, nome, p):
    jf = jp_de(d, nome)
    if jf is None:
        return dict(erro="JP não encontrado")
    j = np.array(Image.open(jf).convert("RGBA")).astype(int); a = np.array(Image.open(p).convert("RGBA")).astype(int)
    if j.shape != a.shape:
        return dict(erro=f"dimensões {a.shape} ≠ JP {j.shape}")
    hb = A.cor_borda(j)
    if hb is None:
        return dict(erro="sem borda colorida no JP")
    _, _, col, croma = A.classes(j)
    nucleo = col & (j[..., 3] >= 250) & (croma >= 120) & (np.abs((A.hue(j) - hb + 180) % 360 - 180) <= 30)
    vref = float(np.percentile(j[nucleo][:, :3].max(-1), 5))                 # tom mais escuro do núcleo opaco (D2 d79902 → 215), não os amarelos internos
    jcroma = j[..., :3].max(-1) - j[..., :3].min(-1)
    fora = (j[..., 3] < 128) | ((jcroma < 24) & (j[..., 3] < 236))           # JP sem corpo de balão: transparente ou sombra
    ca = a[..., :3].max(-1) - a[..., :3].min(-1); dh = np.abs((A.hue(a) - hb + 180) % 360 - 180)
    anel = fora & (ca >= 40) & (dh <= 30) & (a[..., 3] >= 240) & (a != j).any(-1)    # núcleo opaco (o canto antisserrilhado sobre a sombra, α < 240, é como no JP)
    esc = anel & (a[..., :3].max(-1) < 0.85 * vref)
    ys, xs = np.where(esc)
    return dict(anel_px=int(anel.sum()), escurecidos_px=int(esc.sum()), ref_nucleo=round(vref),
                pior=int(a[esc][:, :3].max(-1).min()) if esc.any() else None,
                caixa=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if esc.any() else None)


def main():
    OUT.mkdir(exist_ok=True); t = OUT / "auditoria.tsv"; assert not t.exists(), t
    linhas = ["disco\tbalão\torigem\tarquivo\tanel_px\tescurecidos_px\tref_nucleo_V\tpior_V\tcaixa\terro"]; res = {}
    for d, nome, p, orig in universo():
        r = auditar(d, nome, p); res[f"{d}/{nome}/{orig}"] = r
        linhas.append("\t".join(map(str, [d, nome, orig, p, r.get("anel_px", ""), r.get("escurecidos_px", ""), r.get("ref_nucleo", ""),
                                            r.get("pior", ""), r.get("caixa", ""), r.get("erro", "")])))
    t.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    grp = {}
    for k, r in res.items():
        d, _, orig = k.split("/", 2); g = grp.setdefault(f"D{d} {orig}", [0, 0, 0, 0])
        g[0] += 1; g[1] += bool(r.get("escurecidos_px")); g[2] += r.get("escurecidos_px", 0); g[3] += bool(r.get("erro"))
    resumo = {g: dict(baloes=v[0], com_anel_escurecido=v[1], px=v[2], erros=v[3]) for g, v in grp.items()}
    (OUT / "resumo.json").write_text(json.dumps(resumo, ensure_ascii=False, indent=1), encoding="utf-8")
    for g, v in resumo.items():
        print(g, v)


if __name__ == "__main__":
    main()
