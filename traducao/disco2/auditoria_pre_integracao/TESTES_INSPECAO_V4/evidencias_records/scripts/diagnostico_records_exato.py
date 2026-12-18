"""Fase 7 — diagnóstico (mapa EXATO do construtor; mapa_exato.py) do 1301 (janela de Record) com várias opções, nos dados EMITIDOS (somente leitura).

Formato (confirmado pelo patch EN do Disco 1, BKIR_0107A@217): u32 +6 = n opções; para k = 0..n-1:
  +10+12k id do Record · +14+12k bloco de destino · +18+12k contagem de blocos da janela (EN a ajusta).
Para cada disco: JP original x RES.DAT emitido (Disco 1 = entrega; Disco 2 = ISO V4 de teste).
Saída: TSV com cada opção de cada 1301 (todas as cenas) e o estado no emitido.
Uso: python3 diagnostico_records.py SAIDA_DIR
"""
import struct, sys, csv
from pathlib import Path
ROOT = Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0, str(ROOT / "ferramentas"))
import isofs
from oreimo_script import ResDat, parse_obj, TEXT_LAYOUT
from mapa_exato import mapa_exato

u32 = lambda b, o: struct.unpack_from("<I", b, o)[0]
DISCOS = {
    "1": (ROOT / "build/extraido/disco1_jp/RES.DAT", ROOT / "entrega/Oreimo_Disco1_PTBR.iso"),
    "2": (ROOT / "Ore no Imouto (Japan) Disc 2/Ore no Imouto (Japan) Disc 2.iso",
          ROOT / "build/iso_teste/Oreimo_Disco2_PTBR_V4_INTEG_TESTE.iso"),
}


def load(p):
    p = Path(p)
    return ResDat(isofs.read_file(str(p), "/PSP_GAME/INSDIR/RES.DAT")) if p.suffix == ".iso" else ResDat.load(p)


def alinhar(oj, ov):
    """JP->emitido: blocos não-texto idênticos em ordem; blocos 100 id FFFF extras = continuações."""
    J, V = oj.blocks, ov.blocks
    mapa, extras, i, j = {}, [], 0, 0
    while i < len(J) and j < len(V):
        bj, bv = J[i], V[j]
        if bj.type == bv.type and (bj.type not in (100, 104) or bj.msg_id == bv.msg_id):
            mapa[i] = j; i += 1; j += 1; continue
        if bv.type == 100 and bv.msg_id == 0xFFFF:
            extras.append(j); j += 1; continue
        raise ValueError(f"desalinhado JP@{i}({bj.type}) x emitido@{j}({bv.type})")
    while j < len(V):
        extras.append(j); j += 1
    if i != len(J):
        raise ValueError("faltam blocos")
    mapa[len(J)] = len(V)
    return mapa, extras


def opcoes(raw):
    n = u32(raw, 6)
    return [(u32(raw, 10 + 12 * k), u32(raw, 14 + 12 * k), u32(raw, 18 + 12 * k)) for k in range(n)]


def main(saida):
    saida = Path(saida); saida.mkdir(parents=True, exist_ok=True)
    resumo = []
    for disco, (pj, pv) in DISCOS.items():
        rj, rv = load(pj), load(pv)
        linhas = []
        for sc in rj.scene_names():
            oj = parse_obj(rj.obj(sc))
            t1301 = [(i, b) for i, b in enumerate(oj.blocks) if b.type == 1301]
            if not t1301:
                continue
            try:
                ov = parse_obj(rv.obj(sc)); r = mapa_exato(disco, sc, rj.obj(sc), rv.obj(sc))
                if r is None: raise ValueError("mapa exato não reproduz o OBJ emitido")
                mapa, extras, _m = r; err = ""
            except Exception as e:  # noqa: BLE001
                mapa, extras, err = None, [], str(e)
            for i, b in t1301:
                ops = opcoes(b.raw)
                ops_v = opcoes(ov.blocks[mapa[i]].raw) if mapa else [None] * len(ops)
                for k, ((rid, dj, cj), ov_k) in enumerate(zip(ops, ops_v)):
                    if mapa is None:
                        estado, dv, cv, de, ce, alvo = "NAO_ALINHADO:" + err, "", "", "", "", ""
                    else:
                        _rid, dv, cv = ov_k
                        de = mapa.get(dj); ce = (mapa[dj + cj] - de) if (cj and dj + cj in mapa and de is not None) else cj
                        ok_d, ok_c = dv == de, cv == ce
                        estado = "OK" if ok_d and ok_c else ("DESTINO_ERRADO" if not ok_d else "CONTAGEM_DIFERE")
                        alvo = ""
                        if not ok_d and dv < len(ov.blocks):
                            bb = ov.blocks[dv]
                            alvo = f"emitido@{dv} tipo {bb.type}" + (f" → {u32(bb.raw, 6)}" if bb.type in (702, 703) else "") + \
                                   (f": {bb.text[:50]}" if bb.text else "")
                    linhas.append(dict(disco=disco, cena=sc, bloco_jp=i, bloco_emitido=mapa[i] if mapa else "",
                                       n_opcoes=len(ops), opcao=k + 1, record_id=rid, destino_jp=dj, contagem_jp=cj,
                                       destino_emitido=dv, contagem_emitida=cv, destino_esperado=de, contagem_esperada=ce,
                                       continuacoes_na_cena=len(extras), estado=estado, onde_cai=alvo))
        with open(saida / f"records_1301_disco{disco}.tsv", "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(linhas[0]), delimiter="\t"); w.writeheader(); w.writerows(linhas)
        blocos = {(l["cena"], l["bloco_jp"]) for l in linhas}
        multi = {(l["cena"], l["bloco_jp"]) for l in linhas if l["n_opcoes"] > 1}
        cen_multi = {c for c, _ in multi}
        multi_cont = {(l["cena"], l["bloco_jp"]) for l in linhas if l["n_opcoes"] > 1 and l["continuacoes_na_cena"]}
        errados = [l for l in linhas if l["estado"] != "OK"]
        resumo.append((disco, len(blocos), len(multi), len(cen_multi), len(multi_cont), errados))
    for disco, nb, nm, ncm, nmc, err in resumo:
        print(f"Disco {disco}: 1301={nb} | com 2+ opções={nm} em {ncm} cenas | 2+ opções em cena com continuação={nmc} | "
              f"opções com problema no emitido={len(err)}")
        for l in err:
            print("   ", {k: l[k] for k in ("cena", "bloco_jp", "opcao", "record_id", "destino_jp", "destino_emitido",
                                           "destino_esperado", "contagem_jp", "contagem_emitida", "contagem_esperada",
                                           "estado", "onde_cai")})


if __name__ == "__main__":
    main(sys.argv[1])
