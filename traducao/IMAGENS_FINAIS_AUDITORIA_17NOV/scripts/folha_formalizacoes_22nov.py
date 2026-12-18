#!/usr/bin/env python3
"""FOLHA COMPACTA (22/11) — formalizações pendentes: D1 et_bg, D2 et_bg2, D2 ORN102/103/120/149 (128 + pequeno 64×48 + cut-in).
Para cada recurso: original JP (e EN), candidato, destino no jogo, evidência registrada, md5/sha256. Só leitura (nada é refeito)."""
import csv, hashlib, io, sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent))
import folhas_bloco_pt_fonte_en as FL  # noqa: E402
from folha_v_corrigido import z  # noqa: E402

ROOT = Path("/home/mike/Documentos/Oreimo"); A = ROOT / "traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados"; OUT = ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV"
rot, pilha, lado = FL.rot, FL.pilha, FL.lado
MAN = list(csv.DictReader(io.StringIO((OUT / "MANIFESTO_IMAGENS_FINAIS_22NOV_e.tsv").read_text(encoding="utf-8")), delimiter="\t"))
REC = {d: list(csv.DictReader(open(A / f"recursos_d{d}.tsv", encoding="utf-8"), delimiter="\t")) for d in "12"}
EVID = {"et_bg.gim.gz": "aprovada VISUALMENTE pelo Mike em 20/11 (como referência do padrão dos Extras); falta só a aprovação final",
        "et_bg2.gim.gz": "TIPOGRAFIA aprovada pelo Mike em 20/11 (mesma fonte de pixel e acabamento do D1, '_' como no JP); falta a aprovação final",
        "ornament": "128 = APROVADO DEFINITIVO (Mike, 18/11) — não está em formalização; mostrado como base das derivações",
        "main": "pequeno 64×48 DERIVADO do 128 aprovado: 102/103/120 = 0 px de diferença na rederivação; 149 = script sobre a arte aprovada do Mike",
        "CUT": "cut-in DERIVADO: arte = 128 aprovado (Δ médio 2,0–2,6 = só paleta P8) + 'Pegou!' final aprovado"}


def linha(d, rec):
    return next(r for r in MAN if r["disco"] == d and r["recurso"] == rec)


def orig(d, chave_fim, lado_="px_jp"):
    r = [x for x in REC[d] if x["chave"].endswith(chave_fim)]
    return Image.open(A / "png" / f"{r[0][lado_]}.png").convert("RGBA") if r and r[0][lado_] else None


def sobre(im):
    if im is None:
        return Image.new("RGB", (64, 48), (200, 200, 200))
    bg = Image.new("RGBA", im.size, (90, 90, 90, 255)); bg.alpha_composite(im); return bg.convert("RGB")


def info(r):
    b = Path(r["caminho_completo"]).read_bytes(); assert hashlib.md5(b).hexdigest() == r["md5"] and hashlib.sha256(b).hexdigest() == r["sha256"]
    return f"candidato {r['candidata_escolhida'].split('/')[-1]} · md5 {r['md5']} · sha256 {r['sha256']} · destino: {r['destino_integracao'][:90]}"


def main():
    P = [rot("FORMALIZAÇÕES PENDENTES (22/11) — nada refeito; para a sua confirmação conjunta · original JP (e EN) × candidato · evidência registrada · hashes conferidos com o manifesto 22NOV_e", 3600, FL.FB, 24)]
    for d, rec, chave in (("1", "et_bg.gim.gz", "image_title/et_bg.gim.gz"), ("2", "et_bg2.gim.gz", "image_title/et_bg2.gim.gz")):
        r = linha(d, rec); jp, en = sobre(orig(d, chave)), sobre(orig(d, chave, "px_en")); pt = sobre(Image.open(r["caminho_completo"]).convert("RGBA"))
        P.append(rot(f"D{d} {rec} — {EVID[rec]}", 3600, FL.FB, 20)); P.append(rot(info(r), 3600, FL.FT, 16))
        P.append(lado([pilha([rot(n, 512), im], 2) for n, im in (("JP", jp), ("EN", en), ("PT candidato", pt))], 20))
        bx = (0, 150, 512, 190)
        P.append(lado([pilha([rot(f"{n} — faixa do título (y 150–190) 2×", 1024), z(im, bx, 2)], 2) for n, im in (("JP", jp), ("PT candidato", pt))], 20))
    for n in ("102", "103", "120", "149"):
        P.append(rot(f"D2 ORN{n} — família (128 aprovado · pequeno 64×48 · cut-in)", 3600, FL.FB, 20))
        q = []
        for tipo, rec, chave in (("ornament", f"image_ornament/ORN{n}.gim", f"image_ornament/ORN{n}.gim"), ("main", f"image_main/ORN{n}.gim", f"image_main/ORN{n}.gim"),
                                 ("CUT", f"CUT_ORN{n}.gim", f"CUT_ORN{n}.gim")):
            r = linha("2", rec); jp, en = orig("2", chave), orig("2", chave, "px_en"); pt = Image.open(r["caminho_completo"]).convert("RGBA")
            e = 2 if pt.size[0] <= 128 else 1
            q.append(pilha([rot(f"{tipo}: JP · EN · PT ({e}×)", 3 * pt.size[0] * e + 40, FL.FB, 15),
                            lado([z(sobre(x), (0, 0) + sobre(x).size, e) for x in (jp, en, pt)], 10),
                            rot(EVID[tipo], 3 * pt.size[0] * e + 40, FL.FT, 13), rot(f"md5 {r['md5']}", 3 * pt.size[0] * e + 40, FL.FT, 13),
                            rot(f"sha256 {r['sha256'][:32]}…", 3 * pt.size[0] * e + 40, FL.FT, 13)], 3))
            info(r)
        P.append(lado(q, 30))
    o = OUT / "folhas/FORMALIZACOES_22nov.png"; pilha(P, 10).save(o); print(o, Image.open(o).size)


if __name__ == "__main__":
    main()
