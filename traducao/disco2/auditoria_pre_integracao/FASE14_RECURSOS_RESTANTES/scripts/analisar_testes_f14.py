#!/usr/bin/env python3
"""Fase 14 (somente leitura): resultados das execuções do PPSSPP (testes/inspecao_f14/execucoes/*).

  * réplicas: o balão é o CONVITE à réplica (aparece ~1,2 s depois de a fala começar, com o ícone □; FORMATOS §10) — para
    cada □ feito (relatorio.json → replicas_feitas), o quadro ANTES do □ (q/*_replica_antes.png) é comparado por correlação (OpenCV matchTemplate, escalas 0,5–1,0) com o balão PT da candidata e com o balão JP: o PT
    tem de casar melhor que o JP (balão PT na tela); copia o quadro para capturas/testes/;
  * cartões CG30x / CG201C: procura nos quadros da execução (q/, c/, u/, p/, m/) o que mais casa com a faixa/onomatopeia PT
    × a do JP;
  * Extras/Álbum: copia as capturas (sel_*, album_*) para capturas/testes/.
Saída: evidencias/resultados_testes_f14.json e capturas/testes/
"""
import json
import shutil
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo")
F14 = Path(__file__).resolve().parents[1]
EXE = ROOT / "testes/inspecao_f14/execucoes"
JP2 = ROOT / "build/imagens/disco2/jp"
CAP = F14 / "capturas/testes"


def cinza(p, crop=None):
    im = Image.open(p).convert("RGBA")
    if crop:
        im = im.crop(crop)
    a = np.array(im).astype(np.float32)
    al = a[..., 3:4] / 255
    return (a[..., :3] * al + 60 * (1 - al)).mean(2).astype(np.float32)   # sobre cinza, como a tela


def melhor(quadro, modelo, escalas=np.arange(0.2, 0.8, 0.02)):
    q = cinza(quadro, (0, 0, 480, 272))
    best = -1
    for s in escalas:
        m = cv2.resize(modelo, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
        if m.shape[0] > q.shape[0] or m.shape[1] > q.shape[1]:
            continue
        r = cv2.matchTemplate(q, m, cv2.TM_CCOEFF_NORMED)
        best = max(best, float(r.max()))
    return best


def main():
    CAP.mkdir(parents=True, exist_ok=True)
    out = {"replicas": [], "cartoes": [], "extras": []}
    for d in sorted(EXE.glob("*")):
        rp = d / "relatorio.json"
        if d.name in ("f14_extras_album", "f14_album"):
            for p in sorted(d.glob("*.png")):
                shutil.copy2(p, CAP / f"{d.name}_{p.name}")
                out["extras"].append(f"{d.name}/{p.name}")
            continue
        if not rp.exists() or d.name in ("f14__BKIR_0017A_CG303", "f14__DSAO_0020A_CG307"):
            continue
        rel = json.loads(rp.read_text(encoding="utf-8"))
        rel.setdefault("replicas_feitas", [])
        mapa = json.loads((F14 / "_trabalho/mapa_baloes.json").read_text(encoding="utf-8"))
        jan = {(j["cena"], j["bloco"]): j["imagem"] for j in mapa["janelas"]}
        com = {(j["cena"], j["bloco"]): [f["idx"] for f in j["falas_com"]] for j in mapa["janelas"]}
        trilha = [(t["cena"], t["bloco"]) for t in rel.get("trilha", [])]
        for r in rel.get("replicas_feitas", []):
            img = jan.get((r["cena"], r["bloco_1400"]))
            qs = sorted((d / "q").glob(f"*_{r['cena']}_b{r['antes']:04d}_replica_antes.png"))
            r = {**r, "ramo_com_replica": any((r["cena"], i) in trilha for i in com.get((r["cena"], r["bloco_1400"]), []))}
            if not img or not qs:
                out["replicas"].append({"execucao": d.name, **r, "imagem": img, "resultado": "sem quadro"})
                continue
            q = qs[-1]
            ppt = F14 / f"CANDIDATA_RECURSOS/baloes/{img}.gim.png"
            mjp = cinza(JP2 / f"image_tukkomi__{img}.gim.png", (100, 20, 412, 95))
            res = {"execucao": d.name, **r, "imagem": img, "quadro": q.name, "corr_jp": round(melhor(q, mjp), 3)}
            if ppt.exists():
                res["corr_pt"] = round(melhor(q, cinza(ppt, (100, 20, 412, 95))), 3)
                res["resultado"] = ("BALÃO PT NA TELA" if res["corr_pt"] > res["corr_jp"] + 0.05 and res["corr_pt"] > 0.6
                                    else "INCONCLUSIVO (ver quadro)")
            else:
                res["resultado"] = "balão JP (pendente, esperado)" if res["corr_jp"] > 0.6 else "INCONCLUSIVO"
            shutil.copy2(q, CAP / f"replica_{img}_{q.name}")
            out["replicas"].append(res)
        # cartões / onomatopeia
        # CG303/CG307 do 1º plano: o percorrer não captura o cartão (o oráculo salta do bloco inicial para a 1ª fala) —
        # substituídos pelas rajadas (roteiros/rajada_f14.py, 2º plano)
        alvos = {"RAJ303": ["CG303A"], "RAJ307": ["CG307A"], "RAJ310": ["CG310A"], "CG201C": ["CG201C"]}
        for chave, cgs in alvos.items():
            if chave not in d.name:
                continue
            for cg in cgs:
                ppt = F14 / f"CANDIDATA_RECURSOS/imagens/{cg}.gim.png"
                crop = (0, 205, 480, 252) if cg != "CG201C" else (40, 50, 150, 112)
                mpt, mjp = cinza(ppt, crop), cinza(JP2 / f"image_event__{cg}.gim.png", crop)
                cands = []
                for sub in ("q", "c", "u", "p", "m", "r"):
                    cands += sorted((d / sub).glob("*.png"))
                melhores = sorted(((melhor(q, mpt, [1.0]), melhor(q, mjp, [1.0]), q) for q in cands), key=lambda x: -x[0])[:1]
                if melhores:
                    cp, cj, q = melhores[0]
                    shutil.copy2(q, CAP / f"{cg}_{q.parent.name}_{q.name}")
                    out["cartoes"].append({"execucao": d.name, "cg": cg, "quadro": f"{q.parent.name}/{q.name}",
                                           "corr_pt": round(cp, 3), "corr_jp": round(cj, 3),
                                           "resultado": "PT NA TELA" if cp > 0.9 and cp > cj + 0.02 else "INCONCLUSIVO (ver quadro)"})
                else:
                    out["cartoes"].append({"execucao": d.name, "cg": cg, "resultado": "sem quadros"})
    (F14 / "evidencias/resultados_testes_f14.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for k in ("replicas", "cartoes"):
        for r in out[k]:
            print(k, {x: r.get(x) for x in ("execucao", "imagem", "cg", "corr_pt", "corr_jp", "resultado")})
    print("extras:", out["extras"])


if __name__ == "__main__":
    main()
