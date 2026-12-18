"""Diagnóstico (só leitura do projeto; saída em pasta temporária) das 3 falhas de testes/teste_auditoria_d2.py."""
import collections, contextlib, csv, io, json, sys, tempfile
from pathlib import Path
ROOT = Path("/home/mike/Documentos/Oreimo"); sys.path.insert(0, str(ROOT / "ferramentas"))
import auditoria_pre_integracao_d2 as A
def tsv(p):
    t = Path(p).read_text(encoding="utf-8").split("\n"); cab = t[0].split("\t")
    return [dict(zip(cab, l.split("\t"))) for l in t[1:] if l]
def rodar(saida, *extra):
    argv = sys.argv; sys.argv = ["auditoria", "--saida", str(saida), *extra]
    try:
        with contextlib.redirect_stdout(io.StringIO()): A.main()
    finally: sys.argv = argv
base = ROOT / "testes/auditoria_d2/base_original"
k43 = {(r["cena"], r["idx"]) for r in csv.DictReader(open(ROOT / "traducao/disco2/auditoria_pre_integracao/INTEGRACAO_V4/LISTA_43_ENTRADAS.tsv"), delimiter="\t")}
with tempfile.TemporaryDirectory(dir=".") as td:
    td = Path(td); rodar(td / "a")
    tec = lambda rows: collections.Counter((o["conjunto"], o["cena"], o["idx"], o["categoria"], o["gravidade"], o["descricao"]) for o in rows if o["categoria"] not in A.LINGUISTICAS)
    ob, oco = tec(tsv(base / "OCORRENCIAS.tsv")), tec(tsv(td / "a" / "OCORRENCIAS.tsv"))
    so_b, so_n = ob - oco, oco - ob
    print(f"1) ocorrências técnicas: base {sum(ob.values())}, hoje {sum(oco.values())}; só na base {sum(so_b.values())}, só hoje {sum(so_n.values())}")
    for k in list(so_b)[:6]: print("   só base:", k[:5], k[5][:70], "| chave na V4:", (k[1], k[2]) in k43)
    for k in list(so_n)[:6]: print("   só hoje:", k[:5], k[5][:70], "| chave na V4:", (k[1], k[2]) in k43)
    print("   todas as chaves divergentes estão nas 43 da V4:", all((k[1], k[2]) in k43 for k in list(so_b) + list(so_n)))
    cb = {(x["cena"], x["idx"]): x for x in tsv(base / "COBERTURA_AUDITORIA.tsv")}
    dif = [(k, c, cb[k][c], x[c]) for x in tsv(td / "a" / "COBERTURA_AUDITORIA.tsv") for k in [(x["cena"], x["idx"])]
           for c in ("validacao_estrutural", "apresentacao", "forma_no_consolidado", "origem") if cb[k][c] != x[c]]
    ks = {d[0] for d in dif}
    print(f"2) COBERTURA: {len(dif)} campos divergentes em {len(ks)} chaves; todas nas 43 da V4: {ks <= k43}; campos: {collections.Counter(d[1] for d in dif)}")
    for d in dif[:4]: print("   ", d[0], d[1], "|", d[2][:50], "→", d[3][:50])
    rodar(td / "t", "--consolidado", "trabalho")
    o3 = [o for o in tsv(td / "t" / "OCORRENCIAS.tsv") if o["conjunto"] == "2610" and o["categoria"] not in A.LINGUISTICAS and o["gravidade"] in ("BLOQUEANTE", "ALTA")]
    print(f"3) modo trabalho: {len(o3)} problemas BLOQUEANTE/ALTA; categorias {collections.Counter((o['categoria'], o['gravidade']) for o in o3)}")
    for o in o3[:8]: print("   ", o["cena"], o["idx"], o["categoria"], o["gravidade"], o["descricao"][:90], "| V4:", (o["cena"], o["idx"]) in k43)
    json.dump(dict(so_base=[list(k) for k in so_b], so_hoje=[list(k) for k in so_n], cobertura=dif, trabalho_bloq=o3), open("diag_auditoria.json", "w"), ensure_ascii=False, indent=1)
