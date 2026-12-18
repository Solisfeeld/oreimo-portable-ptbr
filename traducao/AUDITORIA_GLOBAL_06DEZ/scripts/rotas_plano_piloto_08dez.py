#!/usr/bin/env python3
"""Gera o plano JSON do piloto (ferramentas/ppsspp/piloto.py) para um fim do D2, a partir de ROTAS_D2_ROTEIROS*.tsv (08/12/2026).
Para cada decisão: bloco, tipo, destino esperado e lado (posição do Record na lista da janela: 1ª opção = ←, 2ª = →).
Uso: python3 rotas_plano_piloto_08dez.py ROTEIROS.tsv FIM SAIDA.json [--cena-addr 0x...] [--parar CENA@BLOCO] [--disco=1|2]
       [--iso=ISO_PT] [--oraculo=0x...]
--iso: o oráculo do jogo mostra o índice do bloco no OBJ PT, que difere do JP onde o PT tem caixas de continuação
(ex. _GSEN_0024A janela 299 no JP = 301 na EXP do D2). Com --iso cada decisão é levada ao k-ésimo bloco do mesmo tipo no OBJ PT
dessa cena, e destino e janela_ate saem do PT. Sem --iso, os índices são os do JP.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rotas_estatico_08dez as R  # noqa: E402


def ultima_fala(bl, i, n):
    """Índice do bloco da n-ésima fala (tipo 100) depois do bloco i (a janela aceita o Record até ela)."""
    k = i
    while n > 0 and k + 1 < len(bl):
        k += 1
        if bl[k][0] == 100:
            n -= 1
    return k


def falas_antes_de_video(bl):
    """Falas (tipo 100) das quais se chega a um vídeo (706) sem passar por outra fala, seguindo 702 e os dois lados de cada
    condição (1), janela (1301) e réplica (1400). O oráculo fica parado na última fala durante o vídeo: o piloto só espera vídeo
    quando está numa destas falas (s85 08/12: "706 a até 45 blocos" disparou no meio das janelas da escolha do dia, @922)."""
    res = []
    # i = -1: início da cena. Vídeo antes da 1ª fala (D1: AKYO_0000A abertura, AKYO_0010A, BKIR_0130G): o oráculo fica em 0/1 durante
    # o vídeo; esses dois valores entram na lista (s90 08/12: ○ durante o vídeo do AKYO_0010A, PPSSPP travou)
    for i, (t, _a) in [(-1, (100, None))] + list(enumerate(bl)):
        if t != 100:
            continue
        pilha, vist = [i + 1], set()
        while pilha:
            j = pilha.pop()
            if j in vist or not 0 <= j < len(bl):
                continue
            vist.add(j)
            tj, aj = bl[j]
            if tj == 100 or tj in (703, 705):
                continue
            if tj == 706:
                res += [0, 1] if i < 0 else [i]
                break
            if tj == 702:
                pilha.append(aj)
            elif tj == 1:
                pilha += [j + 1, j + 2]
            elif tj == 1301:
                pilha += [j + 1] + [o[1] for o in aj]
            elif tj == 1400:
                pilha += [j + 1, aj[0], aj[1]]
            else:
                pilha.append(j + 1)
    return res


def main():
    tsv, fim, saida = sys.argv[1:4]
    args = sys.argv[4:]
    ca = args[args.index("--cena-addr") + 1] if "--cena-addr" in args else None
    opt = dict(x[2:].split("=", 1) for x in args if x.startswith("--") and "=" in x)
    d = int(opt.get("disco", 2))
    ext = R.ROOT / "build" / "extraido" / f"disco{d}_jp"
    rd = R.osc.ResDat.load(ext / "RES.DAT")
    nomes = R.script_names((ext / "first.dat").read_bytes())
    cenas_jp = R.decodificar(rd, nomes)
    cenas = cenas_jp
    if opt.get("iso"):
        sys.path.insert(0, str(R.ROOT / "ferramentas"))
        import isofs
        rp = R.osc.ResDat(isofs.read_file(opt["iso"], "/PSP_GAME/INSDIR/RES.DAT"))
        cenas = R.decodificar(rp, R.script_names(isofs.read_file(opt["iso"], "/PSP_GAME/USRDIR/first.dat")))
    ls = Path(tsv).read_text(encoding="utf-8").splitlines()
    cab = ls[0].split("\t")
    linha = next(l.split("\t") for l in ls if l.startswith(fim + "\t"))
    col_dec = next(i for i, h in enumerate(cab) if h.startswith("decisoes"))
    col_cen = next(i for i, h in enumerate(cab) if h.startswith("cenas"))
    acoes = []
    for dec in [x for x in linha[col_dec].split(" | ") if x.strip()]:
        cb, acao = dec.strip().split(":", 1)
        c, b = cb.split("@")
        b_jp = int(b)
        tj = cenas_jp[c][b_jp][0]
        k = sum(1 for t, _ in cenas_jp[c][:b_jp] if t == tj)
        b = [i for i, (t, _) in enumerate(cenas[c]) if t == tj][k]
        t, a = cenas[c][b]
        if acao.startswith("usar Record"):
            rec = int(acao.split()[-1].split("/")[0])
            ofer = [o for o in a if o[2]]
            # o lado é a posição na lista COMPLETA da janela (a opção com contagem 0 também aparece na tela, mas não é aceita):
            # 1ª = ←, 2ª = → (s79b: na janela 920 [Record 4 contagem 0, Record 5] o ← não pegou o Record 5)
            k = next(j for j, o in enumerate(a) if o[0] == rec and o[2])
            dest = next(o[1] for o in a if o[0] == rec and o[2])
            acoes.append({"cena": c, "bloco": b, "bloco_jp": b_jp, "tipo": "record", "record": rec, "lado": "left" if k == 0 else "right",
                          "destino": dest, "oferecidos": [o[0] for o in ofer], "janela_ate": ultima_fala(cenas[c], b, max(o[2] for o in ofer))})
        else:
            # o balão abre na 1ª fala depois do 1400 (pode haver um 1500 no meio: _IYAM_0003T 1400@28, 1500@29, fala@30)
            acoes.append({"cena": c, "bloco": b, "bloco_jp": b_jp, "tipo": "replica", "destino": a[0], "sem_replica": a[1],
                          "janela_ate": ultima_fala(cenas[c], b, 1)})
    parar = {"cena": fim, "bloco": max(0, len(cenas[fim]) - 4)}
    if "--parar" in args:
        c, b = args[args.index("--parar") + 1].split("@")
        parar = {"cena": c, "bloco": int(b)}
    oraculo = opt.get("oraculo", "0x08B0B1E8" if d == 2 else "0x08B0D1E8")
    plano = {"oraculo": oraculo, "cena_addr": ca, "indices": "PT " + opt["iso"] if opt.get("iso") else "JP", "nomes": nomes, "acoes": acoes, "parar": parar, "pular": True,
             "margem": 12, "max_seg": 7200, "shot_cena": True, "fim": fim, "cenas_esperadas": linha[col_cen].split(),
             "videos": {c: [i for i, (t, _) in enumerate(bl) if t == 706] for c, bl in cenas.items() if any(t == 706 for t, _ in bl)},
             "videos_fala": {c: v for c, bl in cenas.items() if (v := falas_antes_de_video(bl))}}
    Path(saida).write_text(json.dumps(plano, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(acoes), "ações;", "parar", parar)


if __name__ == "__main__":
    main()
