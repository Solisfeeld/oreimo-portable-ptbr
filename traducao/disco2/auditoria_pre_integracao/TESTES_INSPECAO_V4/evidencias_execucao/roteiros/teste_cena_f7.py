"""Fase 7 (inspeção V4 do Disco 2): teste_cena.py + réplica (□) na Conversa a Dois + espera extra antes da captura.

Cópia de teste_cena_replica.py com uma opção a mais: --espera-extra S (padrão 2,5). Depois que o teste_cena
considera a caixa estável, espera S segundos e exige estabilidade de novo antes de capturar. Motivo: na Fase 7,
3 capturas (#4, #16, #40) saíram com o texto ainda sendo digitado (pausa da digitação depois de "..." foi
tomada como caixa estável).

Não altera ferramentas/ppsspp/cenarios/teste_cena.py: importa o módulo e envolve Runner.wait_stable.
Quando o oráculo está na fala logo depois de um bloco 1400 indicado em --replica-em (ou no próprio 1400),
espera o balão aparecer (~1,4 s) e aperta □ (até 2 tentativas, como gravar_cena.py). Registra cada □ em
relatorio.json -> "replicas_dadas". Demais argumentos = os do teste_cena.py.

Uso (via rodar_ppsspp.sh): ... teste_cena_replica.py <saida> --replica-em 59 --iso ISO --cenas _AKYO_0000A --novo-jogo
"""
import json
import struct
import sys
import time
from pathlib import Path

CEN = Path("/home/mike/Documentos/Oreimo/ferramentas/ppsspp/cenarios")
sys.path.insert(0, str(CEN))
sys.path.insert(0, str(CEN.parent))
sys.path.insert(0, str(CEN.parents[1]))
import teste_cena as tc  # noqa: E402

# separa --replica-em dos argumentos do teste_cena
argv, replica, ESPERA = [], [], 2.5
it = iter(sys.argv[1:])
for x in it:
    if x == "--espera-extra":
        ESPERA = float(next(it))
    elif x == "--replica-em":
        while True:
            try:
                y = next(it)
            except StopIteration:
                break
            if y.startswith("--"):
                argv.append(y)
                break
            replica.append(int(y))
    else:
        argv.append(x)
sys.argv = [sys.argv[0]] + argv
DADAS = []
_orig = tc.Runner.wait_stable


def _oraculo(r):
    r.p.pause()
    try:
        return struct.unpack("<I", r.p.read(tc.ORACULO_CONHECIDO[0], 4))[0]
    finally:
        r.p.resume()


def wait_stable(self, *a, **k):
    try:
        pc = _oraculo(self)
    except Exception:  # noqa: BLE001
        pc = None
    for b in replica:
        if b not in {d["bloco_1400"] for d in DADAS} and pc in (b, b + 1):
            for tentativa in range(2):
                time.sleep(1.4 if tentativa == 0 else 0.4)
                self.p.press("square", 4)
                time.sleep(0.5)
                novo = _oraculo(self)
                DADAS.append({"bloco_1400": b, "oraculo_antes": pc, "oraculo_depois": novo,
                              "tentativa": tentativa + 1, "t": round(time.time() - self.t0, 1)})
                self.ev("replica_quadrado", b, pc, novo)
                if novo not in (b, b + 1):
                    break
    fb, ok = _orig(self, *a, **k)
    if ESPERA > 0:
        time.sleep(ESPERA)
        fb, ok2 = _orig(self, *a, **k)
        ok = ok and ok2
    return fb, ok


tc.Runner.wait_stable = wait_stable
tc.ORACULO_CONHECIDO = tc.ORACULO_DISCO2
try:
    tc.main()
finally:
    saida = Path(argv[argv.index("--saida") + 1])
    rp = saida / "relatorio.json"
    if rp.exists():
        rep = json.loads(rp.read_text())
        rep["replicas_dadas"] = DADAS
        rep["replica_em"] = replica
        rep["espera_extra_s"] = ESPERA
        rp.write_text(json.dumps(rep, ensure_ascii=False, indent=1))
