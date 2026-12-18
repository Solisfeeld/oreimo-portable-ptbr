#!/usr/bin/env python3
"""T-8 (17/12/2026) — registra e protege a v4 APROVADA DEFINITIVAMENTE (AG/PROMPT_MIKE_17DEZ_T8_APROVACAO_DEFINITIVA_V4.md).
Cria AG/T8_APROVADO_V4_17DEZ/ (cópias; nada oficial é alterado) e deixa tudo somente leitura:
* envpsp aprovados: envpsp_D{1,2}_T8_v4.tsv e o envpsp.dat que eles geram (extraído das ISOs de teste v4);
* EBOOT do D1: EBOOT_D1_PATCH_T8.json (faixas de bytes que o patch muda, bytes da entrega e bytes aprovados) + eboot_dicas_titulo.py;
* ALTERACOES_LINGUISTICAS_58_APROVADAS.tsv (44 da v3 + 14 da v4, texto final);
* DIAGRAMACAO_FINAL_V4.tsv (285 strings: linhas, larguras, linhas do título) + LAYOUT_DICAS.json (números do envpsp, iguais aos oficiais);
* TOKENS_DICAS.tsv (os 285 tokens), scripts e entradas para reproduzir, JSONs das ISOs v4, SHA256SUMS.txt.
O teste de regressão `testes/teste_t8_dicas_aprovado.py` lê esta pasta."""
import csv, hashlib, json, os, shutil, stat, struct, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ferramentas")); sys.path.insert(0, str(Path(__file__).resolve().parent))
import isofs, envpsp  # noqa: E402
import t8_dicas_layout_17dez as L  # noqa: E402
csv.field_size_limit(sys.maxsize)
AG = ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ"
T8C, T8R, T8V4 = AG / "T8_CORRECAO_COMPLETA_17DEZ", AG / "T8_REVISAO_LINGUISTICA_17DEZ", AG / "T8_REFINAMENTO_V4_17DEZ"
OUT = AG / "T8_APROVADO_V4_17DEZ"
ISO = {d: ROOT / f"build/iso_teste/Oreimo_D{d}_TESTE_T8_DICAS_17dez_v4.iso" for d in (1, 2)}
MD5 = {1: "9fdcd9546292bf20a04660a844b5b873", 2: "01c879fa2bc40f6a347a9825dcaffec0"}
LAY = {1: 2799, 2: 2854}


def unq(s):
    return s[1:-1].replace('""', '"') if len(s) >= 2 and s[0] == s[-1] == '"' else s


def tab(p):
    return list(csv.DictReader(open(p, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))


def main():
    assert not OUT.exists(), "pasta já existe (protegida): não sobrescrever"
    OUT.mkdir()
    for d in (1, 2):                                   # JSON da ISO = md5 conferido no build; aqui só confere o registro
        j = json.load(open(T8C / f"ISO_TESTE_D{d}_v4.json"))
        assert j["md5_saida"] == MD5[d]
        shutil.copy2(T8C / f"ISO_TESTE_D{d}_v4.json", OUT)
        shutil.copy2(T8V4 / f"envpsp_D{d}_T8_v4.tsv", OUT)
        dat = isofs.read_file(ISO[d], "/PSP_GAME/USRDIR/envpsp.dat")
        assert hashlib.sha256(dat).hexdigest() == j["trocados"]["/PSP_GAME/USRDIR/envpsp.dat"]["sha256_teste"]
        (OUT / f"envpsp_D{d}_T8_v4.dat").write_bytes(dat)
    # EBOOT do D1: faixas de bytes do patch (palavra do jal em 0x6b9f8 e código em 0x21b150), entrega × aprovado
    E = "/PSP_GAME/SYSDIR/EBOOT.BIN"
    a, b = isofs.read_file(ROOT / "entrega/Oreimo_Disco1_PTBR.iso", E), isofs.read_file(ISO[1], E)
    fx = [(0x6bab8, 0x6babc), (0x21b210, 0x21b34c)]
    assert all(a[i] == b[i] for i in range(len(a)) if not any(x <= i < y for x, y in fx)) and len(a) == len(b)
    json.dump({"base": "entrega/Oreimo_Disco1_PTBR.iso (md5 1ea0b2ba)", "sha256_base": hashlib.sha256(a).hexdigest(),
               "sha256_aprovado": hashlib.sha256(b).hexdigest(), "tamanho": len(b),
               "nota": "fora destas faixas o EBOOT aprovado é idêntico ao da entrega; gerado por eboot_dicas_titulo.aplicar()",
               "faixas": [{"inicio": hex(x), "fim": hex(y), "entrega": a[x:y].hex(), "aprovado": b[x:y].hex()} for x, y in fx]},
              open(OUT / "EBOOT_D1_PATCH_T8.json", "w"), indent=1)
    # 285 tokens, diagramação final e layout
    mat = json.load(open(T8R / "MATERIAL_REVISAO.json", encoding="utf-8"))
    diag = {(int(r["disco"]), r["token_pagina"]): r["linhas_titulo"] for r in
            csv.DictReader(open(T8C / "DIAGRAMACAO_DICAS_D1_D2.tsv", encoding="utf-8"), delimiter="\t")}
    env = {d: {r["token"]: r["pt"] for r in csv.DictReader(open(OUT / f"envpsp_D{d}_T8_v4.tsv", encoding="utf-8"), delimiter="\t")}
           for d in (1, 2)}
    lay = {}
    with open(OUT / "TOKENS_DICAS.tsv", "w", encoding="utf-8", newline="") as f1, \
            open(OUT / "DIAGRAMACAO_FINAL_V4.tsv", "w", encoding="utf-8", newline="") as f2:
        w1, w2 = csv.writer(f1, delimiter="\t", lineterminator="\n"), csv.writer(f2, delimiter="\t", lineterminator="\n")
        w1.writerow(["disco", "no", "token", "tipo", "pagina"])
        w2.writerow(["disco", "no", "token", "tipo", "pagina", "linhas_titulo", "n_linhas", "larguras_u", "cabe_no_padrao", "texto"])
        for e in mat:
            d = e["disco"]
            w1.writerow([d, e["no"], e["token"], "titulo", ""])
            t = env[d][str(e["token"])].replace("\\n", "\n")
            w2.writerow([d, e["no"], e["token"], "titulo", "", 2 if "\n" in t else 1, 1, L.E4.W(t.replace("\n", " ")), "", t])
            for k, p in enumerate(e["paginas"], 1):
                w1.writerow([d, e["no"], p["token"], "pagina", k])
                ls = env[d][str(p["token"])].split("_")
                lims = L.LIM_2L if diag[(d, str(p["token"]))] == "2" else L.LIM_1L
                ok = L.cabe(ls, lims)
                assert ok, (d, p["token"])
                w2.writerow([d, e["no"], p["token"], "pagina", k, diag[(d, str(p["token"]))], len(ls), " ".join(str(L.E4.W(x)) for x in ls),
                             "sim", "_".join(ls)])
        for d in (1, 2):
            t = envpsp.tokenize((OUT / f"envpsp_D{d}_T8_v4.dat").read_bytes())[1]
            f = lambda v: round(struct.unpack("<f", struct.pack("<I", v))[0], 4)
            i = LAY[d]
            lay[d] = {"tokens": [i, i + 11], "figura_x_y_l_a": [t[i][1], t[i + 1][1], t[i + 2][1], t[i + 3][1]],
                      "titulo_x_y_escala": [t[i + 4][1], t[i + 5][1], f(t[i + 6][1])],
                      "descricao_x_y_escala": [t[i + 9][1], t[i + 10][1], f(t[i + 11][1])]}
    lay["nota"] = ("números do envpsp (iguais aos oficiais; o T-8 não muda números). Título em 2 linhas: patch do EBOOT do D1 (passo 28 px; "
                   "descrição em y 108). Descrição: 24 px por linha. Limites: título de 1 linha → 4×360 + 3×580 u; 2 linhas → 3×360 + 3×580.")
    json.dump(lay, open(OUT / "LAYOUT_DICAS.json", "w"), indent=1, ensure_ascii=False)
    # 58 alterações aprovadas (texto final)
    r3, r4 = tab(T8R / "REVISAO_LINGUISTICA_17DEZ.tsv"), {(r["disco"], r["token"]): r for r in tab(T8V4 / "REFINAMENTO_V4_17DEZ.tsv")}
    with open(OUT / "ALTERACOES_LINGUISTICAS_58_APROVADAS.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["disco", "no", "token", "tipo", "jp", "pt_v2", "pt_aprovado", "versao", "justificativa"])
        for r in r3:
            v4 = r4.get((r["disco"], r["token"]))
            fin = unq(v4["pt_v4"]) if v4 else unq(r["pt_v3"])
            assert env[int(r["disco"])][r["token"]] == fin, r["token"]
            w.writerow([r["disco"], r["no"], r["token"], r["tipo"], r["jp"], unq(r["pt_v2"]), fin, "v4" if v4 else "v3",
                        unq(v4["justificativa"]) if v4 else unq(r["justificativa"])])
    assert len(r3) == 58 and len(r4) == 14
    # scripts e entradas (reprodução)
    for p in ["ferramentas/eboot_dicas_titulo.py", "traducao/AUDITORIA_GLOBAL_06DEZ/scripts/t8_dicas_layout_17dez.py",
              "traducao/AUDITORIA_GLOBAL_06DEZ/scripts/t8_iso_teste_17dez.py", "traducao/AUDITORIA_GLOBAL_06DEZ/scripts/t8_revisao_linguistica_17dez.py",
              "traducao/AUDITORIA_GLOBAL_06DEZ/scripts/t8_refinamento_v4_17dez.py", "traducao/AUDITORIA_GLOBAL_06DEZ/T8_REFINAMENTO_V4_17DEZ/textos_v4.py",
              "traducao/AUDITORIA_GLOBAL_06DEZ/T8_REVISAO_LINGUISTICA_17DEZ/REVISOES_17DEZ.tsv",
              "traducao/AUDITORIA_GLOBAL_06DEZ/T8_CORRECAO_COMPLETA_17DEZ/DIAGRAMACAO_DICAS_D1_D2.tsv", "testes/teste_t8_dicas_aprovado.py"]:
        (OUT / "reproducao").mkdir(exist_ok=True)
        shutil.copy2(ROOT / p, OUT / "reproducao" / Path(p).name)
    print(json.dumps({"layout": lay}, ensure_ascii=False)[:600])


if __name__ == "__main__":
    main()
