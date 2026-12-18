#!/usr/bin/env python3
"""Gera a cópia de trabalho das 2.610 traduções do Disco 2 a partir da cópia REVISAO_FINAL + um registro de correções.

Entradas (somente leitura; SHA-256 conferido antes/depois):
  traducao/disco2/humana/TRADUCOES_CONSOLIDADAS_DISCO2_2610_REVISAO_FINAL.tsv        (base: FINAL + 8 correções da RF)
  traducao/disco2/auditoria_pre_integracao/CORRECOES_TRABALHO_07NOV.tsv                (cena, idx, pt_anterior, pt_novo, …)
Saída (nova; nunca sobrescreve):
  traducao/disco2/humana/TRADUCOES_CONSOLIDADAS_DISCO2_2610_TRABALHO_07NOV.tsv

Só a célula pt-br das chaves do registro muda, e só se ela for exatamente `pt_anterior`. Todas as outras linhas e todas
as outras células saem byte a byte iguais à base (conferido). Não traduz, não aprova, não toca nas cenas.

Uso: python3 ferramentas/gerar_copia_trabalho_d2.py [--verificar]   (--verificar: só confere a saída já existente)
"""
import argparse
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "traducao" / "disco2" / "humana" / "TRADUCOES_CONSOLIDADAS_DISCO2_2610_REVISAO_FINAL.tsv"
REG = ROOT / "traducao" / "disco2" / "auditoria_pre_integracao" / "CORRECOES_TRABALHO_07NOV.tsv"
SAIDA = ROOT / "traducao" / "disco2" / "humana" / "TRADUCOES_CONSOLIDADAS_DISCO2_2610_TRABALHO_07NOV.tsv"
PT = 5   # coluna pt-br


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def linhas(p):
    raw = Path(p).read_bytes()
    assert raw.endswith(b"\n") and b"\r" not in raw and not raw.startswith(b"\xef\xbb\xbf"), p
    return raw.decode("utf-8").split("\n")[:-1]


def montar():
    base = linhas(BASE)
    cab = base[0].split("\t")
    assert cab[PT] == "pt-br" and cab[:2] == ["cena", "idx"], cab
    rl = linhas(REG)
    rc = rl[0].split("\t")
    reg = {}
    for ln in rl[1:]:
        d = dict(zip(rc, ln.split("\t")))
        k = (d["cena"], d["idx"])
        assert k not in reg, f"chave repetida no registro: {k}"
        reg[k] = d
    out, usados = [base[0]], set()
    for ln in base[1:]:
        f = ln.split("\t")
        assert len(f) == len(cab)
        k = (f[0], f[1])
        if k in reg:
            assert f[PT] == reg[k]["pt_anterior"], f"{k}: pt-br da base ≠ pt_anterior do registro"
            novo = reg[k]["pt_novo"]
            assert novo.strip() and "\t" not in novo and "\n" not in novo and novo != f[PT], k
            f = f[:PT] + [novo] + f[PT + 1:]
            usados.add(k)
        out.append("\t".join(f))
    falt = set(reg) - usados
    assert not falt, f"chaves do registro ausentes da base: {sorted(falt)}"
    return base, out, reg


def conferir(base, out, reg):
    b, o = [x.split("\t") for x in base[1:]], [x.split("\t") for x in out[1:]]
    ks = [(x[0], x[1]) for x in o]
    v = dict(
        linhas=len(o), chaves_distintas=len(set(ks)), mesma_ordem=[(x[0], x[1]) for x in b] == ks,
        cabecalho_igual=base[0] == out[0],
        linhas_identicas_fora_do_registro=sum(1 for x, y in zip(b, o) if (x[0], x[1]) not in reg and x == y),
        linhas_do_registro_so_ptbr=sum(1 for x, y in zip(b, o) if (x[0], x[1]) in reg and
                                       x[:PT] + x[PT + 1:] == y[:PT] + y[PT + 1:] and y[PT] == reg[(x[0], x[1])]["pt_novo"]),
        pt_vazio=sum(1 for y in o if not y[PT].strip()),
    )
    ok = (v["linhas"] == v["chaves_distintas"] == 2610 and v["mesma_ordem"] and v["cabecalho_igual"] and
          v["linhas_identicas_fora_do_registro"] == 2610 - len(reg) and v["linhas_do_registro_so_ptbr"] == len(reg)
          and v["pt_vazio"] == 0)
    return ok, v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verificar", action="store_true")
    a = ap.parse_args()
    h0 = {p.name: sha(p) for p in (BASE, REG)}
    base, out, reg = montar()
    texto = ("\n".join(out) + "\n").encode("utf-8")
    if a.verificar:
        igual = SAIDA.read_bytes() == texto
        print(f"{SAIDA.name}: {'idêntica' if igual else 'DIFERENTE'} ao que o registro produz")
        return 0 if igual else 1
    if SAIDA.exists():
        raise SystemExit(f"{SAIDA} já existe: não sobrescrevo (use --verificar)")
    ok, v = conferir(base, out, reg)
    if not ok:
        raise SystemExit(f"conferência falhou, nada gravado: {v}")
    SAIDA.write_bytes(texto)
    h1 = {p.name: sha(p) for p in (BASE, REG)}
    assert h0 == h1
    print(v, "\n", f"{len(reg)} correção(ões) aplicada(s) -> {SAIDA}\n sha256 {sha(SAIDA)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
