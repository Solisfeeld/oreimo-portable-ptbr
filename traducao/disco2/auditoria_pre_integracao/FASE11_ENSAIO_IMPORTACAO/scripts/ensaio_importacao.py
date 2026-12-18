#!/usr/bin/env python3
"""Fase 11, etapa 3: ensaio da importação das 2.567 SOMENTE na raiz isolada build/fase11/raiz.

  A) importador oficial (cópia da raiz isolada) em --simular sobre IMPORTACAO_SEGURA_2567.tsv: como nenhuma linha está
     APROVADA (e o estado não é falsificado), ele deve aceitar 0 linhas;
  B) simulação técnica: as MESMAS conferências do importador (humana_disco2._conferir, sobrescrever=False) sobre as linhas
     AGUARDANDO REVISÃO, com a política "qualquer erro → nada é gravado" (o equivalente a não usar --parcial) e a mesma
     gravação do importador (tradfile.render). Diferenças assumidas: o estado das linhas não muda (continua AGUARDANDO
     REVISÃO) e o NT registra "ensaio técnico; aprovação humana NÃO registrada; procedência: …" em vez de "tradução
     humana". ST = rev1, como no importador.
Saída: evidencias/ensaio_A_simular.txt, evidencias/ensaio_B.json e o log.
"""
import csv
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
SB = ROOT / "build/fase11/raiz"
CENAS_SB = SB / "traducao/disco2/cenas"
F11 = Path(__file__).resolve().parents[1]
FONTE = F11 / "IMPORTACAO_SEGURA_2567.tsv"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    assert CENAS_SB.is_dir()
    env = dict(os.environ, OREIMO_CENAS_D2=str(CENAS_SB))
    antes = {p.name: sha(p) for p in sorted(CENAS_SB.glob("*.txt"))}
    # ---- A: importador oficial (da raiz isolada) em simulação
    r = subprocess.run([sys.executable, str(SB / "ferramentas/humana_disco2.py"), "importar", str(FONTE), "--simular"],
                       capture_output=True, text=True, env=env, cwd=SB)
    (F11 / "evidencias/ensaio_A_simular.txt").write_text(f"rc={r.returncode}\n{r.stdout}\n{r.stderr}", encoding="utf-8")
    print("A) importador --simular:", r.stdout.strip().splitlines()[0] if r.stdout.strip() else r.stderr[-300:])
    assert {p.name: sha(p) for p in CENAS_SB.glob("*.txt")} == antes, "a simulação alterou arquivos"

    # ---- B: simulação técnica com as conferências do importador
    os.environ["OREIMO_CENAS_D2"] = str(CENAS_SB)
    sys.path.insert(0, str(SB / "ferramentas"))
    import humana_disco2 as h   # noqa: E402  (a cópia da raiz isolada; CENAS = raiz isolada)
    import tradfile             # noqa: E402
    assert Path(h.__file__).resolve() == (SB / "ferramentas/humana_disco2.py").resolve()
    assert h.CENAS.resolve() == CENAS_SB.resolve() and h.ROOT.resolve() == SB.resolve()
    linhas = h._ler(FONTE)
    estados = sorted({x["estado"] for x in linhas})
    assert estados == ["AGUARDANDO REVISÃO"], estados
    por, erros, avisos = h._conferir(linhas, False)           # sobrescrever=False
    origem = {(x["cena"], int(x["idx"])): x["observacoes"].split(";")[0].replace("procedência: ", "") for x in linhas}
    gravadas = 0
    if not erros:                                              # sem --parcial: qualquer erro → nada gravado
        for cena, (s, ents, ok) in por.items():
            for e, rr in ok:
                if e.pt == rr["pt"].strip():
                    continue
                e.pt, e.st = rr["pt"].strip(), "rev1"
                e.nt = (e.nt + " | " if e.nt else "") + ("ensaio técnico Fase 11: importação simulada; aprovação humana NÃO "
                                                          f"registrada; procedência: {origem[(cena, e.idx)]}")
                gravadas += 1
            if ok:
                (h.CENAS / f"{cena}.txt").write_text(tradfile.render(s, ents), encoding="utf-8")
    depois = {p.name: sha(p) for p in sorted(CENAS_SB.glob("*.txt"))}
    res = dict(linhas=len(linhas), estados=estados, erros=[list(map(str, x)) for x in erros],
               avisos_de_caixa=len(avisos), avisos=[list(map(str, x)) for x in avisos], gravadas=gravadas,
               cenas_alteradas=sorted(k for k in antes if antes[k] != depois.get(k)), sobrescrever=False, parcial=False)
    (F11 / "evidencias/ensaio_B.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(F11 / "evidencias/ensaio_B_avisos_de_caixa.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["cena", "idx", "aviso"])
        w.writerows(avisos)
    print(f"B) linhas {len(linhas)}; erros {len(erros)}; avisos de caixa {len(avisos)}; gravadas {gravadas}; "
          f"cenas alteradas {len(res['cenas_alteradas'])}")
    sys.exit(0 if not erros else 1)


if __name__ == "__main__":
    main()
