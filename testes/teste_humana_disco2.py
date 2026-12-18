#!/usr/bin/env python3
"""Regressão do fluxo de tradução humana do Disco 2 (ferramentas/humana_disco2.py), sobre uma CÓPIA das cenas e, para
exportar/revisao/reservadas/integrar, sobre uma CÓPIA ISOLADA do projeto (ferramentas + traducao) em pasta temporária.

Não altera traducao/disco2/cenas nem revisao_humana. Uso: python3 testes/teste_humana_disco2.py
"""
import csv
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = [sys.executable, str(ROOT / "ferramentas" / "humana_disco2.py")]
REV = ROOT / "traducao" / "disco2" / "revisao_humana"


def rodar(args, env):
    r = subprocess.run(TOOL + args, capture_output=True, text=True, env=env)
    return r.returncode, r.stdout + r.stderr


def tsv(path, rows, campos):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE,
                           quotechar=None, escapechar=None)
        w.writeheader()
        w.writerows(rows)


def main():
    falhas, n = [], 0

    def ok(cond, nome):
        nonlocal n
        n += 1
        print(("OK   " if cond else "FALHA"), nome)
        if not cond:
            falhas.append(nome)

    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        shutil.copytree(ROOT / "traducao" / "disco2" / "cenas", d / "cenas")
        env = dict(os.environ, OREIMO_CENAS_D2=str(d / "cenas"))
        # O Disco 2 não tem mais unidade "PENDENTE DE TRADUÇÃO" (tudo traduzido ou reservado): o teste esvazia, só na
        # CÓPIA das cenas, 3 PT do Claude sem códigos (mesma cena) e 1 com códigos, e monta as linhas como a revisão.
        sys.path.insert(0, str(ROOT / "ferramentas"))
        import construir  # noqa: E402
        import humana_disco2 as h  # noqa: E402
        import tradfile  # noqa: E402
        nomes, reserv, campos = construir.load_names(disco="2"), h._reservadas(), h.CAMPOS

        def livres(f, com_codigo):
            _, E = tradfile.parse(f)
            return [i for i, e in enumerate(E) if e.pt and "Claude" in (e.nt or "") and (f.stem, e.idx) not in reserv
                    and bool("｛" in e.jp) == com_codigo and (com_codigo or not h.codigos(e.jp))]

        def esvaziar(f, posicoes):
            cab, E = tradfile.parse(f)
            for i in posicoes:
                E[i].pt = ""
            f.write_text(tradfile.render(cab, E), encoding="utf-8")
            return [h.linha(f.stem, E, i, nomes, reserv) for i in posicoes]

        alvo = next(f for f in sorted((d / "cenas").glob("*.txt")) if len(livres(f, False)) >= 3)
        base = [dict(r, pt=f"Texto de teste {i}.") for i, r in enumerate(esvaziar(alvo, livres(alvo, False)[:3]))]
        f_cod = next(f for f in sorted((d / "cenas").glob("*.txt")) if f != alvo and livres(f, True))
        cod = esvaziar(f_cod, livres(f_cod, True)[:1])[0]
        antes = alvo.read_bytes()
        # 1) linhas boas
        boas = [dict(r, estado="APROVADA") for r in base]
        tsv(d / "boas.tsv", boas, campos)
        rc, out = rodar(["validar", str(d / "boas.tsv")], env)
        ok(rc == 0 and "erros: 0" in out, "validar: 3 aprovadas sem erro")
        rc, out = rodar(["importar", str(d / "boas.tsv"), "--simular"], env)
        ok(rc == 0 and alvo.read_bytes() == antes, "importar --simular não grava")
        # 2) linhas ruins: nada é gravado
        ruins = [dict(boas[0], jp=boas[0]["jp"] + "X"), dict(boas[1], pt="「" + boas[1]["pt"] + "」"),
                 dict(boas[2], pt=""), dict(boas[0], idx="99999"),
                 dict(cod, estado="APROVADA", pt="texto sem o código")]
        tsv(d / "ruins.tsv", ruins, campos)
        rc, out = rodar(["importar", str(d / "ruins.tsv")], env)
        ok(rc == 1 and alvo.read_bytes() == antes, "importar com erros não grava nada")
        for msg in ("JP diferente", "「」", "pt vazio", "unidade inexistente", "códigos do JP"):
            ok(msg in out, f"erro detectado: {msg}")
        # 3) linha PENDENTE/AGUARDANDO não entra
        tsv(d / "nao_aprov.tsv", [dict(r, estado="AGUARDANDO REVISÃO") for r in base], campos)
        rc, out = rodar(["importar", str(d / "nao_aprov.tsv")], env)
        ok(alvo.read_bytes() == antes and "APROVADAS: 0" in out, "AGUARDANDO REVISÃO não é importada")
        # 4) importação real, idempotência e proteção contra sobrescrita
        rc, out = rodar(["importar", str(d / "boas.tsv")], env)
        texto = alvo.read_text(encoding="utf-8")
        ok(rc == 0 and all(f"PT: {r['pt']}" in texto for r in boas), "importar grava as 3 aprovadas")
        rc, out = rodar(["importar", str(d / "boas.tsv")], env)
        ok(rc == 0 and "prontas: 0" in out, "reimportar é idempotente")
        outra = [dict(boas[0], pt=boas[0]["pt"] + " (outra)")]
        tsv(d / "outra.tsv", outra, campos)
        rc, out = rodar(["importar", str(d / "outra.tsv")], env)
        ok(rc == 1 and "já tem PT" in out, "não sobrescreve PT existente sem --sobrescrever")
    # reservadas.tsv: formato enriquecido (só leitura do arquivo real; formato antigo testado em arquivo temporário)
    sys.path.insert(0, str(ROOT / "ferramentas"))
    import humana_disco2 as h  # noqa: E402
    linhas = h._ler_reservadas()
    ok(bool(linhas) and list(linhas[0].keys()) == h.CAMPOS_RES and "motivo" not in h.CAMPOS_RES,
       "reservadas.tsv tem as 9 colunas CAMPOS_RES (sem `motivo`, retirada pelo Mike em 06/11)")
    ok(all(r["jp"] and r["falante"] and r["ouvinte"] and r["en"] and r["es"] and r["contexto"]
           for r in linhas), "toda reservada tem JP, EN, ES, FALANTE, OUVINTE e CONTEXTO preenchidos")
    brutas = [ln.split("\t")[:2] for ln in h.RESERVADAS.read_text(encoding="utf-8").splitlines()[1:]]
    res = h._reservadas()
    ok(len(res) == len(linhas) == len(brutas) and list(res) == [(c, int(i)) for c, i in brutas],
       f"_reservadas(): {len(res)} chaves (cena, idx) = as do arquivo, na mesma ordem, sem exigir `motivo`")
    hist = h._motivos_historicos()
    ok(all(res[k] == hist.get(k, "") for k in res), "sem a coluna, o motivo vem só do registro histórico de pendentes.tsv"
       f" ({sum(bool(v) for v in res.values())} com motivo; nada inventado)")
    ok(all(("MASCULINO" in r["falante"] or "FEMININO" in r["falante"] or "NÃO DETERMINADO" in r["falante"]
            or r["falante"].startswith(h.NSA)) for r in linhas), "FALANTE com gênero (ou NÃO DETERMINADO/NÃO SE APLICA)")
    with tempfile.TemporaryDirectory() as d2:
        # formato de 10 colunas (com motivo) e o atual gravado por planilha (aspas de CSV): ambos legíveis
        dez = Path(d2) / "dez.tsv"
        dez.write_text("\t".join(h.CAMPOS_RES_ANTIGO) + "\n_X\t2\tm2\tfala\tf\to\tj\te\ts\tc\n", encoding="utf-8")
        plan = Path(d2) / "plan.tsv"
        plan.write_text("\t".join(h.CAMPOS_RES) + '\n_X\t3\tfala\tf\to\t"a ""b"""\te\ts\tc\n', encoding="utf-8")
        orig = h.RESERVADAS
        try:
            h.RESERVADAS = dez
            ok(h._reservadas() == {("_X", 2): "m2"}, "lê o formato de 10 colunas (com motivo)")
            h.RESERVADAS = plan
            ok(h._ler_reservadas()[0]["jp"] == 'a "b"' and list(h._reservadas()) == [("_X", 3)],
               "lê o formato atual salvo por planilha (aspas de CSV decodificadas, chave preservada)")
        finally:
            h.RESERVADAS = orig
        antigo = Path(d2) / "reservadas.tsv"
        antigo.write_text('cena\tidx\tmotivo\n_X\t1\t"motivo com ""aspas"""\n', encoding="utf-8")
        orig, h.RESERVADAS = h.RESERVADAS, antigo
        try:
            ok(h._reservadas() == {("_X", 1): 'motivo com "aspas"'}, "lê o formato antigo de reservadas.tsv")
        finally:
            h.RESERVADAS = orig
    # exportar / revisao / reservadas / integrar: numa CÓPIA ISOLADA do projeto (ferramentas + traducao + GLOSSARIO);
    # a ferramenta copiada usa a cópia como ROOT, então nada do projeto real é gravado
    import hashlib
    H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
    oficiais = sorted((ROOT / "traducao" / "disco2").rglob("*.tsv")) + sorted((ROOT / "traducao" / "disco2" / "cenas").glob("*.txt"))
    h_of = {str(x): H(x) for x in oficiais}
    with tempfile.TemporaryDirectory() as d3:
        P = Path(d3)
        for x in ("ferramentas", "traducao"):
            shutil.copytree(ROOT / x, P / x, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy(ROOT / "GLOSSARIO.md", P / "GLOSSARIO.md")
        D2 = P / "traducao" / "disco2"
        env3 = {k: v for k, v in os.environ.items() if k != "OREIMO_CENAS_D2"}

        def ferr(args):
            r = subprocess.run([sys.executable, str(P / "ferramentas" / "humana_disco2.py")] + args, capture_output=True,
                               text=True, env=env3, cwd=P)
            return r.returncode, r.stdout + r.stderr
        # pendentes.tsv e revisao_humana podem ter sido editados à mão (ex.: 07/11 17:54, motivos reescritos e salvos por
        # planilha com aspas de CSV): o que se exige é que a regeneração preserve chaves, ordem, estado, PT, JP, códigos
        # e o motivo histórico de cada reserva — não os bytes dos campos que o exportar recalcula das cenas
        INV = ("cena", "idx", "tipo", "jp", "codigos", "pt", "estado")
        mot_of = h._motivos_historicos()

        def motivo_de(r):
            return next((o.split(": ", 1)[1] for o in (r.get("observacoes") or "").split("; ")
                         if o.startswith(h.PREFIXO_MOTIVO + ": ")), "")
        pend_of = h._ler(ROOT / "traducao" / "disco2" / "humana" / "pendentes.tsv")
        rc, out = ferr(["exportar"])
        pend_n = h._ler(D2 / "humana" / "pendentes.tsv")
        ok(rc == 0 and len(pend_n) == len(pend_of) and
           all(x[c] == y[c] for x, y in zip(pend_n, pend_of) for c in INV) and
           all(motivo_de(x) == mot_of[(x["cena"], int(x["idx"]))] for x in pend_n),
           "exportar (cópia isolada): mesmas chaves/ordem/estado/PT/JP/códigos; motivo histórico de cada reserva preservado")
        rc, out = ferr(["revisao", "--todas"])
        rev_ok = rc == 0 and sorted(x.name for x in (D2 / "revisao_humana").glob("*.tsv")) == \
            sorted(x.name for x in REV.glob("*.tsv"))
        for x in sorted(REV.glob("*.tsv")):
            a_, b_ = h._ler(x), h._ler(D2 / "revisao_humana" / x.name) if rev_ok else []
            rev_ok = rev_ok and len(a_) == len(b_) and all(u[c] == v[c] for u, v in zip(a_, b_) for c in INV) and \
                all(motivo_de(v) == mot_of.get((v["cena"], int(v["idx"])), motivo_de(v)) for v in b_)
        ok(rev_ok, "revisao --todas (cópia isolada): mesmas planilhas, chaves, estado, PT, JP e códigos; motivo = histórico")
        rc, out = ferr(["validar", "todas"])
        ok(rc == 0 and "erros: 1" not in out, "validar todas (cópia isolada): sem erro")
        res_antes = (D2 / "humana" / "reservadas.tsv").read_text(encoding="utf-8").splitlines()
        rc, out = ferr(["reservadas"])
        res_dep = (D2 / "humana" / "reservadas.tsv").read_text(encoding="utf-8").splitlines()
        ok(rc == 0 and res_dep[0].split("\t") == h.CAMPOS_RES and len(res_dep) == len(res_antes) and
           [x.split("\t")[:2] for x in res_dep] == [x.split("\t")[:2] for x in res_antes],
           "reservadas (cópia isolada): mesmas chaves e linhas, 9 colunas, `motivo` não recriada")
        # integrar: esvazia, só na cópia, 2 PT do Claude (sem códigos, não reservados) de uma cena
        reserv3 = h._reservadas()
        alvo3 = alvo3_pos = None
        for fc in sorted((D2 / "cenas").glob("*.txt")):
            _, E = tradfile.parse(fc)
            pos = [i for i, e in enumerate(E) if e.pt and "Claude" in (e.nt or "") and (fc.stem, e.idx) not in reserv3
                   and e.type == 100 and not h.codigos(e.jp) and len(e.pt) < 60]
            if len(pos) >= 2:
                alvo3, alvo3_pos = fc, pos[:2]
                break
        cab3, E3 = tradfile.parse(alvo3)
        i1, i2 = (E3[i].idx for i in alvo3_pos)
        for i in alvo3_pos:
            E3[i].pt = ""
        alvo3.write_text(tradfile.render(cab3, E3), encoding="utf-8")
        cena3 = alvo3.stem
        reservada = next(iter(reserv3))
        lote = P / "lote_teste.py"
        lote.write_text(f"T = {{{cena3!r}: {{'pt': {{{i1}: 'Texto de teste um.'}}}}}}\n", encoding="utf-8")
        antes3 = alvo3.read_bytes()
        rc, out = ferr(["integrar", str(lote), "--simular"])
        ok(rc == 0 and alvo3.read_bytes() == antes3 and "integradas: 0" in out, "integrar --simular (cópia isolada): não grava")
        ruim = P / "lote_ruim.py"
        ruim.write_text(f"T = {{{reservada[0]!r}: {{'pt': {{{reservada[1]}: 'Texto.'}}}}}}\n", encoding="utf-8")
        h_r = H(D2 / "cenas" / f"{reservada[0]}.txt")
        rc, out = ferr(["integrar", str(ruim)])
        ok(rc == 1 and "unidade reservada" in out and H(D2 / "cenas" / f"{reservada[0]}.txt") == h_r,
           "integrar (cópia isolada): recusa PT em unidade reservada e não grava nada")
        rc, out = ferr(["integrar", str(lote)])
        _, E4 = tradfile.parse(alvo3)
        e1 = next(e for e in E4 if e.idx == i1)
        ok(rc == 0 and e1.pt == "Texto de teste um." and e1.st == "rev1" and h.MARCA_CLAUDE in e1.nt,
           "integrar (cópia isolada): grava PT, ST rev1 e a marca do Claude")
        com_res = P / "lote_res.py"
        com_res.write_text(f"T = {{}}\nRESERVADAS = {{{cena3!r}: {{{i2}: 'motivo só no lote'}}}}\n", encoding="utf-8")
        rc, out = ferr(["integrar", str(com_res)])
        r5 = (D2 / "humana" / "reservadas.tsv").read_text(encoding="utf-8").splitlines()
        nova = [x for x in r5 if x.split("\t")[:2] == [cena3, str(i2)]]
        ok(rc == 0 and r5[0].split("\t") == h.CAMPOS_RES and len(r5) == len(res_dep) + 1 and len(nova) == 1 and
           "motivo só no lote" not in "\n".join(r5),
           "integrar com RESERVADAS (cópia isolada): reserva nova por (cena, idx), 9 colunas, sem recriar `motivo`")
    ok({str(x): H(x) for x in oficiais} == h_of, f"{len(h_of)} arquivos oficiais do Disco 2 (cenas e TSV) intactos")
    print(f"{n - len(falhas)}/{n} verificações OK")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
