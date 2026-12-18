#!/usr/bin/env python3
"""Validação técnica (SÓ LEITURA) da ISO de teste do D2 gerada pela A3 com o manifesto 22NOV_ap (04/12):
  build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso  ×  ISO-base F14 (build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso)
Confere:
  E1 identidade: tamanho do arquivo = setores do volume × 2048; serial/volume iguais aos da F14; md5/sha256 da ISO e da F14
     (a F14 tem de continuar md5 363bddc7…, sha256 d731d2eb…).
  E2 árvore ISO9660: mesmos caminhos; arquivos com conteúdo diferente da F14 = exatamente `arquivos_iso_alterados` do relatório da A3
     (RES.DAT, first.dat, envpsp.dat/HUD, FONTE.PGF/glifo Á, ICON0 e PIC1 nos 2 lugares — linhas aprovadas de manifestos anteriores).
  E3 RES.DAT e first.dat descidos em GPDA (folhas): mesmo conjunto de folhas da F14; folhas diferentes = exatamente as entradas do relatório
     da A3 (entradas_resdat_first.tsv) e sha256 de cada uma = sha256_depois; contagens 371 RES.DAT + 4 first.dat; relatório = simulação
     do 22NOV_ap (mesmas entradas, mesmos sha256_depois).
  E4 ORN149: as 4 entradas (ícone, pequeno, cut-in global e cópia de _GSEN_0011A) decodificadas (gzip → GIM → PNG) = PNG aprovado da A27m4
     (0 px visíveis diferentes, alfa 0 mascarado); formato GIM 5 e dimensões = JP D2; as duas cópias do cut-in idênticas.
  E5 todos os GIM da ISO decodificam; dimensões/formato = JP D2 (exceções já existentes na F14 são listadas e têm de ser as mesmas).
  E6 envpsp.dat: diferença em relação à F14 = patch do HUD (registrada; tamanho igual).
Grava (não sobrescreve) PF/ferramenta_a3/execucoes/04dez_validacao_ISO_D2_22NOV_ap.json e .md.
  build/venv/bin/python validar_iso_D2_ORN149_22nov_ap.py"""
import csv, gzip, hashlib, json, sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from PIL import Image

R = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(R / "ferramentas")); sys.path.insert(0, str(R / "testes"))
import isofs  # noqa: E402
from oreimo_core import seekmap  # noqa: E402
from oreimo_core.vendor_gim.gim import gim2png  # noqa: E402
import verificar_recursos_finais as VRF  # noqa: E402  (só as funções folhas/gims/info_gim)

ISO = R / "build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso"
F14 = R / "build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso"
JP2 = R / "Ore no Imouto (Japan) Disc 2/Ore no Imouto (Japan) Disc 2.iso"
EX = R / "traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/execucoes"
REL = EX / "04dez_D2_ISO_teste_ORN149_22NOV_ap"; SIM = EX / "04dez_D2_completo_hud_22NOV_ap_simulacao"
OUT = EX / "04dez_validacao_ISO_D2_22NOV_ap_v2"   # v1 (mesmo nome sem _v2) ficou preservada: acusou as 2 exceções abaixo como divergência
CONS = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/records/ORN149_definitivos_A27m4_04dez"
F14_MD5, F14_SHA = "363bddc769817c5024432f439ce62971", "d731d2ebc596a42094e9e91ebbb49bb0c12e918332fc5a54ccd25378d8c11f26"
RES, FIRST, ENV = "/PSP_GAME/INSDIR/RES.DAT", "/PSP_GAME/USRDIR/first.dat", "/PSP_GAME/USRDIR/envpsp.dat"
ORN = {"image_ornament/ORN149.gim": "ORN149_ornament.png", "image_main/ORN149.gim": "ORN149_main.png",
       "image_cutin/CUT_ORN149.gim": "CUT_ORN149.png", "script/_GSEN_0011A/000/002image_cutin/CUT_ORN149.gim": "CUT_ORN149.png"}
assert not OUT.with_suffix(".json").exists() and not OUT.with_suffix(".md").exists()
res, ok = {}, {}


def hashes(p):
    m, s = hashlib.md5(), hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            m.update(b); s.update(b)
    return m.hexdigest(), s.hexdigest()


def le_tsv(p):
    return list(csv.DictReader(p.open(encoding="utf-8"), delimiter="\t"))


# E1
vi, vf = isofs.volume_info(str(ISO)), isofs.volume_info(str(F14))
md5_i, sha_i = hashes(ISO); md5_f, sha_f = hashes(F14)
res["E1"] = dict(iso=str(ISO.relative_to(R)), tamanho=ISO.stat().st_size, md5=md5_i, sha256=sha_i, volume=vi, f14_volume=vf,
                 f14_md5=md5_f, f14_sha256=sha_f)
ok["E1"] = (vi["file_size"] == vi["volume_sectors"] * 2048 and vi["serial"] == vf["serial"] and vi["volume_id"] == vf["volume_id"]
            and md5_f == F14_MD5 and sha_f == F14_SHA)
# E2
ei = {e.path: e for e in isofs.entries(str(ISO))}; ef = {e.path: e for e in isofs.entries(str(F14))}
dif_arq = []
for p in sorted(set(ei) | set(ef)):
    if p not in ei or p not in ef:
        dif_arq.append(f"{p}: só num lado"); continue
    if getattr(ei[p], "is_dir", False):
        continue
    try:
        a, b = isofs.read_file(str(ISO), p), isofs.read_file(str(F14), p)
    except (IsADirectoryError, OSError):
        continue
    if a != b:
        dif_arq.append(p)
res["E2"] = dict(entradas_iso9660=len(ei), arquivos_diferentes_da_F14=dif_arq)
ALTERADOS_A3 = set(json.loads((REL / "resumo.json").read_text())["arquivos_iso_alterados"])
res["E2"]["arquivos_alterados_segundo_a_A3"] = sorted(ALTERADOS_A3)
ok["E2"] = set(ei) == set(ef) and set(dif_arq) == ALTERADOS_A3
# E3
fi = {**{"RES" + k: v for k, v in VRF.folhas(isofs.read_file(str(ISO), RES)).items()},
      **{"FIRST" + k: v for k, v in VRF.folhas(isofs.read_file(str(ISO), FIRST)).items()}}
ff = {**{"RES" + k: v for k, v in VRF.folhas(isofs.read_file(str(F14), RES)).items()},
      **{"FIRST" + k: v for k, v in VRF.folhas(isofs.read_file(str(F14), FIRST)).items()}}
mud = sorted(k for k in fi if fi[k] != ff.get(k))
rel = le_tsv(REL / "entradas_resdat_first.tsv"); sim = le_tsv(SIM / "entradas_resdat_first.tsv")
resumo_rel = json.loads((REL / "resumo.json").read_text())
esperado = {r["entrada"]: r["sha256_depois"] for r in rel}
achado = {}
for k in mud:
    nome = k.split("/", 1)[1] if "/" in k else k
    achado[nome] = hashlib.sha256(fi[k]).hexdigest()
falta = sorted(set(esperado) - set(achado)); sobra = sorted(set(achado) - set(esperado))
sha_dif = sorted(n for n in set(esperado) & set(achado) if esperado[n] != achado[n])
res["E3"] = dict(folhas_iso=len(fi), folhas_f14=len(ff), mesmo_conjunto=set(fi) == set(ff), folhas_diferentes=len(mud),
                 entradas_relatorio=len(rel), entradas_nao_aplicadas=falta[:10], diferencas_fora_do_relatorio=sobra[:10],
                 sha256_divergente=sha_dif[:10], relatorio_igual_simulacao=sorted((r["entrada"], r["sha256_depois"]) for r in rel) == sorted((r["entrada"], r["sha256_depois"]) for r in sim),
                 resumo_aplicacao={k: resumo_rel.get(k) for k in ("modo", "manifesto", "linhas_do_disco", "entram", "fora_por_estado",
                                                                   "entradas_resdat", "entradas_first", "divergencias", "resultado")})
# exceção 1 (v2): a A3 regenera o seekmap do first.dat (seekmap.update_for) porque o RES.DAT muda; conferido aqui de forma independente
first_i, first_f = isofs.read_file(str(ISO), FIRST), isofs.read_file(str(F14), FIRST)
seek_ok = seekmap.extract_text(first_i) == seekmap.regenerate(isofs.read_file(str(ISO), RES), seekmap.extract_text(first_f))
res["E3"]["seekmap_regenerado_coerente_com_RES_novo"] = seek_ok
sobra = [x for x in sobra if not (x == "seekmap/res.map.gz" and seek_ok)]
res["E3"]["diferencas_fora_do_relatorio_nao_explicadas"] = sobra
ok["E3"] = (res["E3"]["mesmo_conjunto"] and not falta and not sobra and not sha_dif and res["E3"]["relatorio_igual_simulacao"]
            and resumo_rel.get("entram") == 232 and resumo_rel.get("fora_por_estado") == 5 and resumo_rel.get("entradas_resdat") == 371
            and resumo_rel.get("entradas_first") == 4 and not resumo_rel.get("divergencias"))
# E4
fj = VRF.folhas(isofs.read_file(str(JP2), RES))
orn, cut_bytes = {}, []
vis = lambda x: np.where(x[..., 3:] == 0, 0, x)
for ent, png in ORN.items():
    b = fi["RES/" + ent]; g = VRF.desembrulhar(b)
    if "CUT" in ent: cut_bytes.append(b)
    with gim2png(g, SimpleNamespace(verbose=False)) as im:
        dec = np.array(im.convert("RGBA")).astype(int)
    ap = np.array(Image.open(CONS / png).convert("RGBA")).astype(int)
    info, info_jp = VRF.info_gim(g), VRF.info_gim(VRF.desembrulhar(fj["/" + ent]))
    dpx = int((vis(dec) != vis(ap)).any(-1).sum()) if dec.shape == ap.shape else -1
    orn[ent] = dict(png=png, sha256_entrada=hashlib.sha256(b).hexdigest(), gim=info, gim_jp=info_jp, px_visiveis_diferentes_do_aprovado=dpx,
                    diferente_da_F14=fi["RES/" + ent] != ff["RES/" + ent])
res["E4"] = dict(orn149=orn, copias_cutin_identicas=len(set(cut_bytes)) == 1)
ok["E4"] = all(v["px_visiveis_diferentes_do_aprovado"] == 0 and v["gim"] == v["gim_jp"] and v["gim"][2] == 5 and v["diferente_da_F14"]
               for v in orn.values()) and res["E4"]["copias_cutin_identicas"]
# E5
def auditoria_gim(folhas_):
    n, ruins, dif = 0, [], []
    for c, b in folhas_.items():
        if not c.startswith("RES"): continue
        cj = c[3:]
        ref = dict(VRF.gims(cj, fj[cj])) if cj in fj else {}
        for nome, g in VRF.gims(cj, b):
            n += 1; info = VRF.info_gim(g)
            try:
                with gim2png(g, SimpleNamespace(verbose=False)) as im: tam = im.size
            except Exception as e:  # noqa: BLE001
                ruins.append(f"{nome}: {e}"); continue
            if info is None or tam != info[:2]:
                ruins.append(f"{nome}: cabeçalho {info} × {tam}"); continue
            if nome in ref and VRF.info_gim(ref[nome]) != info:
                dif.append(f"{nome}: JP {VRF.info_gim(ref[nome])} × {info}")
    return n, sorted(ruins), sorted(dif)
n_i, ru_i, di_i = auditoria_gim(fi); n_f, ru_f, di_f = auditoria_gim(ff)
res["E5"] = dict(gims_iso=n_i, nao_decodificam_iso=ru_i[:10], dif_jp_iso=len(di_i), gims_f14=n_f, nao_decodificam_f14=ru_f[:10],
                 dif_jp_f14=len(di_f), dif_jp_novas=sorted(set(di_i) - set(di_f))[:10], dif_jp_exemplos=di_i[:5])
# exceção 2 (v2): bd_zano.gim 16x120 → 32x120 = DIMENSAO_EXCECOES da A3 (HUD de vidas, só com --hud), linha 367 aprovada (17/11)
import re as _re
subs = le_tsv(REL / "substituicoes.tsv")
zano = [r for r in subs if r["recurso"] == "bd_zano.gim" and r["disco"] == "2"]
novas_expl = [d for d in set(di_i) - set(di_f) if d.startswith("/image_block/game_sharing/bd_zano.gim: JP (16, 120, 5) × (32, 120, 5)")
              and zano and zano[0]["estado"] == "APROVADO" and zano[0]["dim_pt"] == "32x120" and zano[0]["resultado"] == "PRONTO"]
res["E5"]["dif_jp_novas_explicadas"] = novas_expl
res["E5"]["dif_jp_novas_nao_explicadas"] = sorted(set(di_i) - set(di_f) - set(novas_expl))
ok["E5"] = not ru_i and not res["E5"]["dif_jp_novas_nao_explicadas"] and n_i == n_f
# E6
a, b = isofs.read_file(str(ISO), ENV), isofs.read_file(str(F14), ENV)
nd = sum(x != y for x, y in zip(a, b)) if len(a) == len(b) else -1
res["E6"] = dict(envpsp_igual_F14=a == b, bytes_diferentes=nd, tamanho_igual=len(a) == len(b), sha256=hashlib.sha256(a).hexdigest())
ok["E6"] = len(a) == len(b)
res["ok"] = ok; res["resultado"] = "OK" if all(ok.values()) else "DIVERGE"
OUT.with_suffix(".json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
md = [f"# Validação técnica da ISO de teste do D2 — 22NOV_ap (04/12) — {res['resultado']}", "",
      f"- ISO: `{res['E1']['iso']}` — {res['E1']['tamanho']:,} bytes; md5 {md5_i}; sha256 {sha_i}",
      f"- F14 (base) depois: md5 {md5_f}; sha256 {sha_f} ({'inalterada' if md5_f == F14_MD5 and sha_f == F14_SHA else 'ALTERADA'})", ""]
for k in sorted(ok): md.append(f"- **{k}: {'OK' if ok[k] else 'DIVERGE'}** — " + json.dumps(res[k], ensure_ascii=False, default=str)[:900])
md += ["", "Script: `IF/scripts/validar_iso_D2_ORN149_22nov_ap.py` (só leitura). Detalhe completo no `.json`.", ""]
OUT.with_suffix(".md").write_text("\n".join(md), encoding="utf-8")
for s in (".md", ".json"): OUT.with_suffix(s).chmod(0o444)
print(json.dumps({k: res[k] for k in ("ok", "resultado")}, ensure_ascii=False))
for k in ("E2", "E3", "E4", "E6"): print(k, json.dumps(res[k], ensure_ascii=False, default=str)[:1500])
