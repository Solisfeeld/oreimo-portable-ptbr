#!/usr/bin/env python3
"""Fase 14 (somente leitura): ISO candidata de recursos × ISO candidata editorial da Fase 13.

  * arquivos internos: só RES.DAT, first.dat e envpsp.dat podem mudar;
  * cenas: os 269 OBJ idênticos aos da F13 (esta fase não mexe em falas);
  * RES.DAT fora dos OBJ: lista exata das entradas que mudaram — têm de ser só as previstas (82 balões e cópias por cena,
    9 cartões CG30x e cópias por cena, CG201C e cópias, fl_info*.gim.gz, et_bg2, AlbumList.txt); para cada GIM trocado,
    a imagem decodificada × o PNG PT (erro de quantização para 256 cores) e o formato × o do JP;
  * entradas de imagem com texto que continuam iguais ao JP (lista para "permanece em japonês");
  * AlbumList.txt: cada título = album.tsv da candidata (PT) ou o JP (sem PT); resto do arquivo byte a byte;
  * envpsp.dat: tokens diferentes da F13 = exatamente os 231 sincronizados, texto = TSV.
Saída: evidencias/verificacao_iso_f14.txt e .json
"""
import csv
import gzip
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path("/home/mike/Documentos/Oreimo")
AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
F14 = Path(__file__).resolve().parents[1]
R14 = ROOT / "build/fase14/raiz"
sys.path.insert(0, str(ROOT / "ferramentas"))
import isofs  # noqa: E402
import envpsp  # noqa: E402
import eboot_pt  # noqa: E402
import oreimo_script as osc  # noqa: E402
from oreimo_core import gpda  # noqa: E402
from oreimo_core.scene_images import decode_to_rgba, peek_format  # noqa: E402

ISO13 = ROOT / "build/fase13/raiz/build/iso_teste/F13_candidata_editorial.iso"
ISO = R14 / "build/iso_teste/F14_candidata_recursos.iso"


def sha_arq(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def folhas(blob, c=""):
    for x in gpda.parse_gpda(blob):
        d = blob[x.data_offset:x.data_offset + x.data_size]
        n = f"{c}/{x.name.strip()}" if c else x.name.strip()
        if d[:4] == b"GPDA":
            yield from folhas(d, n)
        else:
            yield n, d


def un(d):
    return gzip.decompress(d) if d[:2] == b"\x1f\x8b" else d


def main():
    out, ok = [], True
    res_json = {}

    def log(*a):
        print(*a, flush=True)
        out.append(" ".join(str(x) for x in a))

    h = sha_arq(ISO)
    log(f"ISO candidata F14: {ISO} — {ISO.stat().st_size:,} bytes — SHA-256 {h}")
    res_json["iso"] = {"caminho": str(ISO), "bytes": ISO.stat().st_size, "sha256": h}
    e13, e14 = {e.path: e for e in isofs.entries(str(ISO13))}, {e.path: e for e in isofs.entries(str(ISO))}
    difs = [n for n in sorted(set(e13) & set(e14)) if not e13[n].is_dir and
            isofs.read_file(str(ISO13), n) != isofs.read_file(str(ISO), n)]
    log(f"arquivos internos diferentes da F13: {difs}; mesmos nomes: {set(e13) == set(e14)}")
    ok &= set(e13) == set(e14) and set(difs) <= {"/PSP_GAME/INSDIR/RES.DAT", "/PSP_GAME/USRDIR/first.dat", "/PSP_GAME/USRDIR/envpsp.dat"}
    r13 = isofs.read_file(str(ISO13), "/PSP_GAME/INSDIR/RES.DAT")
    r14 = isofs.read_file(str(ISO), "/PSP_GAME/INSDIR/RES.DAT")
    rd13, rd14 = osc.ResDat(r13), osc.ResDat(r14)
    obj_dif = [n for n in rd13.scene_names() if rd13.obj(n) != rd14.obj(n)]
    log(f"cenas com OBJ diferente da F13: {len(obj_dif)} {obj_dif[:5]}")
    ok &= not obj_dif and rd13.scene_names() == rd14.scene_names()
    f13 = dict(folhas(r13))
    f14 = dict(folhas(r14))
    fjp = dict(folhas((ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes()))
    ok &= set(f13) == set(f14)
    mud = sorted(n for n in f14 if un(f13[n]) != un(f14[n]) and not n.endswith(".obj.gz"))
    # previstas
    dec = json.loads((F14 / "_trabalho/baloes_decisoes.json").read_text(encoding="utf-8"))
    bal = {k for k, v in dec.items() if v["pt"]}
    imgs = {p.name[:-4] for p in (F14 / "CANDIDATA_RECURSOS/imagens").glob("*.png")}
    previstas_nomes = {f"{b}.gim" for b in bal} | imgs | {"AlbumList.txt"}
    nome_de = lambda n: n.split("/")[-1]
    inesperadas = [n for n in mud if nome_de(n) not in previstas_nomes]
    faltando = sorted(previstas_nomes - {nome_de(n) for n in mud})
    # prevista sem troca só é aceita se a entrada da F13 JÁ era a imagem pretendida (ex.: fl_info.gim.gz: PT do Disco 1,
    # conteúdo idêntico, aplicada desde a F11)
    ja_pt = []
    for k in list(faltando):
        if k == "AlbumList.txt":
            continue
        ns = [n for n in f14 if nome_de(n) == k]
        pk = F14 / f"CANDIDATA_RECURSOS/imagens/{k}.png"
        iguais = []
        for n in ns:
            w, hh, rgba = decode_to_rgba(un(f14[n]))
            a = np.frombuffer(rgba, np.uint8).reshape(hh, w, 4).astype(int)
            pp = np.array(Image.open(pk).convert("RGBA")).astype(int)
            vis = pp[..., 3] > 0
            iguais.append(a.shape == pp.shape and int(np.abs(a - pp)[vis].max()) <= 8 and un(f14[n]) != un(fjp[n]))
        if ns and all(iguais):
            ja_pt.append(k)
            faltando.remove(k)
    log(f"previstas que já eram PT na F13 (mesma imagem): {ja_pt}")
    log(f"entradas do RES.DAT (fora dos OBJ) diferentes da F13: {len(mud)}; inesperadas: {inesperadas}; previstas sem troca: {faltando}")
    ok &= not inesperadas and not faltando
    # cada GIM trocado × PNG PT e formato × JP
    pngs = {f"{b}.gim": F14 / f"CANDIDATA_RECURSOS/baloes/{b}.gim.png" for b in bal}
    pngs.update({p.name[:-4]: p for p in (F14 / "CANDIDATA_RECURSOS/imagens").glob("*.png")})
    gims = []
    for n in mud:
        k = nome_de(n)
        if k == "AlbumList.txt":
            continue
        g = un(f14[n])
        w, hh, rgba = decode_to_rgba(g)
        a = np.frombuffer(rgba, np.uint8).reshape(hh, w, 4).astype(int)
        p = np.array(Image.open(pngs[k]).convert("RGBA")).astype(int)
        vis = p[..., 3] > 0                              # RGB de pixel totalmente transparente não aparece
        d = np.abs(a[..., :3] - p[..., :3])[vis]
        da = np.abs(a[..., 3] - p[..., 3])
        fj, fn = peek_format(un(fjp[n])), peek_format(g)
        gims.append({"entrada": n, "formato_jp": fj, "formato_novo": fn, "dimensoes": [w, hh],
                     "erro_max": int(d.max()) if d.size else 0, "erro_medio": round(float(d.mean()), 3) if d.size else 0,
                     "erro_p99": int(np.percentile(d, 99)) if d.size else 0, "erro_alfa_max": int(da.max())})
        ok &= fj == fn and (w, hh) == (p.shape[1], p.shape[0])
    log(f"GIM trocados: {len(gims)}; formato igual ao JP em todos: {all(x['formato_jp'] == x['formato_novo'] for x in gims)}; "
        f"dimensões iguais ao PNG: sim; erro médio de quantização (pixels visíveis) máx.: {max(x['erro_medio'] for x in gims)}; "
        f"p99 máx.: {max(x['erro_p99'] for x in gims)}; erro máx. por canal: {max(x['erro_max'] for x in gims)}; "
        f"alfa máx.: {max(x['erro_alfa_max'] for x in gims)}")
    for x in sorted(gims, key=lambda x: -x["erro_medio"])[:6]:
        log("   maior erro:", x["entrada"], x["erro_medio"], "p99", x["erro_p99"], "máx", x["erro_max"], "alfa", x["erro_alfa_max"])
    res_json["gim_trocados"] = gims
    # imagens com texto (alteradas pelo patch EN) que continuam = JP na candidata
    inv = list(csv.DictReader(open(ROOT / "build/imagens/disco2/inventario.tsv", encoding="utf-8"), delimiter="\t"))
    com_texto = sorted({r["caminho"] for r in inv if r["estado"] == "diferente"})
    estado = {}
    for c in com_texto:
        cands = [n for n in f14 if n == c or n == c + ".gz" or n.replace(".gz", "") == c]
        if not cands:
            continue
        n = cands[0]
        estado[c] = "JP (igual ao original)" if un(f14[n]) == un(fjp[n]) else "PT (trocada)"
    res_json["imagens_com_texto_estado"] = estado
    log(f"imagens com texto no JP (alteradas pelo patch EN), na candidata: "
        f"{sum(v.startswith('PT') for v in estado.values())} PT, {sum(v.startswith('JP') for v in estado.values())} JP")
    # AlbumList
    alb = [r for r in csv.DictReader(open(R14 / "traducao/disco2/sistema/album.tsv", encoding="utf-8"), delimiter="\t")]
    novo = [l for l in un(f14["omake/omake_cg/data/AlbumList.txt"]).split(b"\n")]
    orig = [l for l in un(fjp["omake/omake_cg/data/AlbumList.txt"]).split(b"\n")]
    k, ruins, pt_n = 0, [], 0
    for ln, lo in zip(novo, orig):
        if not lo.startswith(b'"'):
            ok &= ln == lo
            continue
        fo, fn_ = lo.index(b'"', 1), ln.index(b'"', 1)
        ok &= ln[fn_:] == lo[fo:]
        esperado = eboot_pt.codificar(alb[k]["pt"]) if alb[k]["pt"] else lo[1:fo]
        if ln[1:fn_] != esperado:
            ruins.append(k)
        pt_n += bool(alb[k]["pt"])
        k += 1
    log(f"AlbumList.txt: {k} títulos; {pt_n} PT; divergentes do album.tsv: {ruins}; mesmo nº de linhas: {len(novo) == len(orig)}")
    ok &= not ruins and len(novo) == len(orig)
    # envpsp
    _h, t13 = envpsp.tokenize(isofs.read_file(str(ISO13), "/PSP_GAME/USRDIR/envpsp.dat"))
    _h, t14 = envpsp.tokenize(isofs.read_file(str(ISO), "/PSP_GAME/USRDIR/envpsp.dat"))
    tsv = {int(r["token"]): r for r in csv.DictReader(open(R14 / "traducao/disco2/sistema/envpsp.tsv", encoding="utf-8"),
                                                       delimiter="\t")}
    dif_tok = [i for i, (a_, b_) in enumerate(zip(t13, t14)) if a_ != b_]
    antes = {int(r["token"]): r for r in csv.DictReader(open(F14 / "_trabalho/envpsp_antes_sync.tsv", encoding="utf-8"),
                                                         delimiter="\t")}
    sinc = sorted(i for i in tsv if tsv[i]["pt"] and not antes[i]["pt"])
    texto_ok = all(t14[i][1] == tsv[i]["pt"].replace("\\n", "\n") for i in sinc)
    log(f"envpsp.dat: tokens diferentes da F13: {len(dif_tok)}; = os {len(sinc)} sincronizados: {dif_tok == sinc}; texto = TSV: {texto_ok}; "
        f"mesmo nº de tokens: {len(t13) == len(t14)}")
    ok &= dif_tok == sinc and texto_ok and len(t13) == len(t14)
    log("RESULTADO:", "OK" if ok else "FALHA")
    res_json["ok"] = bool(ok)
    (F14 / "evidencias").mkdir(exist_ok=True)
    (F14 / "evidencias/verificacao_iso_f14.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    (F14 / "evidencias/verificacao_iso_f14.json").write_text(json.dumps(res_json, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
