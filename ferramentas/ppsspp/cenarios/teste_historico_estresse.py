"""Estresse do Histórico (△): rolagem longa e reaberturas — o patch EN tem relato de travamento aqui.

Carrega um checkpoint (Histórico cheio), faz N ciclos de: abrir △ → ↑ rápido M vezes (até o topo) →
↓ M vezes → ○ (ouvir voz da entrada) → × fechar; captura a tela a cada trecho e confere se a emulação
continua avançando. No fim, avança uma fala com ○ e confere pelo oráculo que o jogo responde.
Uso: --iso ISO --checkpoint NOME [--ciclos 4] [--passos 120]
Resultado: relatorio.json com APROVADO / REPROVADO (travou) / INCONCLUSIVO (automação).
"""
import argparse
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, VRAM  # noqa: E402
from inicializacao import chegar_ao_titulo, iniciar_novo_jogo, Estado  # noqa: E402
import checkpoint as cp  # noqa: E402
import struct  # noqa: E402
sys.path.insert(0, str(HERE.parents[2]))
import isofs  # noqa: E402
import oreimo_script as osc  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    ap.add_argument("--iso", required=True)
    ap.add_argument("--checkpoint", help="(o save não guarda o Histórico; padrão: jogo novo + --ate-caixa)")
    ap.add_argument("--ate-caixa", type=int, default=56, help="avança o prólogo até esta caixa (enche o Histórico)")
    ap.add_argument("--ciclos", type=int, default=4)
    ap.add_argument("--passos", type=int, default=120)
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    log, rep = [], {"iso": a.iso, "checkpoint": a.checkpoint}

    def fim(res, **kw):
        rep.update(kw, resultado=res, eventos=log)
        (out / "relatorio.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1))
        print(res, kw, flush=True)

    def shot(nome):
        p.pause()
        try:
            fb = p.read(VRAM, FB_SIZE)
        finally:
            p.resume()
        (out / f"{nome}.png").write_bytes(rgba_to_png(fb))

    if a.checkpoint:
        meta = cp.restaurar(a.checkpoint)
        if chegar_ao_titulo(p, out, log) != "OK":
            return fim("INCONCLUSIVO", erro="título não reconhecido")
        v = cp.carregar(p, meta.get("slot", 1), log=log)
        rep["bloco_apos_load"] = v
        if abs(v - meta["bloco"]) > 1:
            return fim("INCONCLUSIVO", erro=f"checkpoint: bloco {v}, esperado {meta['bloco']}")
    else:
        rd = osc.ResDat(isofs.read_file(a.iso, "/PSP_GAME/INSDIR/RES.DAT"))
        tb = list(osc.parse_obj(rd.obj("AKYO_0000A")).text_blocks((100,)))
        res = iniciar_novo_jogo(p, out, log, tb[0][1].text)
        if res != "OK":
            return fim("INCONCLUSIVO", erro="inicialização: " + res)
        alvo = tb[min(a.ate_caixa, len(tb) - 1)][0]
        t1 = time.time()
        while time.time() - t1 < 600 and not (alvo <= cp.oraculo(p) < 100000):
            p.press("circle", 3)
            time.sleep(1.3)
        rep["bloco_inicial"] = cp.oraculo(p)
        if rep["bloco_inicial"] < alvo:
            return fim("INCONCLUSIVO", erro=f"não chegou à caixa {a.ate_caixa}")
    time.sleep(6)
    e = Estado(p, out, log)
    for c in range(a.ciclos):
        p.press("triangle", 6)
        time.sleep(2.0)
        shot(f"c{c}_0_aberto")
        for k in range(a.passos):
            p.press("up", 2)
            time.sleep(0.12)
            if k % 40 == 39:
                if not e.emulacao_avancando(1.0):
                    shot(f"c{c}_travou_subindo_{k}")
                    return fim("REPROVADO", erro=f"emulação parou subindo (ciclo {c}, passo {k})")
                shot(f"c{c}_1_subindo_{k:03d}")
        shot(f"c{c}_2_topo")
        p.press("circle", 4)          # ○ = ouvir a voz da entrada selecionada
        time.sleep(1.5)
        for k in range(a.passos):
            p.press("down", 2)
            time.sleep(0.12)
            if k % 40 == 39 and not e.emulacao_avancando(1.0):
                shot(f"c{c}_travou_descendo_{k}")
                return fim("REPROVADO", erro=f"emulação parou descendo (ciclo {c}, passo {k})")
        shot(f"c{c}_3_base")
        p.press("cross", 6)
        time.sleep(2.0)
        shot(f"c{c}_4_fechado")
        if not e.emulacao_avancando(1.5):
            return fim("REPROVADO", erro=f"emulação parou ao fechar (ciclo {c})")
    antes = cp.oraculo(p)
    for _ in range(3):
        p.press("circle", 4)
        time.sleep(2.0)
    depois = cp.oraculo(p)
    shot("final")
    if depois == antes:
        return fim("REPROVADO", erro=f"jogo não avança depois do estresse (bloco {antes})")
    fim("APROVADO", bloco_antes=antes, bloco_depois=depois)


if __name__ == "__main__":
    main()
