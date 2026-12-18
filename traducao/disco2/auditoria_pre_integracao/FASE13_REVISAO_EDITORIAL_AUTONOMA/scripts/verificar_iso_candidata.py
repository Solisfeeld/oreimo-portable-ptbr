#!/usr/bin/env python3
"""Fase 13 (somente leitura): ISO experimental da candidata × ISO de ensaio da Fase 11.

  * arquivos internos: só RES.DAT, first.dat e envpsp.dat podem mudar; RES.DAT fora de script/ idêntico;
  * cenas com OBJ diferente = exatamente as 19 cenas alteradas na candidata;
  * OBJ de cada cena = build em memória das cenas da candidata com o construtor da raiz (patch dos Records), 269/269;
  * oráculo de 702 / 1400 / todas as opções de 1301: 0 inconsistências;
  * nas 19 cenas: mesmo nº de blocos e mesma sequência de tipos da F11; os únicos blocos diferentes são de texto (100)
    e pertencem às unidades alteradas; o texto emitido de cada unidade alterada = layout do texto escolhido;
  * envpsp.dat: só os tokens 2619 e 6109 mudam.
Saída: evidencias/verificacao_iso_candidata.txt e .json
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
AP = ROOT / "traducao/disco2/auditoria_pre_integracao"
F13 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(AP / "FASE10_TESTE_CONJUNTO/scripts"))
import verificar_pre_build as PB  # noqa: E402

isofs = PB.isofs
F11ISO = ROOT / "build/fase11/raiz/build/iso_teste/F11_ensaio_importacao.iso"
ISO = ROOT / "build/fase13/raiz/build/iso_teste/F13_candidata_editorial.iso"
CEN = ROOT / "build/fase13/raiz/traducao/disco2/cenas"
CEN11 = ROOT / "build/fase11/raiz/traducao/disco2/cenas"


def sha_arq(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def main():
    out, ok = [], True

    def log(*a):
        print(*a, flush=True)
        out.append(" ".join(str(x) for x in a))

    h = sha_arq(ISO)
    log(f"ISO candidata: {ISO} — {ISO.stat().st_size:,} bytes — SHA-256 {h}")
    er, ee = {e.path: e for e in isofs.entries(str(F11ISO))}, {e.path: e for e in isofs.entries(str(ISO))}
    difs = [n for n in sorted(set(er) & set(ee)) if not er[n].is_dir and
            isofs.read_file(str(F11ISO), n) != isofs.read_file(str(ISO), n)]
    log(f"arquivos internos diferentes da F11: {difs}; mesmos nomes: {set(er) == set(ee)}")
    ok &= set(er) == set(ee) and set(difs) <= {"/PSP_GAME/INSDIR/RES.DAT", "/PSP_GAME/USRDIR/first.dat", "/PSP_GAME/USRDIR/envpsp.dat"}
    rr = PB.OF.ResDat(isofs.read_file(str(F11ISO), "/PSP_GAME/INSDIR/RES.DAT"))
    re_ = PB.OF.ResDat(isofs.read_file(str(ISO), "/PSP_GAME/INSDIR/RES.DAT"))
    topo = [a.name for a, b in zip(rr.top, re_.top) if a is not rr.script_entry and
            rr.data[a.data_offset:a.data_offset + a.data_size] != re_.data[b.data_offset:b.data_offset + b.data_size]]
    log(f"RES.DAT: entradas de topo fora de script/ diferentes: {topo}")
    ok &= not topo
    rj = PB.OF.ResDat.load(ROOT / "build/extraido/disco2_jp/RES.DAT")
    nomes = PB.construir.load_names(disco="2")
    alteradas = sorted(p.stem for p in CEN.glob("*.txt") if p.read_bytes() != (CEN11 / p.name).read_bytes())
    mud, ruim, err, blocos = [], [], [], {}
    for sc in rr.scene_names():
        oe = re_.obj(sc)
        if rr.obj(sc) != oe:
            mud.append(sc)
        p = CEN / f"{sc}.txt"
        if not p.exists():
            if oe != rj.obj(sc):
                ruim.append((sc, "sem arquivo e ≠ JP"))
            continue
        ob, mp, n, _ = PB.construir_cena(PB.T9.EX, rj.obj(sc), PB.tradfile.parse(p)[1], nomes)
        if ob != oe:
            ruim.append((sc, "OBJ ≠ build em memória"))
        e, _ = PB.T9.conferir_emitido(rj.obj(sc), oe, mp, n)
        err += [(sc,) + x for x in e]
        if sc in alteradas:
            a, b = PB.OF.parse_obj(rr.obj(sc)), PB.OF.parse_obj(oe)
            tipos_iguais = [x.type for x in a.blocks] == [x.type for x in b.blocks]
            dif = [i for i, (x, y) in enumerate(zip(a.blocks, b.blocks)) if x.raw != y.raw]
            so_texto = all(a.blocks[i].type == 100 for i in dif)
            blocos[sc] = {"blocos": len(b.blocks), "mesma_sequencia_de_tipos": tipos_iguais, "blocos_diferentes": dif,
                          "so_blocos_de_texto": so_texto}
            ok &= tipos_iguais and so_texto and len(a.blocks) == len(b.blocks)
    log(f"cenas com OBJ diferente da F11: {len(mud)}; = as {len(alteradas)} cenas alteradas: {mud == alteradas}")
    log(f"OBJ = build em memória: {'sim, ' + str(len(rr.scene_names())) + '/' + str(len(rr.scene_names())) if not ruim else ruim}")
    log(f"oráculo (702/1400/todas as opções do 1301): {len(err)} inconsistências {err[:5]}")
    for sc, v in blocos.items():
        log(f"  {sc}: {v['blocos']} blocos (= F11), tipos iguais {v['mesma_sequencia_de_tipos']}, blocos de texto alterados "
            f"{v['blocos_diferentes']}")
    ok &= not ruim and not err and mud == alteradas
    # envpsp.dat: compara as strings tokenizadas (ferramentas/envpsp.tokenize)
    sys.path.insert(0, str(ROOT / "build/fase13/raiz/ferramentas"))
    import envpsp
    _, ta = envpsp.tokenize(isofs.read_file(str(F11ISO), "/PSP_GAME/USRDIR/envpsp.dat"))
    _, tb = envpsp.tokenize(isofs.read_file(str(ISO), "/PSP_GAME/USRDIR/envpsp.dat"))
    sa, sb = [v for t, v in ta if t == "s"], [v for t, v in tb if t == "s"]
    dif_env = [(i, a, b) for i, (a, b) in enumerate(zip(sa, sb)) if a != b]
    log(f"envpsp.dat: {len(sa)} × {len(sb)} strings; diferentes: {len(dif_env)}")
    for i, a, b in dif_env:
        log(f"  string {i}: {a[:60]!r} → {b[:60]!r}")
    ok &= len(sa) == len(sb) and len(dif_env) <= 2
    log(f"RESULTADO: {'OK' if ok else 'PROBLEMA'}")
    (F13 / "evidencias").mkdir(exist_ok=True)
    (F13 / "evidencias/verificacao_iso_candidata.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    (F13 / "evidencias/verificacao_iso_candidata.json").write_text(json.dumps(
        {"iso": str(ISO), "sha256": h, "bytes": ISO.stat().st_size, "arquivos_diferentes": difs, "cenas_alteradas": alteradas,
         "blocos": blocos, "oraculo_inconsistencias": len(err), "ok": ok}, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
