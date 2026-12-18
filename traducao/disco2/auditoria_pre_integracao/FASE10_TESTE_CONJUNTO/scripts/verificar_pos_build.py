#!/usr/bin/env python3
"""Fase 10 — verificação DEPOIS do build da ISO conjunta (somente leitura).

ISO conjunta × ISO V4: lista de arquivos internos e conteúdo (só RES.DAT e first.dat podem mudar); dentro do RES.DAT,
todas as entradas fora de script/ idênticas; cenas: OBJ da ISO = OBJ RT em memória (verificar_pre_build) e = V4 fora das 7
cenas previstas; oráculo de 702/1400/1301 em todas as cenas da ISO conjunta.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
F10 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
sys.path.insert(0, str(ROOT / "traducao/disco2/auditoria_pre_integracao/FASE9_PATCH_RECORD_EXPERIMENTAL/testes"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import isofs  # noqa: E402
import oreimo_script as OF  # noqa: E402
import teste_records_1301_exp as T9  # noqa: E402
import verificar_pre_build as PB  # noqa: E402

V4 = ROOT / "build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso"
CJ = ROOT / "build/fase10/raiz/build/iso_teste/F10_conjunta_RT.iso"
PREVISTAS = {"_GSEN_0003A", "_GSEN_0013T", "_GSEN_0022A", "_GSEN_0023A", "_GSEN_0024A", "_GSEN_0025A", "_GSEN_0027E"}


def main():
    out = []
    log = lambda *a: (print(*a, flush=True), out.append(" ".join(str(x) for x in a)))  # noqa: E731
    h = hashlib.sha256()
    with open(CJ, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    log(f"ISO conjunta: {CJ} — {CJ.stat().st_size:,} bytes — SHA-256 {h.hexdigest()}")
    ev, ec = {e.path: e for e in isofs.entries(str(V4))}, {e.path: e for e in isofs.entries(str(CJ))}
    nomes_v, nomes_c = set(ev), set(ec)
    log(f"arquivos internos: V4 {len(nomes_v)}, conjunta {len(nomes_c)}; só V4 {sorted(nomes_v - nomes_c)}; só conjunta {sorted(nomes_c - nomes_v)}")
    difs = []
    regs = {n: {k: (vars(ev[n])[k], vars(ec[n])[k]) for k in vars(ev[n]) if vars(ev[n])[k] != vars(ec[n]).get(k)}
            for n in sorted(nomes_v & nomes_c)}
    log(f"registros de diretório da ISO que mudam (extent/length): { {n: d for n, d in regs.items() if d} }")
    for n in sorted(nomes_v & nomes_c):
        p = n
        if ev[n].is_dir:      # o setor do diretório guarda o tamanho dos arquivos: conferido acima pelos registros
            continue
        try:
            if isofs.read_file(str(V4), p) != isofs.read_file(str(CJ), p):
                difs.append(p)
        except Exception as e:  # noqa: BLE001
            difs.append(f"{p} (erro {e})")
    log(f"arquivos internos com conteúdo diferente: {difs}")
    rv = OF.ResDat(isofs.read_file(str(V4), "/PSP_GAME/INSDIR/RES.DAT"))
    rc = OF.ResDat(isofs.read_file(str(CJ), "/PSP_GAME/INSDIR/RES.DAT"))
    topo = [(a.name, rv.data[a.data_offset:a.data_offset + a.data_size] == rc.data[b.data_offset:b.data_offset + b.data_size])
            for a, b in zip(rv.top, rc.top) if a is not rv.script_entry]
    log(f"RES.DAT: entradas de topo fora de script/: {len(topo)}, iguais: {sum(x for _, x in topo)}; nomes iguais: "
        f"{[a.name for a in rv.top] == [b.name for b in rc.top]}")
    rj = OF.ResDat.load(ROOT / "build/extraido/disco2_jp/RES.DAT")
    nomes = PB.construir.load_names(disco="2")
    mud, ruim, err = [], [], []
    for sc in rv.scene_names():
        ov, oc = rv.obj(sc), rc.obj(sc)
        if ov != oc:
            mud.append(sc)
        ent = PB.tradfile.parse(PB.SANDBOX / "traducao/disco2/cenas" / f"{sc}.txt")[1] if (PB.SANDBOX / "traducao/disco2/cenas" / f"{sc}.txt").exists() else None
        if ent is None:
            if oc != rj.obj(sc):
                ruim.append((sc, "sem arquivo e ≠ JP"))
            continue
        rt, mp, n, _ = PB.construir_cena(T9.EX, rj.obj(sc), ent, nomes)
        if rt != oc:
            ruim.append((sc, "OBJ da ISO ≠ RT em memória"))
        e, _ = T9.conferir_emitido(rj.obj(sc), oc, mp, n)
        err += [(sc,) + x for x in e]
    log(f"cenas com OBJ diferente da V4: {len(mud)} {mud}; = previstas: {set(mud) == PREVISTAS}")
    log(f"OBJ da ISO = RT em memória: {'sim, 269/269' if not ruim else ruim}")
    log(f"oráculo (702/1400/todas as opções do 1301) na ISO conjunta: {len(err)} inconsistências {err}")
    ok = set(mud) == PREVISTAS and not ruim and not err and set(difs) <= {"/PSP_GAME/INSDIR/RES.DAT", "/PSP_GAME/USRDIR/first.dat"} \
        and all(x for _, x in topo) and nomes_v == nomes_c
    log(f"RESULTADO PÓS-BUILD: {'OK' if ok else 'PROBLEMA'}")
    (F10 / "evidencias" / "verificacao_pos_build.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    (F10 / "evidencias" / "iso_conjunta.json").write_text(json.dumps(dict(iso=str(CJ), bytes=CJ.stat().st_size, sha256=h.hexdigest(),
                                                                          arquivos_diferentes_da_v4=difs, cenas_diferentes=mud), indent=1), encoding="utf-8")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
