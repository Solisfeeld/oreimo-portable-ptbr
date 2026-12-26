#!/usr/bin/env python3
"""T-8 v5 (26/12/2026): gera os arquivos do D1 da v5 a partir da v4 e de RETICENCIAS_18_APROVADAS.tsv, e copia os demais.

Uso (na raiz do projeto): python3 traducao/AUDITORIA_GLOBAL_06DEZ/T8_APROVADO_V5_26DEZ/reproducao/t8_reticencias_v5_26dez.py [pasta de saída]
Só lê a v4 (T8_APROVADO_V4_17DEZ). Sem pasta de saída, só confere: refaz tudo em memória e compara com os arquivos da v5.
Garante que, nos 18 tokens, a única diferença é "......" → "..." e que o número de linhas e os limites de largura não mudam."""
import csv
import hashlib
import io
import sys
from pathlib import Path

V5 = Path(__file__).resolve().parents[1]
AG = V5.parent
V4 = AG / "T8_APROVADO_V4_17DEZ"
sys.path[:0] = [str(AG.parents[1] / "ferramentas"), str(AG / "scripts")]
import envpsp  # noqa: E402
import t8_dicas_layout_17dez as L  # noqa: E402

IGUAIS = {"envpsp_D2_T8_v4.tsv": "envpsp_D2_T8_v5.tsv", "envpsp_D2_T8_v4.dat": "envpsp_D2_T8_v5.dat",
          "EBOOT_D1_PATCH_T8.json": "EBOOT_D1_PATCH_T8.json", "LAYOUT_DICAS.json": "LAYOUT_DICAS.json", "TOKENS_DICAS.tsv": "TOKENS_DICAS.tsv"}


def linha(campos):
    b = io.StringIO()
    csv.writer(b, delimiter="\t", lineterminator="").writerow(campos)
    return b.getvalue()


def trocar(dados, col, novos, chave, ajuste=None):
    """Troca a coluna col das linhas cuja chave está em novos; o resto do arquivo fica byte a byte igual."""
    ls = dados.decode("utf-8").split("\n")
    fim = "\r" if ls[0].endswith("\r") else ""
    cab = ls[0].rstrip("\r").split("\t")
    ic, feitos = cab.index(col), set()
    for k, ln in enumerate(ls[1:], 1):
        ln = ln.rstrip("\r") if fim else ln
        if "\t" not in ln:
            continue
        c = next(csv.reader([ln], delimiter="\t"))
        t = chave(dict(zip(cab, c)))
        if t in novos:
            assert linha(c) == ln and c[ic] == novos[t][0], t
            c[ic] = novos[t][1]
            if ajuste:
                ajuste(cab, c)
            ls[k] = linha(c) + fim
            feitos.add(t)
    assert feitos == set(novos)
    return "\n".join(ls).encode("utf-8")


def larguras(cab, c):
    r = dict(zip(cab, c))
    lims = L.LIM_2L if r["linhas_titulo"] == "2" else L.LIM_1L
    ln = c[cab.index("texto")].split("_")
    assert len(ln) == int(r["n_linhas"]) and L.cabe(ln, lims), r["token"]
    novas = [L.E4.W(x) for x in ln]
    assert all(n <= int(v) for n, v in zip(novas, r["larguras_u"].split())), r["token"]
    c[cab.index("larguras_u")] = " ".join(map(str, novas))


def gerar():
    novos = {}
    for r in csv.DictReader(open(V5 / "RETICENCIAS_18_APROVADAS.tsv", encoding="utf-8"), delimiter="\t"):
        a, b = r["pt_v4"], r["pt_v5"]
        assert a != b and a.replace("......", "...") == b.replace("......", "...") and a.count("_") == b.count("_"), r["token"]
        assert len(a) - len(b) == 3 * int(r["trocas"]), r["token"]
        novos[r["token"]] = (a, b)
    assert len(novos) == 18
    out = {}
    out["envpsp_D1_T8_v5.tsv"] = trocar((V4 / "envpsp_D1_T8_v4.tsv").read_bytes(), "pt", novos, lambda r: r["token"])
    head, t = envpsp.tokenize((V4 / "envpsp_D1_T8_v4.dat").read_bytes())
    for k, (a, b) in novos.items():
        assert t[int(k)] == ("s", a), k
        t[int(k)] = ("s", b)
    out["envpsp_D1_T8_v5.dat"] = envpsp.build(head, t)
    out["DIAGRAMACAO_FINAL_V5.tsv"] = trocar((V4 / "DIAGRAMACAO_FINAL_V4.tsv").read_bytes(), "texto", novos,
                                             lambda r: r["token"] if r["disco"] == "1" else None, larguras)
    for a, b in IGUAIS.items():
        out[b] = (V4 / a).read_bytes()
    return out


if __name__ == "__main__":
    arqs, dif = gerar(), 0
    saida = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    for nome, dados in arqs.items():
        if saida:
            (saida / nome).write_bytes(dados)
        ok = ((saida or V5) / nome).read_bytes() == dados
        dif += not ok
        print("OK " if ok else "DIFERENTE", hashlib.sha256(dados).hexdigest(), nome)
    sys.exit(1 if dif else 0)
