#!/usr/bin/env python3
"""Fase 14 (somente leitura): mapa dos balões de réplica do Disco 2.

Para cada bloco 1400 (janela de réplica da Conversa a Dois) do OBJ JP do Disco 2: id global do balão (u16 em +6,
FORMATOS §8: id k = k-ésimo nome da lista ordenada de image_tukkomi), destino COM réplica (+14), destino SEM réplica
(+18), prazo (+22) e as falas a partir do destino COM réplica (JP + PT da candidata da Fase 13 = raiz isolada da Fase 14).
Confere também que cada balão global tem a cópia por cena (script/<CENA>/000/003image_tukkomi/) com o mesmo conteúdo.
Saída: _trabalho/mapa_baloes.json e _trabalho/mapa_baloes.txt
"""
import gzip
import hashlib
import json
import struct
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
R14 = ROOT / "build/fase14/raiz"
sys.path.insert(0, str(ROOT / "ferramentas"))
import oreimo_script as osc  # noqa: E402
import tradfile  # noqa: E402
from oreimo_core import gpda  # noqa: E402

F14 = Path(__file__).resolve().parents[1]


def entradas(blob, caminho=""):
    for x in gpda.parse_gpda(blob):
        d = blob[x.data_offset:x.data_offset + x.data_size]
        c = f"{caminho}/{x.name.strip()}" if caminho else x.name.strip()
        if d[:4] == b"GPDA":
            yield from entradas(d, c)
        else:
            yield c, d


def main():
    res = (ROOT / "build/extraido/disco2_jp/RES.DAT").read_bytes()
    rd = osc.ResDat(res)
    tk_global, tk_cena = {}, {}
    for c, d in entradas(res):
        if "tukkomi" not in c:
            continue
        dd = gzip.decompress(d) if d[:2] == b"\x1f\x8b" else d
        md5 = hashlib.md5(dd).hexdigest()
        nome = c.split("/")[-1].replace(".gz", "").replace(".gim", "")
        if c.startswith("image_tukkomi/"):
            tk_global[nome] = md5
        else:
            tk_cena.setdefault(nome, []).append((c, md5))
    nomes = sorted(tk_global)
    pt = {}
    for p in sorted((R14 / "traducao/disco2/cenas").glob("*.txt")):
        for u in tradfile.parse(p)[1]:
            pt[(p.stem, u.idx)] = u
    janelas = []
    for cena in rd.scene_names():
        ob = osc.parse_obj(rd.obj(cena))
        for i, b in enumerate(ob.blocks):
            if b.type != 1400:
                continue
            gid = struct.unpack_from("<H", b.raw, 6)[0]
            com, sem, prazo = struct.unpack_from("<III", b.raw, 14)
            falas = []
            for j in range(com, min(com + 6, len(ob.blocks))):
                bj = ob.blocks[j]
                if bj.type == 100:
                    u = pt.get((cena, j))
                    falas.append({"idx": j, "jp": bj.text, "pt": getattr(u, "pt", None) if u else None})
                    if len(falas) >= 2:
                        break
            janelas.append({"cena": cena, "bloco": i, "id": gid, "imagem": nomes[gid] if gid < len(nomes) else None,
                            "com": com, "sem": sem, "prazo_ms": prazo, "falas_com": falas})
    usadas = {j["imagem"] for j in janelas}
    out = {"n_global": len(nomes), "nomes": nomes, "nao_usadas": sorted(set(nomes) - usadas),
           "copias_por_cena": {n: tk_cena.get(n, []) for n in nomes},
           "copia_difere": sorted(n for n in nomes if any(m != tk_global[n] for _c, m in tk_cena.get(n, []))),
           "sem_copia": sorted(n for n in nomes if not tk_cena.get(n)),
           "janelas": janelas}
    (F14 / "_trabalho").mkdir(exist_ok=True)
    (F14 / "_trabalho/mapa_baloes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(F14 / "_trabalho/mapa_baloes.txt", "w", encoding="utf-8") as f:
        for j in janelas:
            f.write(f"{j['cena']} @{j['bloco']} id={j['id']} {j['imagem']} com->{j['com']} sem->{j['sem']} {j['prazo_ms']}ms\n")
            for fa in j["falas_com"]:
                f.write(f"    @{fa['idx']} {fa['jp']} || PT: {fa['pt']}\n")
    print("balões globais:", len(nomes), "| janelas 1400:", len(janelas), "| não usados:", out["nao_usadas"],
          "| cópia difere:", out["copia_difere"], "| sem cópia:", out["sem_copia"])


if __name__ == "__main__":
    main()
