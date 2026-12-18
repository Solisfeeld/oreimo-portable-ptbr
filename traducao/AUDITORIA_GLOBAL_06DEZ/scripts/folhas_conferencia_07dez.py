#!/usr/bin/env python3
"""Folhas padronizadas para a conferência do Mike (07/12/2026): para cada recurso, JP original, EN, PT vigente e candidatas existentes
(nenhuma variante nova), lado a lado em TAMANHO REAL (1:1) e AMPLIADAS sem interpolação (vizinho mais próximo), sobre fundo cinza-médio
e xadrez (para ver a transparência). PT vigente do D2 = ISO 22NOV_ap; do D1 = ISO de entrega. Só leitura.
Uso: folhas_conferencia_07dez.py SAIDA_DIR"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(Path(__file__).resolve().parent))
from imagens import percorrer  # noqa
from e5_transparencias_07dez import rgba  # noqa
from rotulos import fonte  # noqa
AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"; IF = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
E5 = AG / "E5_TRANSPARENCIAS_07DEZ/candidatas"; PEG = ROOT / "traducao/PROPAGACAO_PEGOU_V12_17NOV/correcao_cor_29nov/lote_final_c_30nov"
FONTES = {("2", "JP"): ROOT / "build/extraido/disco2_jp/RES.DAT", ("2", "EN"): ROOT / "build/extraido/disco2_en/RES.DAT",
          ("2", "PT vigente (ISO 22NOV_ap)"): ROOT / "build/trabalho_07dez/RES_d2_isoap.DAT",
          ("1", "JP"): ROOT / "build/extraido/disco1_jp/RES.DAT", ("1", "EN"): ROOT / "build/extraido/disco1_en/RES.DAT",
          ("1", "PT vigente (entrega D1)"): ROOT / "build/trabalho_07dez/RES_d1_ent.DAT"}
_cache = {}


def textura(disco, rot, chave):
    f = FONTES[(disco, rot)]
    if f not in _cache:
        _cache[f] = {}
        for k, g in percorrer(f.read_bytes()):
            _cache[f].setdefault(k, g)
    g = _cache[f].get(chave)
    return rgba(g) if g is not None else None


def xadrez(h, w, s=4):
    y, x = np.mgrid[0:h, 0:w]
    v = np.where(((y // s) + (x // s)) % 2 == 0, 200, 150)
    return np.stack([v, v, v], -1)


def compor(A, fundo):
    a = A[..., 3:4] / 255.0
    return (A[..., :3] * a + fundo * (1 - a)).astype(np.uint8)


def folha(nome, disco, chave, extras=(), crop=None, zoom=None, saida=None):
    itens = []
    for rot in [r for (d, r) in FONTES if d == disco]:
        A = textura(disco, rot, chave)
        if A is not None:
            itens.append((rot, A))
    for rot, p in extras:
        p = Path(p)
        if p.exists():
            itens.append((rot, np.array(Image.open(p).convert("RGBA"))))
    if crop:
        x0, y0, x1, y1 = crop
        itens = [(r, A[y0:y1, x0:x1]) for r, A in itens]
    h, w = itens[0][1].shape[:2]
    z = zoom or max(1, min(6, 360 // max(w, 1)))
    colw = max(w * z, w * 2 + 8, 150) + 12
    H = 40 + 2 * (h + 16) + 2 * (h * z + 16)
    F = Image.new("RGB", (10 + colw * len(itens), H), (40, 40, 40)); d = ImageDraw.Draw(F)
    d.text((8, 2), f"{nome} · D{disco} · {chave} · {w}×{h} · linhas: 1:1 cinza, 1:1 xadrez, ×{z} cinza, ×{z} xadrez (sem interpolação)",
           fill=(255, 220, 120), font=fonte(11))
    for i, (rot, A) in enumerate(itens):
        x = 8 + i * colw; y = 20
        d.text((x, y), rot[:46], fill=(255, 255, 255), font=fonte(10)); y += 16
        if A.shape[:2] != (h, w):
            d.text((x, y), f"dimensão diferente {A.shape[1]}×{A.shape[0]}", fill=(255, 80, 80), font=fonte(10)); continue
        for fz in (1, z):
            for bg in (np.full((h, w, 3), 128.0), xadrez(h, w).astype(float)):
                im = Image.fromarray(compor(A.astype(float), bg))
                if fz != 1:
                    im = im.resize((w * fz, h * fz), Image.NEAREST)
                F.paste(im, (x, y)); y += im.height + 8
    out = Path(saida) / f"{nome}.png"; out.parent.mkdir(parents=True, exist_ok=True); F.save(out)
    return out


def main():
    S = Path(sys.argv[1])
    L = AG / "P03_P02_lettering_os_icon/candidatas_v21_06dez"; LC = AG / "E5_TRANSPARENCIAS_07DEZ/lettering_CAND3_com_correcao"
    P11 = AG / "P11_modo_pular"; REC = IF / "candidatas/d2/records"; R = ROOT / "traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/recursos"
    jobs = [
        ("02_NOVO_sg_new_D2", "2", "image_main/sg_new.gim", [("PT experimental E5 (A)", E5 / "D2__image_main__sg_new.gim__CANDIDATA_A.png")]),
        ("02_NOVO_sg_new_D1", "1", "image_main/sg_new.gim", [("D1 candidata E5 (A)", E5 / "D1__image_main__sg_new.gim__CANDIDATA_A.png")]),
        ("03_ESCOLHER_USAR_D2_cel0-3", "2", "image_main/os_icon.gim",
         [("CAND3 N1 + B", LC / "d2_os_icon_CAND3_N1_g21_t1.00_ESCOLHER_USAR_circuloJP__B_sangramento.png"),
          ("CAND3 N2 + B", LC / "d2_os_icon_CAND3_N2_g21_leve_t0.85_ESCOLHER_USAR_circuloJP__B_sangramento.png"),
          ("CAND3 N4 + B", LC / "d2_os_icon_CAND3_N4_g21_aberta_t1.00_ESCOLHER_USAR_circuloJP__B_sangramento.png")], (0, 0, 64, 160), 4),
        ("03_ESCOLHER_USAR_D1_cel0-3", "1", "image_main/os_icon.gim",
         [("D1 v6 (manifesto l.347)", R / "d1_os_icon_v6.png"),
          ("CAND3 N1", L / "d1_os_icon_CAND3_N1_g21_t1.00_ESCOLHER_USAR.png"),
          ("CAND3 N2", L / "d1_os_icon_CAND3_N2_g21_leve_t0.85_ESCOLHER_USAR.png"),
          ("CAND3 N4", L / "d1_os_icon_CAND3_N4_g21_aberta_t1.00_ESCOLHER_USAR.png")], (0, 0, 64, 160), 4),
        ("04_USOU_D2_cel4-5", "2", "image_main/os_icon.gim", [("PT experimental E5 (B)", E5 / "D2__image_main__os_icon.gim__CANDIDATA_B.png")],
         (0, 160, 64, 240), 6),
        ("04_USOU_D1_cel4-5", "1", "image_main/os_icon.gim", [("D1 v6 (manifesto l.347)", R / "d1_os_icon_v6.png")], (0, 160, 64, 240), 6),
        ("05_indicadores_modo_D2", "2", "image_main/sg_auto_skip.gim", [("CANDIDATA P11 v2", P11 / "sg_auto_skip_CANDIDATA_P11_v2_texto_dy+1-1+1.png")]),
        ("05_indicadores_modo_D1", "1", "image_main/sg_auto_skip.gim",
         [("CANDIDATA P11 D1 (recomendada)", P11 / "d1_sg_auto_skip_CANDIDATA_P11_recomposta_JP_texto_dy+1-1+1.png"),
          ("CANDIDATA P11 D1 (texto)", P11 / "d1_sg_auto_skip_CANDIDATA_P11_texto_dy+1-1+1.png")]),
        ("06_ORN120_icone", "2", "image_ornament/ORN120.gim", [("manifesto (aprovado 18/11 + raio)", REC / "ORN120_ornament.png")]),
        ("06_ORN120_pequeno", "2", "image_main/ORN120.gim", [("derivado (aguarda confirmação)", REC / "ORN120_main.png")]),
        ("06_ORN120_cutin", "2", "image_cutin/CUT_ORN120.gim", [("Pegou! lote 30/11 (pendente)", PEG / "D2/CUT_ORN120.png"),
                                                               ("vigente + correção E5 (A)", E5 / "D2__image_cutin__CUT_ORN120.gim__CANDIDATA_A.png")]),
        ("07_ORN126_icone", "2", "image_ornament/ORN126.gim", [("candidata (posição atual)", REC / "ORN126_ornament.png"),
                                                              ("recuo EN x23.8", REC / "ORN126_ornament_recuo_EN_x23.8.png"),
                                                              ("recuo EN x24.3", REC / "ORN126_ornament_recuo_EN_x24.3.png")]),
        ("07_ORN126_pequeno", "2", "image_main/ORN126.gim", [("derivado", REC / "ORN126_main.png")]),
        ("07_ORN126_cutin", "2", "image_cutin/CUT_ORN126.gim", [("Pegou! lote 30/11 (pendente)", PEG / "D2/CUT_ORN126.png"),
                                                               ("vigente + correção E5 (B)", E5 / "D2__image_cutin__CUT_ORN126.gim__CANDIDATA_B.png")]),
        ("08_ORN149_cutin", "2", "image_cutin/CUT_ORN149.gim", []),
        ("08_ORN149_icone", "2", "image_ornament/ORN149.gim", []),
        ("08_ORN149_pequeno", "2", "image_main/ORN149.gim", []),
        ("09_bd_thelp01_D2", "2", "image_block/title/bd_thelp01.gim", [("PT corrigida 20/11 (md5 2349a899)", IF / "candidatas/d2/bd_thelp01.gim.png")]),
        ("09_bd_thelp01_D1", "1", "image_block/title/bd_thelp01.gim", [("PT corrigida 20/11 (md5 2349a899)", IF / "candidatas/d1/bd_thelp01.gim.png")]),
        ("11_Extras_et_icon_D2", "2", "image_title/image_title/et_icon.gim.gz", [("PT experimental E5 (A)", E5 / "D2__image_title__image_title__et_icon.gim.gz__CANDIDATA_A.png")], None, 2),
        ("11_Extras_et_icon2_D2", "2", "image_title/image_title/et_icon2.gim.gz", [("PT experimental E5 (A)", E5 / "D2__image_title__image_title__et_icon2.gim.gz__CANDIDATA_A.png")], None, 2),
    ]
    for j in jobs:
        nome, disco, chave, extras = j[:4]
        crop = j[4] if len(j) > 4 else None; zoom = j[5] if len(j) > 5 else None
        try:
            print(folha(nome, disco, chave, extras, crop, zoom, S))
        except Exception as e:  # noqa
            print("FALHOU", nome, repr(e)[:120])


if __name__ == "__main__":
    main()
