#!/usr/bin/env python3
"""Cenário J do teste do guarda (14/12/2026): estimativa de um lote que ATRAVESSA a meia-noite.

Defeito real de 14/12 00h00: o log do d1_lote.sh só tem a hora; a função estimativas() do guarda combinava as horas com a data de
HOJE, e um lote iniciado às 23h02 tinha a partida atual (início 23h48) "no futuro" -> "faltam ≈ 1473 min". Aqui, sem processos nem
lotes (só a função): log simulado com partidas às 23h30/23h50/23h51 e o relógio do guarda deslocado para 00h10 do dia seguinte.
Esperado: início da partida atual = ontem 23h51 (antes de agora, há 19 min) e fim previsto em menos de 2 h.
Uso: python3 testes/teste_guarda_meia_noite.py   -> "J: OK ..." ou "J: FALHOU ..." (código 0/1)
"""
import datetime as dt
import json
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
tmp = Path(tempfile.mkdtemp(prefix="guarda_j_", dir=ROOT / "testes" / "visuais"))
alvo = dt.datetime.combine(dt.date.today() + dt.timedelta(days=1), dt.time(0, 10))
off = (alvo - dt.datetime.now()).total_seconds()
sys.argv = ["guarda_lotes.py", f"--base={tmp}", f"--relogio-offset={off}"]
sys.path.insert(0, str(ROOT / "traducao/AUDITORIA_GLOBAL_06DEZ/scripts/rotas_sessao"))
import guarda_lotes as G  # noqa: E402

try:
    planos = []
    for k in (1, 2):
        p = tmp / f"p{k}.json"
        p.write_text(json.dumps({"cenas_esperadas": list(range(40))}), encoding="utf-8")
        planos.append(str(p))
    log = tmp / "lote.log"
    log.write_text("23:02:13 sessão x aberta (título)\n23:30:00 p1 novo jogo: OK\n23:50:00 p1 checkpoint build/fake\n"
                   "23:51:00 p2 novo jogo: OK\n", encoding="utf-8")
    G.planos_do_lote = lambda sid: planos
    nomes, atual, ini, spc, cenas, fim = G.estimativas(0, str(log))
    agora = G.agora()
    falta = (ini + dt.timedelta(seconds=G.est_seg(atual, spc, cenas)) - agora) if ini else None
    ok = (atual == "p2" and ini is not None and ini < agora and (agora - ini) < dt.timedelta(minutes=30)
          and falta is not None and falta < dt.timedelta(hours=2))
    print(f"J: {'OK' if ok else 'FALHOU'} (agora simulado {agora:%d/%m %H:%M}; atual {atual}; início {ini:%d/%m %H:%M}; "
          f"faltam ≈ {falta.total_seconds() / 60:.0f} min)" if ini else f"J: FALHOU (atual {atual}, sem início)")
    sys.exit(0 if ok else 1)
finally:
    for f in tmp.iterdir():
        f.unlink()
    tmp.rmdir()
    time.sleep(0)
