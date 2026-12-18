#!/usr/bin/env python3
"""Regressão da ÁREA SEGURA da caixa de diálogo (AG19, 07/12/2026, pedido do Mike).

Nenhuma linha de fala (tipos 100 e 104) pode passar de construir.MAX_UMA_LINHA (484 unidades da fonte ≈ x 427 px, antes da
1ª estrelinha da caixa). No EBOOT PT a quebra automática do motor está desligada (eboot_pt.py), e o quebra.Layout não parte
uma palavra maior que a linha: sem esta verificação, uma palavra alongada ("Drooo…ga～×14") sai cortada na borda da tela.
O teste_quebra.py só audita o Disco 1 e o tipo 100 — por isso as 3 do D2 passaram despercebidas.

Verifica:
  1. testes negativos controlados: o verificador TEM de acusar as 3 versões anteriores do AG19 (backup), uma palavra
     sintética longa e um OBJ sintético com linha larga; e não acusar as 3 versões corrigidas;
  2. todas as unidades com PT dos arquivos de cena do D1 e do D2, montadas pelo mesmo layout do construtor;
  3. (opcional) --iso ISO [--iso ISO2 ...]: as falas DENTRO do RES.DAT de uma ISO construída (linhas separadas por ＿,
     nome do locutor fora da conta, como no construtor) — é a verificação de "futuras construções".

Uso: python3 testes/teste_area_segura_caixas.py [--iso build/iso_teste/X.iso ...]
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir as C  # noqa: E402
import tradfile  # noqa: E402
import oreimo_script as osc  # noqa: E402

LIMITE = C.MAX_UMA_LINHA
# exceções REGISTRADAS (texto exato da linha): aparecem como AVISO, não como OK; qualquer outra linha larga reprova.
# Só entram aqui com motivo e ocorrência; uma exceção que deixar de ocorrer é listada para ser retirada.
EXC_ARQ = ROOT / "testes/area_segura_excecoes.tsv"
EXC = {}
for _ln in EXC_ARQ.read_text(encoding="utf-8").splitlines()[1:]:
    if _ln.strip():
        _d, _c, _t, _m, _o = _ln.split("\t")
        EXC[(_d, _c.lstrip("_"), _t)] = f"{_o}: {_m}"
USADAS = set()
avisos = 0
BK_AG19 = ROOT / "traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/AG19_QUEBRAS_OFICIAL_07DEZ"
AG19 = [("_KIFK_0015A", 108), ("_BKIR_0018A", 111), ("_FAYA_0006G", 73)]
ok = falhas = 0


def excecao(disco, cena, linha):
    global avisos
    k = (disco, cena.lstrip("_"), linha)
    if k in EXC:
        USADAS.add(k); avisos += 1
        print(f"[AVISO] exceção registrada — D{disco} {cena}: {linha[:60]} ({EXC[k][:70]})")
        return True
    return False


def check(cond, msg):
    global ok, falhas
    if cond:
        ok += 1
    else:
        falhas += 1
        print("[FALHA]", msg)


def largas_texto(pt: str, sp: bool):
    """linhas acima do limite na montagem do construtor."""
    return [(C.width(l, sp), l) for cx in C.layout(pt, sp) for l in cx if C.width(l, sp) > LIMITE]


def largas_obj(obj: bytes):
    """linhas acima do limite num OBJ já construído."""
    out = []
    for i, b in enumerate(osc.parse_obj(obj).blocks):
        if b.type not in (100, 104):
            continue
        spk, body = osc.split_speaker(b.text)
        for l in body.split(C.LINE_BREAK):
            w = C.width(l, spk is not None)
            if w > LIMITE:
                out.append((i, w, l))
    return out


def entradas(cena_txt: Path):
    return {e.idx: e for e in tradfile.parse(cena_txt)[1]}


# 1. testes negativos controlados -----------------------------------------------------------------------------------------
for cena, idx in AG19:
    ant = BK_AG19 / f"{cena}.txt"
    if ant.exists():
        e = entradas(ant)[idx]
        check(largas_texto(e.pt, bool(e.speaker_jp)), f"NEGATIVO: a versão anterior de {cena} @{idx} não foi acusada")
    else:
        check(False, f"backup do AG19 ausente: {ant}")
    e = entradas(ROOT / f"traducao/disco2/cenas/{cena}.txt")[idx]
    check(not largas_texto(e.pt, bool(e.speaker_jp)), f"{cena} @{idx}: a versão corrigida ainda passa da área segura")
check(largas_texto("Isso é " + "Nãããão" + "o" * 60 + "!", True), "NEGATIVO: palavra sintética de 66 caracteres não acusada")
check(not largas_texto("Isso é uma fala comum, que o layout quebra normalmente em várias linhas sem nenhum problema de largura "
                       "porque todas as palavras são curtas.", True), "fala comum acusada (falso positivo)")
blk_ok = osc.new_dialogue_block("Kanako「Aaaah!＿Curta」")
blk_ruim = osc.new_dialogue_block("Kanako「Aaaah!＿Droo" + "o" * 70 + "ga!」")
check(not any(C.width(l, True) > LIMITE for l in osc.split_speaker(blk_ok.text)[1].split(C.LINE_BREAK)), "bloco sintético curto acusado")
check(any(C.width(l, True) > LIMITE for l in osc.split_speaker(blk_ruim.text)[1].split(C.LINE_BREAK)),
      "NEGATIVO: bloco sintético com linha larga não acusado")

# 2. arquivos de cena do D1 e do D2 ---------------------------------------------------------------------------------------
n = 0
for d in ("1", "2"):
    for f in sorted((ROOT / f"traducao/disco{d}/cenas").glob("*.txt")):
        for e in tradfile.parse(f)[1]:
            if not e.pt or e.type not in (100, 104):
                continue
            n += 1
            try:
                lg = largas_texto(e.pt, bool(e.speaker_jp))
            except Exception as ex:  # noqa: BLE001
                check(False, f"D{d} {f.stem} @{e.idx}: layout falhou: {ex}")
                continue
            lg = [x for x in lg if not excecao(d, f.stem, x[1])]
            check(not lg, f"D{d} {f.stem} @{e.idx}: linha de {lg[0][0] if lg else 0} u > {LIMITE}: {lg[0][1][:70] if lg else ''}")
print(f"unidades de fala auditadas nas cenas (D1+D2): {n}")

# 3. ISOs construídas -----------------------------------------------------------------------------------------------------
ap = argparse.ArgumentParser()
ap.add_argument("--iso", action="append", default=[])
args = ap.parse_args()
if args.iso:
    import isofs  # noqa: E402
    for iso in args.iso:
        rd = osc.ResDat(isofs.read_file(str(iso), "/PSP_GAME/INSDIR/RES.DAT"))
        nb = 0
        for nome, obj in rd.objs():
            disco_iso = "2" if nome.startswith("_") else "1"
            for i, w, l in largas_obj(obj):
                if excecao(disco_iso, nome, l):
                    continue
                nb += 1
                check(False, f"ISO {Path(iso).name}: {nome} bloco {i}: linha de {w} u > {LIMITE}: {l[:70]}")
        check(True, f"ISO {Path(iso).name} lida")
        print(f"ISO {Path(iso).name}: {len(rd.scene_names())} cenas, {nb} linhas acima de {LIMITE} u")

nao_usadas = set(EXC) - USADAS
if nao_usadas:
    print(f"[INFO] exceções registradas que não ocorreram nesta execução (retirar se corrigidas): {sorted(nao_usadas)}")
print(f"RESUMO: {ok}/{ok + falhas} verificações OK; {avisos} aviso(s) de exceção registrada")
sys.exit(1 if falhas else 0)
