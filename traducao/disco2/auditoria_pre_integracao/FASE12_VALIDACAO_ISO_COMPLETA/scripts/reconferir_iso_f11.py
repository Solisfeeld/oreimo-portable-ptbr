#!/usr/bin/env python3
# Fase 12: cópia de FASE11_ENSAIO_IMPORTACAO/scripts/verificar_iso_ensaio.py (inalterado); só muda a pasta de saída.
"""Fase 11: conferência da ISO de teste do ensaio (somente leitura; a ISO fica na raiz isolada e não é definitiva).

ISO do ensaio × ISO conjunta da Fase 10: arquivos internos (só RES.DAT e first.dat podem mudar), entradas de topo do
RES.DAT fora de script/ idênticas; OBJ de cada cena = build em memória das cenas do ensaio com o construtor experimental;
cenas diferentes da Fase 10 = as 130 cenas que receberam PT; oráculo de 702/1400/1301 em todas as cenas da ISO.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
F11 = Path(__file__).resolve().parents[1]  # Fase 12: grava na pasta da Fase 12
sys.path.insert(0, str(AP / "FASE10_TESTE_CONJUNTO/scripts"))
import verificar_pre_build as PB  # noqa: E402

isofs = PB.isofs
REF = ROOT / "build/fase10/raiz/build/iso_teste/F10_conjunta_RT.iso"
ISO = ROOT / "build/fase11/raiz/build/iso_teste/F11_ensaio_importacao.iso"
ENS = ROOT / "build/fase11/raiz/traducao/disco2/cenas"
BASE = ROOT / "build/fase10/raiz/traducao/disco2/cenas"


def sha_arq(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def main():
    out = []

    def log(*a):
        print(*a, flush=True)
        out.append(" ".join(str(x) for x in a))

    h = sha_arq(ISO)
    log(f"ISO do ensaio: {ISO} — {ISO.stat().st_size:,} bytes — SHA-256 {h}")
    er, ee = {e.path: e for e in isofs.entries(str(REF))}, {e.path: e for e in isofs.entries(str(ISO))}
    log(f"arquivos internos: referência F10 {len(er)}, ensaio {len(ee)}; iguais em nome: {set(er) == set(ee)}")
    regs = {n: {k: (vars(er[n])[k], vars(ee[n])[k]) for k in vars(er[n]) if vars(er[n])[k] != vars(ee[n]).get(k)}
            for n in sorted(set(er) & set(ee))}
    log(f"registros de diretório que mudam: { {n: d for n, d in regs.items() if d} }")
    difs = [n for n in sorted(set(er) & set(ee)) if not er[n].is_dir and
            isofs.read_file(str(REF), n) != isofs.read_file(str(ISO), n)]
    log(f"arquivos internos com conteúdo diferente: {difs}")
    rr = PB.OF.ResDat(isofs.read_file(str(REF), "/PSP_GAME/INSDIR/RES.DAT"))
    re_ = PB.OF.ResDat(isofs.read_file(str(ISO), "/PSP_GAME/INSDIR/RES.DAT"))
    topo = [a.name for a, b in zip(rr.top, re_.top) if a is not rr.script_entry and
            rr.data[a.data_offset:a.data_offset + a.data_size] != re_.data[b.data_offset:b.data_offset + b.data_size]]
    log(f"RES.DAT: entradas de topo fora de script/ diferentes: {topo}; nomes iguais: "
        f"{[a.name for a in rr.top] == [b.name for b in re_.top]}")
    internos = {}
    for nome in topo:
        a = next(x for x in rr.top if x.name == nome)
        b = next(x for x in re_.top if x.name == nome)
        internos[nome] = comparar_gpda(rr.data[a.data_offset:a.data_offset + a.data_size],
                                       re_.data[b.data_offset:b.data_offset + b.data_size], nome)
    log(f"arquivos internos dessas entradas que diferem: {internos} (esperado: só o fluxograma, que usa os títulos de cena)")
    topo_ok = all(v == ["main_resource/main_resource_data/flowmap/map.dat"] for v in internos.values()) and set(topo) <= {"main_resource"}
    rj = PB.OF.ResDat.load(ROOT / "build/extraido/disco2_jp/RES.DAT")
    nomes = PB.construir.load_names(disco="2")
    mud = []
    ruim, err = [], []
    esperadas = sorted(p.stem for p in ENS.glob("*.txt") if p.read_bytes() != (BASE / p.name).read_bytes())
    for sc in rr.scene_names():
        oe = re_.obj(sc)
        if rr.obj(sc) != oe:
            mud.append(sc)
        p = ENS / f"{sc}.txt"
        if not p.exists():
            if oe != rj.obj(sc):
                ruim.append((sc, "sem arquivo e ≠ JP"))
            continue
        ob, mp, n, _ = PB.construir_cena(PB.T9.EX, rj.obj(sc), PB.tradfile.parse(p)[1], nomes)
        if ob != oe:
            ruim.append((sc, "OBJ da ISO ≠ build em memória"))
        e, _ = PB.T9.conferir_emitido(rj.obj(sc), oe, mp, n)
        err += [(sc,) + x for x in e]
    log(f"cenas com OBJ diferente da Fase 10: {len(mud)}; = as {len(esperadas)} cenas que receberam PT: {mud == esperadas}")
    log(f"OBJ da ISO = build em memória: {'sim, ' + str(len(rr.scene_names())) + '/' + str(len(rr.scene_names())) if not ruim else ruim}")
    log(f"oráculo (702/1400/todas as opções do 1301) na ISO do ensaio: {len(err)} inconsistências {err}")
    ok = (not ruim and not err and mud == esperadas and set(difs) <= {"/PSP_GAME/INSDIR/RES.DAT", "/PSP_GAME/USRDIR/first.dat"}
          and topo_ok and set(er) == set(ee))
    log(f"RESULTADO PÓS-BUILD: {'OK' if ok else 'PROBLEMA'}")
    (F11 / "evidencias/f12_reconferencia_iso.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    (F11 / "evidencias/f12_reconferencia_iso.json").write_text(json.dumps(dict(iso=str(ISO), bytes=ISO.stat().st_size, sha256=h,
                                                                   arquivos_diferentes_da_f10=difs, cenas_diferentes=len(mud)),
                                                              indent=1), encoding="utf-8")
    sys.exit(0 if ok else 1)



def comparar_gpda(a: bytes, b: bytes, caminho=""):
    """Lista recursiva dos arquivos internos de uma entrada GPDA que diferem (para explicar a diferença de main_resource)."""
    from oreimo_core import gpda
    try:
        ea, eb = gpda.parse_gpda(a), gpda.parse_gpda(b)
    except Exception:  # noqa: BLE001
        return [caminho] if a != b else []
    if [x.name for x in ea] != [x.name for x in eb]:
        return [caminho + " (lista de entradas diferente)"]
    out = []
    for x, y in zip(ea, eb):
        da, db = a[x.data_offset:x.data_offset + x.data_size], b[y.data_offset:y.data_offset + y.data_size]
        if da != db:
            nome = x.name.decode("ascii", "replace") if isinstance(x.name, bytes) else str(x.name)
            out += comparar_gpda(da, db, f"{caminho}/{nome}")
    return out


if __name__ == "__main__":
    main()
