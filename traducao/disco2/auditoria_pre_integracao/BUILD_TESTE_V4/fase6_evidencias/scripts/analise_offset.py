"""Fase 6 — análise estrutural (somente leitura) do OBJ de uma cena: JP original x ISO V4.
Uso: python3 analise_offset.py CENA [CENA...]
Não grava nada no projeto."""
import struct, sys, json
from pathlib import Path
ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(ROOT / "ferramentas"))
import isofs
from oreimo_script import ResDat, parse_obj, INDEX_FIELDS, RANGE_FIELDS, split_speaker

ISO_JP = ROOT / "Ore no Imouto (Japan) Disc 2" / "Ore no Imouto (Japan) Disc 2.iso"
ISO_V4 = ROOT / "build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso"

def u32(b, o): return struct.unpack_from("<I", b, o)[0]

def load(iso):
    return ResDat(isofs.read_file(str(iso), "/PSP_GAME/INSDIR/RES.DAT"))

def idx_fields(b):
    out = {}
    for f in INDEX_FIELDS.get(b.type, ()):
        out[f] = u32(b.raw, f)
    if b.type in RANGE_FIELDS:
        fs, fc = RANGE_FIELDS[b.type]
        out["ini"] = u32(b.raw, fs); out["qtd"] = u32(b.raw, fc)
    return out

def analisar(rj, rv, cena, foco=None):
    oj = parse_obj(rj.obj(cena)); ov = parse_obj(rv.obj(cena))
    J, V = oj.blocks, ov.blocks
    # alinhamento: sequência de blocos não-texto deve ser idêntica; blocos 100 extras com id FFFF = continuação
    mapa = {}   # idx JP -> idx V4
    extras = []
    i = j = 0
    while i < len(J) and j < len(V):
        bj, bv = J[i], V[j]
        if bj.type == bv.type:
            if bj.type in (100, 104):
                # mesmo msg_id
                if bj.msg_id == bv.msg_id:
                    mapa[i] = j; i += 1; j += 1; continue
            else:
                mapa[i] = j; i += 1; j += 1; continue
        if bv.type == 100 and bv.msg_id == 0xFFFF and J[i-1].type == 100:
            extras.append(j); j += 1; continue
        raise SystemExit(f"{cena}: desalinhamento JP@{i} tipo {bj.type} x V4@{j} tipo {bv.type}")
    # blocos 100 FFFF imediatamente após outro 100 sem correspondência JP também são continuações
    while j < len(V):
        extras.append(j); j += 1
    assert i == len(J), (i, len(J))
    mapa[len(J)] = len(V)
    # 1) blocos não-texto idênticos byte a byte, exceto campos de índice
    problemas = []
    for a, b in mapa.items():
        if a == len(J): continue
        bj, bv = J[a], V[b]
        if bj.type in (100, 104, 700, 302):
            continue
        fj, fv = idx_fields(bj), idx_fields(bv)
        rawj, rawv = bytearray(bj.raw), bytearray(bv.raw)
        for f in INDEX_FIELDS.get(bj.type, ()):
            rawj[f:f+4] = rawv[f:f+4] = b"\0\0\0\0"
        if bj.type in RANGE_FIELDS:
            for f in RANGE_FIELDS[bj.type]:
                rawj[f:f+4] = rawv[f:f+4] = b"\0\0\0\0"
        if rawj != rawv:
            problemas.append(f"bloco JP@{a}/V4@{b} tipo {bj.type}: bytes diferem fora dos campos de índice")
        for k, vj in fj.items():
            if k == "qtd": continue
            esperado = mapa.get(vj)
            if esperado is None:
                problemas.append(f"JP@{a} tipo {bj.type} campo {k}={vj}: destino sem correspondência")
            elif fv[k] != esperado:
                problemas.append(f"JP@{a}->V4@{b} tipo {bj.type} campo {k}: JP {vj} -> V4 {fv[k]} (esperado {esperado})")
        if "qtd" in fj and fj["qtd"]:
            esp = mapa[fj["ini"] + fj["qtd"]] - mapa[fj["ini"]]
            if fv["qtd"] != esp:
                problemas.append(f"JP@{a} 1301 quantidade {fj['qtd']} -> {fv['qtd']} (esperado {esp})")
    saltos = [(a, J[a].type, idx_fields(J[a]), mapa[a], idx_fields(V[mapa[a]]))
              for a in range(len(J)) if J[a].type in INDEX_FIELDS or J[a].type in RANGE_FIELDS]
    return oj, ov, mapa, extras, problemas, saltos

if __name__ == "__main__":
    rj, rv = load(ISO_JP), load(ISO_V4)
    for cena in sys.argv[1:]:
        oj, ov, mapa, extras, prob, saltos = analisar(rj, rv, cena)
        print(f"== {cena}: JP {len(oj.blocks)} blocos, V4 {len(ov.blocks)} blocos; continuações inseridas em V4@{extras}")
        for e in extras:
            ant = max(k for k, v in mapa.items() if v < e)
            print(f"   V4@{e} = continuação de JP@{ant} (V4@{mapa[ant]}): {ov.blocks[e].text!r}")
        print(f"   saltos/janelas: {len(saltos)}; problemas: {len(prob)}")
        for p in prob: print("   !!", p)
        for s in saltos: print("   ", s)
