#!/usr/bin/env python3
"""T-8 (17/12/2026) — ISOs de TESTE com a correção completa das Dicas (autorização: AG/PROMPT_MIKE_17DEZ_T8_EXECUCAO_IMEDIATA_SEM_HORARIO.md).

Cada ISO = cópia da base com SÓ estes arquivos trocados (o resto é conferido byte a byte):
* D1: base `entrega/Oreimo_Disco1_PTBR.iso` (md5 1ea0b2ba, só leitura) -> envpsp.dat (T8) + EBOOT.BIN (patch eboot_dicas_titulo);
* D2: base `build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso` (só leitura) -> envpsp.dat (T8).
O envpsp T8 sai do mesmo `envpsp.construir` do build, com a cópia `T8_CORRECAO_COMPLETA_17DEZ/envpsp_D{d}_T8.tsv` (só as páginas O.R.E.
trocadas) e a tabela de números oficial, mais o patch do HUD do quebra-blocos que a A3 (--hud) aplicou nas bases. Prova de reprodutibilidade antes: o TSV oficial tem de gerar o envpsp.dat da base byte a byte.
Uso: [T8_TSV_DIR=pasta] t8_iso_teste_17dez.py 1|2 [sufixo]   (sufixo, ex. "v2": ISO ..._17dez_v2.iso e ISO_TESTE_D{d}_v2.json; as anteriores
ficam; com T8_TSV_DIR, o TSV é <pasta>/envpsp_D{d}_T8_<sufixo>.tsv — ex. a v3 da revisão linguística)
"""
import hashlib
import json
import os
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas"))
sys.path.insert(0, str(ROOT / "ferramentas/oreimo_core"))
import envpsp  # noqa: E402
import isofs  # noqa: E402
import iso_grow  # noqa: E402
import eboot_dicas_titulo  # noqa: E402

T8 = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/T8_CORRECAO_COMPLETA_17DEZ"
BASE = {1: ROOT / "entrega/Oreimo_Disco1_PTBR.iso", 2: ROOT / "build/iso_teste/Oreimo_D2_TESTE_EXP_posA6_E5_07dez.iso"}
SAIDA = {1: ROOT / "build/iso_teste/Oreimo_D1_TESTE_T8_DICAS_17dez.iso", 2: ROOT / "build/iso_teste/Oreimo_D2_TESTE_T8_DICAS_17dez.iso"}
ENV, EBOOT = "/PSP_GAME/USRDIR/envpsp.dat", "/PSP_GAME/SYSDIR/EBOOT.BIN"


def env_de(d, tsv):
    ext = ROOT / "build/extraido"
    os.environ["OREIMO_NUMEROS"] = str(ROOT / f"traducao/disco{d}/sistema/envpsp_numeros.tsv")
    b, rep = envpsp.construir(ext / f"disco{d}_jp/envpsp.dat", ext / f"disco{d}_en/envpsp.dat", tsv, fallback_en=(d == 1))
    return b


# HUD do quebra-blocos aplicado pela A3 (--hud, PATCHES_BINARIOS.tsv 17/11) nas ISOs de base: mesmos bytes de sobrepor_manifesto.py
HUD_ANTES = struct.pack("<9i", 452, 176, 16, 20, 422, 164, 10, 12, 10)
HUD_DEPOIS = struct.pack("<9i", 452, 176, 24, 20, 423, 164, 10, 12, 10)


def hud(env):
    assert env.count(HUD_ANTES) == 1 and env.count(HUD_DEPOIS) == 0
    off = env.find(HUD_ANTES)
    return env[:off] + HUD_DEPOIS + env[off + len(HUD_ANTES):]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    d = int(sys.argv[1])
    suf = f"_{sys.argv[2]}" if len(sys.argv) > 2 else ""
    base, out = BASE[d], SAIDA[d].with_name(SAIDA[d].stem + suf + ".iso")
    md5_base_antes = hashlib.md5(base.read_bytes()).hexdigest()
    env_base = isofs.read_file(str(base), ENV)
    oficial = hud(env_de(d, ROOT / f"traducao/disco{d}/sistema/envpsp.tsv"))
    if oficial != env_base:
        raise SystemExit(f"D{d}: o envpsp.tsv oficial NÃO reproduz o envpsp.dat da base ({len(oficial)} x {len(env_base)}): parar")
    # opcional (v3, revisão linguística de 17/12): T8_TSV_DIR = pasta com envpsp_D{d}_T8_<sufixo>.tsv (senão, a v2 de T8)
    tsv = Path(os.environ["T8_TSV_DIR"]) / f"envpsp_D{d}_T8{suf}.tsv" if os.environ.get("T8_TSV_DIR") else T8 / f"envpsp_D{d}_T8.tsv"
    print("envpsp TSV:", tsv)
    novo_env = hud(env_de(d, tsv))
    trocas = {ENV: novo_env}
    if d == 1:
        trocas[EBOOT] = eboot_dicas_titulo.aplicar(isofs.read_file(str(base), EBOOT))
    rep = iso_grow.write_files_into_iso(str(base), trocas, str(out))
    # conferência: arquivos trocados relidos; todos os outros iguais à base
    for p, b in trocas.items():
        assert isofs.read_file(str(out), p) == b, p
    eb, eo = {e.path: e for e in isofs.entries(str(base)) if not e.is_dir}, {e.path: e for e in isofs.entries(str(out)) if not e.is_dir}
    assert set(eb) == set(eo)
    iguais = 0
    with open(base, "rb") as fb, open(out, "rb") as fo:
        for p, e in eb.items():
            if p.upper() in {x.upper() for x in trocas}:
                continue
            fb.seek(e.extent * 2048); fo.seek(eo[p].extent * 2048)
            assert e.length == eo[p].length and fb.read(e.length) == fo.read(e.length), p
            iguais += 1
    md5_base_depois = hashlib.md5(base.read_bytes()).hexdigest()
    assert md5_base_antes == md5_base_depois
    res = {"disco": d, "base": str(base.relative_to(ROOT)), "md5_base": md5_base_antes, "saida": str(out.relative_to(ROOT)),
           "md5_saida": hashlib.md5(out.read_bytes()).hexdigest(), "envpsp_oficial_reproduz_base": True,
           "trocados": {p: {"sha256_base": sha(isofs.read_file(str(base), p)), "sha256_teste": sha(b), "bytes": len(b)} for p, b in trocas.items()},
           "outros_arquivos_iguais": iguais, "iso_grow": rep}
    (T8 / f"ISO_TESTE_D{d}{suf}.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "iso_grow"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
