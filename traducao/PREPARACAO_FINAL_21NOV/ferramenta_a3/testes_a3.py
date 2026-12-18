#!/usr/bin/env python3
"""Testes isolados da ferramenta A3 (sobrepor_manifesto.py). Nenhuma ISO é gravada; relatórios dos testes negativos vão para
uma pasta temporária (argumento 1). Cada caso tem de terminar no resultado esperado.
  build/venv/bin/python traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/testes_a3.py <pasta_temporaria>
"""
import csv, io, json, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent; ROOT = AQUI.parents[2]; PY = str(ROOT / "build/venv/bin/python")
sys.path.insert(0, str(AQUI))
import sobrepor_manifesto as S  # noqa: E402

TMP = Path(sys.argv[1]); TMP.mkdir(parents=True, exist_ok=True)
F14 = ROOT / "build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso"; ENT = ROOT / "entrega/Oreimo_Disco1_PTBR.iso"
res = []


def cli(nome, args, codigo, trecho):
    rel = TMP / nome
    p = subprocess.run([PY, str(AQUI / "sobrepor_manifesto.py"), *args, "--relatorio", str(rel)], capture_output=True, text=True)
    saida = p.stdout + p.stderr
    ok = p.returncode == codigo and trecho in saida
    res.append((nome, ok, f"código {p.returncode} (esperado {codigo}); trecho {'achado' if trecho in saida else 'AUSENTE'}: {trecho!r}"))


def interno(nome, manifesto_mod, sha_mod, trecho, disco="2", iso=F14, filtro="^CG30[23]A", hud=False):
    """roda montar() com um manifesto alterado em memória (cópia temporária)"""
    m = TMP / f"{nome}.tsv"; m.write_bytes(manifesto_mod)
    S.MANIFESTO, S.MANIFESTO_SHA256 = m, sha_mod(manifesto_mod)
    log, div = [], []
    try:
        sel = S.ler_manifesto(disco, filtro, False); S.montar(disco, str(iso), sel, hud, log, div)
    except S.Divergencia as e:
        div.append(str(e))
    finally:
        S.MANIFESTO, S.MANIFESTO_SHA256 = S.MANIFESTOS[S.PADRAO]
    ok = any(trecho in d for d in div)
    res.append((nome, ok, f"{len(div)} divergência(s); esperado trecho {trecho!r}: {'sim' if ok else 'NÃO'} — {div[:2]}"))


ORIG_SHA = S.MANIFESTO_SHA256
orig = S.MANIFESTO.read_bytes()
linhas = list(csv.DictReader(io.StringIO(orig.decode()), delimiter="\t")); campos = list(linhas[0])


def com(alterar):
    ls = [dict(r) for r in linhas]; alterar(ls)
    o = io.StringIO(); w = csv.DictWriter(o, fieldnames=campos, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(ls)
    return o.getvalue().encode()


def _md5_errado(ls):
    for r in ls:
        if r["recurso"] == "CG302A.gim":
            r["md5"] = "0" * 32


def _dup(ls):
    r = next(r for r in ls if r["recurso"] == "CG303A.gim"); ls.append({**r, "recurso": "CG303A.gim"})


def _caminho(ls):
    for r in ls:
        if r["recurso"] == "CG302A.gim":
            r["caminho_completo"] = r["caminho_completo"].replace("CG302A_pt", "CG303A_pt")


# 1. negativos pela linha de comando
cli("N1_disco_errado", ["--disco", "1", "--iso-base", str(F14), "--recursos", "^CG302A"], 2, "ISO-base é NPJH50569")
cli("N2_saida_em_entrega", ["--disco", "2", "--iso-base", str(F14), "--recursos", "^CG302A", "--aplicar", "--saida", str(ROOT / "entrega/X.iso")], 2, "saída proibida")
cli("N3_saida_existente", ["--disco", "2", "--iso-base", str(F14), "--recursos", "^CG302A", "--aplicar", "--saida", str(F14)], 2, "build/iso_teste/")
cli("N4_saida_existente_iso_teste", ["--disco", "2", "--iso-base", str(F14), "--recursos", "^CG302A", "--aplicar",
                                      "--saida", str(ROOT / "build/iso_teste/Oreimo_Disco2_PTBR_TESTE_04.iso")], 2, "já existe")
cli("N5_saida_fora_iso_teste", ["--disco", "2", "--iso-base", str(F14), "--recursos", "^CG302A", "--aplicar", "--saida", str(TMP / "x.iso")], 2, "build/iso_teste/")
cli("N6_pendente_sem_TESTE", ["--disco", "2", "--iso-base", str(F14), "--recursos", "^CG201C", "--incluir-pendentes", "--aplicar",
                               "--saida", str(ROOT / "build/iso_teste/nao_criar.iso")], 2, "TESTE no nome")
cli("N7_zano_sem_hud", ["--disco", "2", "--iso-base", str(F14), "--recursos", "^bd_zano"], 2, "exige --hud")
cli("N8_icon0_destino", ["--disco", "1", "--iso-base", str(ENT), "--recursos", "ICON0", "--manifesto", "21NOV"], 2, "DESTINO DIVERGENTE")
# 30/11: o CG201C foi APROVADO (22NOV_u) → o exemplo de "pendente fica fora" passou a ser o KIFK_0028TD;
# 30/11 (22NOV_v): KIFK_0028TD APROVADO → exemplo = image_main/ORN126 (decisão de posição do ORN126 ainda em aberto)
cli("N9_pendente_fica_fora", ["--disco", "2", "--iso-base", str(F14), "--recursos", "^image_main/ORN126"], 0, '"fora_por_estado": 1')
cli("N10_pic1_um_destino_21nov", ["--disco", "1", "--iso-base", str(ENT), "--recursos", "PIC1", "--incluir-pendentes", "--manifesto", "21NOV"], 2,
    "decidir se troca os dois")
# 2. negativos com manifesto alterado (cópia temporária)
interno("I1_manifesto_alterado", com(lambda ls: None) + b"\n", lambda b: ORIG_SHA, "manifesto com sha256")
interno("I2_md5_errado", com(_md5_errado), S.sha, "hash do candidato")
interno("I3_chave_duplicada", com(_dup), S.sha, "ambíguo")
interno("I4_caminho_trocado", com(_caminho), S.sha, "não corresponde")


def _irma_diferente(ls):
    for r in ls:
        if r["disco"] == "2" and r["recurso"] == "ISO:PSP_GAME/INSDIR/PIC1.PNG":
            r["md5"] = "0" * 32


ORIG = S.MANIFESTO.read_bytes()
S_incl = S.ler_manifesto
S.ler_manifesto = lambda d, f, inc: S_incl(d, f, True)          # I5 precisa das linhas pendentes do PIC1
interno("I5_pic1_irma_incoerente", com(_irma_diferente), S.sha, "destino-irmão", filtro="PIC1")
S.ler_manifesto = S_incl
# 2b. first.dat: PNG inteiros (22/11) — negativos com o manifesto c alterado
def _linha(ls, d, rec):
    return next(r for r in ls if r["disco"] == d and r["recurso"] == rec)


def _troca_icon0_icon1(ls):           # destinos trocados: save/ICON1 recebe o ícone de SALVAMENTO
    a, b = _linha(ls, "1", "first.dat:save/ICON0.PNG"), _linha(ls, "1", "first.dat:save/ICON1.PNG")
    for c in ("candidata_escolhida", "caminho_completo", "md5", "sha256"):
        a[c], b[c] = b[c], a[c]


def _dup_first(ls):
    ls.append(dict(_linha(ls, "1", "first.dat:save/ICON0.PNG")))


def _inexistente(ls):
    _linha(ls, "1", "first.dat:save/ICON0.PNG")["recurso"] = "first.dat:save/ICON9.PNG"


def _mesmo_candidato(ls):             # save/ICON0 recebe o mesmo arquivo do save/ICON1 (JP diferentes)
    a, b = _linha(ls, "1", "first.dat:save/ICON0.PNG"), _linha(ls, "1", "first.dat:save/ICON1.PNG")
    for c in ("candidata_escolhida", "caminho_completo", "md5", "sha256"):
        a[c] = b[c]


def _sem_irma_first(ls):              # INSDIR/ICON0 aprovado sem a linha do save/ICON1 (mesmo PNG JP)
    ls.remove(_linha(ls, "1", "first.dat:save/ICON1.PNG"))


def _dim_errada(ls):                  # PIC1 (480×272) como candidato do save/ICON0 (144×80)
    a, b = _linha(ls, "1", "first.dat:save/ICON0.PNG"), _linha(ls, "1", "ISO:PSP_GAME/PIC1.PNG")
    for c in ("candidata_escolhida", "caminho_completo", "md5", "sha256"):
        a[c] = b[c]
    a["observacao"] += " (teste)"


interno("N11_first_icon0_icon1_trocados", com(_troca_icon0_icon1), S.sha, "destino-irmão", disco="1", iso=ENT, filtro="ICON")
interno("N12_first_duplicado", com(_dup_first), S.sha, "ambíguo", disco="1", iso=ENT, filtro="ICON")
interno("N13_first_inexistente", com(_inexistente), S.sha, "caminho exato", disco="1", iso=ENT, filtro="ICON")
interno("N14_first_mesmo_candidato", com(_mesmo_candidato), S.sha, "mesmo candidato", disco="1", iso=ENT, filtro="ICON")
interno("N15_first_sem_irma", com(_sem_irma_first), S.sha, "sem linha no manifesto", disco="1", iso=ENT, filtro="ICON")
interno("N16_first_dimensoes", com(_dim_errada), S.sha, "dimensões", disco="1", iso=ENT, filtro="save/ICON0")


def _save_pic1_diferente(ls):          # save/PIC1 com candidata diferente da dos outros 2 destinos do PIC1 (JP idênticos)
    r = _linha(ls, "1", "first.dat:save/PIC1.PNG"); o = _linha(ls, "1", "ISO:PSP_GAME/INSDIR/ICON0.PNG")
    for c in ("candidata_escolhida", "caminho_completo", "md5", "sha256"):
        r[c] = o[c]


interno("N17_save_pic1_candidata_diferente", com(_save_pic1_diferente), S.sha, "destino-irmão", disco="1", iso=ENT, filtro="PIC1")
# 3. positivos
cli("P1_CG30x_D2", ["--disco", "2", "--iso-base", str(F14), "--recursos", "^CG3(0[1-9]|1[01])A"], 0, '"resultado": "OK"')
cli("P2_hud_D1", ["--disco", "1", "--iso-base", str(ENT), "--recursos", "^$NADA", "--hud"], 0, '"resultado": "OK"')
cli("P3_D1_aprovados_22nov", ["--disco", "1", "--iso-base", str(ENT), "--hud"], 0, '"resultado": "OK"')
cli("N18_irmao_fora_do_filtro", ["--disco", "1", "--iso-base", str(ENT), "--recursos", "ICON0"], 2, "fora do filtro")   # (era P4; com o manifesto c, ICON0 sozinho separa INSDIR/ICON0 de save/ICON1)
cli("P6_CG201A_D1_8_destinos", ["--disco", "1", "--iso-base", str(ENT), "--recursos", "^CG201A"], 0, '"entradas_resdat": 8')
cli("P7_icones_selos_first_D1", ["--disco", "1", "--iso-base", str(ENT), "--recursos", "ICON|sg_title_disc"], 0, '"entradas_first": 2')
cli("P8_icones_selos_first_D2", ["--disco", "2", "--iso-base", str(F14), "--recursos", "ICON|sg_title_disc"], 0, '"entradas_first": 2')
cli("P9_pic1_tres_destinos_D1", ["--disco", "1", "--iso-base", str(ENT), "--recursos", "PIC1"], 0, '"entradas_first": 1')
cli("P10_pic1_tres_destinos_D2", ["--disco", "2", "--iso-base", str(F14), "--recursos", "PIC1"], 0, '"entradas_first": 1')
cli("P5_pic1_dois_destinos_D2", ["--disco", "2", "--iso-base", str(F14), "--recursos", "PIC1", "--incluir-pendentes"], 0, '"resultado": "OK"')

ok = sum(r[1] for r in res)
for n, b, d in res:
    print(("OK   " if b else "FALHA"), n, "—", d)
print(f"{ok}/{len(res)}")
(TMP / "resultado_testes.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
sys.exit(0 if ok == len(res) else 1)
