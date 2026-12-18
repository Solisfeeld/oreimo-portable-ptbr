#!/usr/bin/env python3
"""Guarda dos lotes do PPSSPP isolado (13/12/2026; pedido do Mike "reta final, limite de horário", §1 e §3). Só biblioteca padrão.

Processo local e destacado (setsid), independente da sessão do Claude, da cota e das notificações. Um só por pasta BASE
(arquivo GUARDA.pid). Iniciado pelo lote_destacado.sh; pode ser iniciado à mão: python3 guarda_lotes.py [--base DIR].

1. Identificação dos lotes SEM casar texto de linha de comando (o vigia de 13/12 madrugada travou porque `pgrep -f` casava com ele
   mesmo): cada lote roda numa sessão POSIX própria cujo líder é o systemd-inhibit; o lote_destacado.sh grava o PID do líder (= SID)
   em BASE/lotes_registro.tsv. Vivo = existe algum processo com esse SID (/proc/<pid>/stat, campo 6).
2. Fila: BASE/FILA_LOTES.tsv (LOG<TAB>comando bash). Quando o lote atual termina (por qualquer motivo: marca de fim, erro, morte
   do processo, sem marca), o guarda registra o evento e lança o próximo da fila pelo lote_destacado.sh, se o horário permitir.
3. Horário (hora local; regra permanente do Mike): preparo 00h45, encerramento preferencial 01h00, limite absoluto 01h05.
   - antes de cada partida (o d1_lote.sh confere BASE/PARAR_LOTE antes de começar cada partida): se agora + resto estimado da partida
     atual + estimativa da próxima passar de 01h00, cria PARAR_LOTE (o lote termina depois da partida atual);
   - a partir de 00h45: PARAR_LOTE; nenhum lote novo é lançado;
   - a partir de 01h00, se o lote ainda roda: espera o cartão ficar 20 s sem escrita (não interromper um save do jogo) e encerra a
     sessão do lote (TERM, depois KILL); às 01h05 encerra de qualquer forma. Depois copia o cartão para
     build/checkpoints/ENCERRAMENTO_<data>_<hhmm>/ (SHA256SUMS conferidos) e registra o último save periódico do lote;
   - entre 00h45 e 07h00 o guarda não lança nada e o lote_destacado.sh recusa lançar (OREIMO_FORA_HORARIO=1 só com autorização).
   Nada reinicia sozinho de manhã: o guarda termina depois do encerramento.
4. Sem progresso: lote vivo com log do lote e piloto_log parados há mais de 20 min = evento SEM_PROGRESSO (registrado; o próprio
   d1_lote.sh trata o PPSSPP travado pelo tempo-limite do piloto).
5. Eventos: BASE/EVENTOS_LOTES.log (uma linha por evento; o Claude espera nele, sem pgrep). Estado a cada minuto: BASE/ESTADO_LOTES.txt.
   Encerramento do dia: BASE/ENCERRAMENTO_<data>.md (o que rodou, onde parou, próximo passo, processos restantes = 0?).

Testes (testes/teste_guarda_lotes.sh): --base=DIR_DE_TESTE --relogio-offset=SEG (desloca o relógio do guarda) --intervalo=SEG
--horarios=HH:MM:SS,HH:MM:SS,HH:MM:SS --sem-progresso=SEG.
"""
import datetime as dt
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
S = Path(__file__).resolve().parent
arg = {a.split("=", 1)[0]: (a.split("=", 1)[1] if "=" in a else "1") for a in sys.argv[1:]}
BASE = Path(arg.get("--base", ROOT / "testes" / "visuais" / "etapaE_08dez"))
OFF = float(arg.get("--relogio-offset", 0))
INTERVALO = float(arg.get("--intervalo", 30))
TESTE = "--base" in arg
CARTAO = ROOT / "build" / "ppsspp" / "config" / "ppsspp" / "PSP" / "SAVEDATA"
H_PREP, H_PREF, H_ABS, H_MANHA = (0, 45), (1, 0), (1, 5), (7, 0)
if "--horarios" in arg:   # só para teste: --horarios=00:45:00,00:45:20,00:45:40
    H_PREP, H_PREF, H_ABS = [tuple(int(x) for x in h.split(":")) for h in arg["--horarios"].split(",")]
SEM_PROG = float(arg.get("--sem-progresso", 20 * 60))


def agora():
    return dt.datetime.now() + dt.timedelta(seconds=OFF)


def ts():
    return agora().strftime("%d/%m %H:%M:%S")


def evento(txt):
    with open(BASE / "EVENTOS_LOTES.log", "a", encoding="utf-8") as f:
        f.write(f"{ts()} {txt}\n")


def limites(ref):
    """-> (prep, pref, abs) da próxima madrugada em relação a ref (se ref está entre 01h05 e 07h00: as de hoje, já passadas)."""
    d = ref.date()
    if ref.time() >= dt.time(*H_MANHA):
        d = d + dt.timedelta(days=1)
    mk = lambda h: dt.datetime.combine(d, dt.time(*h))
    return mk(H_PREP), mk(H_PREF), mk(H_ABS)


def sid_de(pid):
    try:
        return int(Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()[3])
    except Exception:
        return None


def procs_da_sessao(sid):
    res = []
    for p in Path("/proc").iterdir():
        if p.name.isdigit() and sid_de(p.name) == sid:
            res.append(int(p.name))
    return res


def argv(pid):
    try:
        return Path(f"/proc/{pid}/cmdline").read_bytes().split(b"\0")
    except Exception:
        return []


def registro():
    f = BASE / "lotes_registro.tsv"
    if not f.exists():
        return []
    out = []
    for l in f.read_text(encoding="utf-8").splitlines():
        c = l.split("\t")
        if len(c) >= 3 and c[1].isdigit():
            out.append({"quando": c[0], "sid": int(c[1]), "log": c[2]})
    return out


def lote_atual():
    vivos = [r for r in registro() if procs_da_sessao(r["sid"])]
    return vivos[-1] if vivos else None


def planos_do_lote(sid):
    """Planos .json do d1_lote.sh dessa sessão (argv do processo cujo argv[1] termina em d1_lote.sh; só processos da sessão)."""
    for pid in procs_da_sessao(sid):
        a = [x.decode(errors="replace") for x in argv(pid)]
        if len(a) > 1 and Path(a[0]).name == "bash" and a[1].endswith("d1_lote.sh"):
            return [x for x in a[2:] if x.endswith(".json")]
    return []


LINHA = re.compile(r"^(\d\d:\d\d:\d\d) (\S+) (novo jogo|carregar|checkpoint|piloto)")


def estimativas(sid, log):
    """-> (planos, atual, inicio_atual(datetime), seg_por_cena{disco}, nome->cenas)."""
    planos = planos_do_lote(sid)
    cenas = {}
    for p in planos:
        try:
            cenas[Path(p).stem] = len(json.loads(Path(ROOT / p if not p.startswith("/") else p).read_text(encoding="utf-8"))
                                      .get("cenas_esperadas", [])) or 40
        except Exception:
            cenas[Path(p).stem] = 40
    ini, fim = {}, {}
    hoje = agora().date()
    try:
        linhas = Path(log).read_text(encoding="utf-8", errors="replace").splitlines()
    except Exception:
        linhas = []
    ultimo_t = None
    # 14/12: o log só tem hora. Um lote que começou antes da meia-noite tem a 1ª linha (ex.: 23:02) depois de agora se combinada
    # com a data de hoje; nesse caso o lote começou ontem (senão a partida atual parecia ter ≈ 24 h pela frente).
    for l in linhas:
        m = LINHA.match(l)
        if m:
            if dt.datetime.combine(hoje, dt.time.fromisoformat(m.group(1))) > agora() + dt.timedelta(minutes=5):
                hoje -= dt.timedelta(days=1)
            break
    for l in linhas:
        m = LINHA.match(l)
        if not m:
            continue
        t = dt.datetime.combine(hoje, dt.time.fromisoformat(m.group(1)))
        if ultimo_t and t < ultimo_t - dt.timedelta(hours=12):
            hoje += dt.timedelta(days=1)
            t += dt.timedelta(days=1)
        ultimo_t = t
        nome, ev = m.group(2), m.group(3)
        if ev in ("novo jogo", "carregar"):
            ini.setdefault(nome, t)
            ini[nome + "#ult"] = t
        elif ev == "checkpoint":
            fim[nome] = t
    taxa = []
    for n, t in fim.items():
        if n in ini and n in cenas:
            taxa.append((t - ini[n]).total_seconds() / max(cenas[n], 1))
    disco = 2 if any("d2" in Path(p).stem for p in planos) else 1
    padrao = {1: 33.0, 2: 22.0}[disco]
    spc = (sum(taxa) / len(taxa)) if taxa else padrao
    atual = None
    for p in planos:
        n = Path(p).stem
        if n in ini and n not in fim:
            atual = n
    return [Path(p).stem for p in planos], atual, ini.get((atual or "") + "#ult"), spc, cenas, fim


def est_seg(nome, spc, cenas):
    return cenas.get(nome, 40) * spc * 1.25 + 60   # +25 % (travamentos medidos: 17 % do lote s124–s125) + reabrir


def parar(motivo):
    f = BASE / "PARAR_LOTE"
    if not f.exists():
        f.write_text(f"{ts()} guarda: {motivo}\n", encoding="utf-8")
        evento(f"PARAR_LOTE criado: {motivo}")


def cartao_quieto(seg=20):
    if TESTE:
        return True
    ult = 0
    for p in CARTAO.rglob("*"):
        try:
            ult = max(ult, p.stat().st_mtime)
        except Exception:
            pass
    return time.time() - ult >= seg


def encerrar_sessao(sid, motivo):
    pids = procs_da_sessao(sid)
    evento(f"ENCERRANDO sessão {sid} ({len(pids)} processos): {motivo}")
    for sinal, espera in ((signal.SIGTERM, 15), (signal.SIGKILL, 5)):
        for pid in procs_da_sessao(sid):
            try:
                os.kill(pid, sinal)
            except Exception:
                pass
        t0 = time.time()
        while procs_da_sessao(sid) and time.time() - t0 < espera:
            time.sleep(1)
        if not procs_da_sessao(sid):
            break
    resto = procs_da_sessao(sid)
    evento(f"sessão {sid} encerrada" if not resto else f"ATENÇÃO: sessão {sid} ainda com {resto}")


def copiar_cartao():
    if TESTE:
        return "(teste: cartão não copiado)"
    dst = ROOT / "build" / "checkpoints" / f"ENCERRAMENTO_{agora():%d%b_%H%M}".lower()
    shutil.copytree(CARTAO, dst / "SAVEDATA")
    r = subprocess.run("cd SAVEDATA && find . -type f | sort | xargs sha256sum", shell=True, cwd=dst, capture_output=True, text=True)
    (dst / "SHA256SUMS.txt").write_text(r.stdout, encoding="utf-8")
    ok = subprocess.run(["sha256sum", "-c", "--quiet", str(dst / "SHA256SUMS.txt")], cwd=CARTAO, capture_output=True,
                        env=dict(os.environ, LC_ALL="C")).returncode == 0
    (dst / "META.md").write_text(f"# Cartão no encerramento por horário ({ts()})\nCópia de {CARTAO} feita pelo guarda_lotes.py depois de "
                                 f"encerrar o lote; conferida com o cartão: {'IGUAL' if ok else 'DIFERENTE'}.\n", encoding="utf-8")
    return f"{dst.relative_to(ROOT)} ({'conferido' if ok else 'DIFERENTE do cartão!'})"


def ultimo_save(log):
    try:
        ls = [l for l in Path(log).read_text(encoding="utf-8", errors="replace").splitlines() if "save do jogo" in l or "espaço 5" in l]
        return ls[-1][:200] if ls else "nenhum save periódico registrado no log"
    except Exception:
        return "?"


def processos_do_projeto():
    """Processos de trabalho do projeto ainda vivos (exceto este guarda): PPSSPPSDL, systemd-inhibit do Oreimo, d1_lote/piloto/
    servidor_comandos/rodar_ppsspp — por argv exato de cada processo, não por pgrep -f."""
    res = []
    for p in Path("/proc").iterdir():
        if not p.name.isdigit() or int(p.name) == os.getpid():
            continue
        a = [x.decode(errors="replace") for x in argv(p.name)]
        if not a:
            continue
        nome = Path(a[0]).name
        alvo = (nome == "PPSSPPSDL"
                or (nome == "systemd-inhibit" and any("Oreimo" in x for x in a))
                or (nome in ("bash", "python3") and len(a) > 1 and Path(a[1]).name in
                    ("d1_lote.sh", "rodar_ppsspp.sh", "cmd.py", "servidor_comandos.py", "encadear_s127_d1cob3_13dez.sh"))
                or (nome == "python3" and len(a) > 2 and a[1] == "-I" and Path(a[2]).name == "servidor_comandos.py"))
        if alvo:
            res.append(f"{p.name}:{nome} {' '.join(a[1:3])[:80]}")
    return res


def inibidores():
    try:
        out = subprocess.run(["systemd-inhibit", "--list"], capture_output=True, text=True).stdout
        return [l for l in out.splitlines() if "Oreimo" in l]
    except Exception:
        return []


def lancar_da_fila():
    f = BASE / "FILA_LOTES.tsv"
    if not f.exists():
        return False
    ls = [l for l in f.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    if not ls:
        return False
    log, cmd = ls[0].split("\t", 1)
    f.write_text("".join(x + "\n" for x in ls[1:]), encoding="utf-8")
    r = subprocess.run(["bash", str(S / "lote_destacado.sh"), log, "bash", "-c", cmd], cwd=ROOT, capture_output=True, text=True,
                       env=dict(os.environ, OREIMO_GUARDA_BASE=str(BASE), OREIMO_SEM_GUARDA="1",
                                OREIMO_RELOGIO_OFFSET=str(OFF)))
    evento(f"LANÇADO da fila: {log} (rc {r.returncode}) {r.stdout.strip().splitlines()[0] if r.stdout.strip() else r.stderr.strip()[:120]}")
    return r.returncode == 0


def fila_vazia():
    f = BASE / "FILA_LOTES.tsv"
    return not f.exists() or not [l for l in f.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]


def fechar_dia(motivo, sid_encerrado=None, log=None):
    time.sleep(3)
    resto = processos_do_projeto() if not TESTE else []
    inib = inibidores() if not TESTE else []
    cart = copiar_cartao() if sid_encerrado else "não foi preciso (lote terminou sozinho; o último checkpoint de partida vale)"
    fila = (BASE / "FILA_LOTES.tsv").read_text(encoding="utf-8") if (BASE / "FILA_LOTES.tsv").exists() else ""
    txt = (f"# Encerramento do dia — {ts()}\n\n- Motivo: {motivo}\n- Lote encerrado pelo guarda: {sid_encerrado or 'nenhum'}"
           f"{' (log ' + str(log) + ')' if log else ''}\n- Último save periódico registrado: {ultimo_save(log) if log else '-'}\n"
           f"- Cópia do cartão: {cart}\n- PARAR_LOTE: {'presente' if (BASE / 'PARAR_LOTE').exists() else 'ausente'} "
           f"(apagar só ao retomar com autorização)\n- Fila restante (FILA_LOTES.tsv):\n```\n{fila}```\n"
           f"- Processos do projeto ainda vivos: {resto or 'nenhum'}\n- Inibidores do Oreimo: {inib or 'nenhum'}\n"
           f"- Próximo passo: ver o fim do log do último lote (partida em que parou) e a fila acima; nada reinicia sozinho.\n")
    (BASE / f"ENCERRAMENTO_{agora():%Y%m%d}.md").write_text(txt, encoding="utf-8")
    evento(f"FIM_DO_DIA: {motivo}; processos restantes {len(resto)}; inibidores {len(inib)}")


def main():
    BASE.mkdir(parents=True, exist_ok=True)
    pidf = BASE / "GUARDA.pid"
    if pidf.exists():
        try:
            outro = int(pidf.read_text().split()[0])
            a = [x.decode(errors="replace") for x in argv(outro)]
            if outro != os.getpid() and len(a) > 1 and Path(a[1]).name == "guarda_lotes.py":
                print(f"guarda já ativo (pid {outro})")
                return
        except Exception:
            pass
    pidf.write_text(f"{os.getpid()}\n")
    prep, pref, absl = limites(agora())
    if prep <= agora() < dt.datetime.combine(pref.date(), dt.time(*H_MANHA)):
        evento("guarda iniciado dentro do horário de descanso: nada será lançado")
    evento(f"guarda iniciado (pid {os.getpid()}); preparo {prep:%d/%m %H:%M}, encerramento {pref:%H:%M}, limite {absl:%H:%M}")
    vistos, parado_desde, sem_prog_avisado = {}, {}, set()
    try:
        while True:
            now = agora()
            atual = lote_atual()
            # lotes que terminaram desde a última volta
            for r in registro():
                vivo = bool(procs_da_sessao(r["sid"]))
                if vistos.get(r["sid"]) and not vivo:
                    try:
                        cauda = Path(r["log"] if r["log"].startswith("/") else ROOT / r["log"]).read_text(
                            encoding="utf-8", errors="replace").splitlines()[-5:]
                    except Exception:
                        cauda = []
                    marca = next((l for l in reversed(cauda) if re.search(r"TERMINOU|CONCLU|lote concluído|PARAR_LOTE|bloque", l)), None)
                    evento(f"LOTE_FIM sid {r['sid']} log {r['log']}: " + (f"com marca «{marca[:90]}»" if marca else
                                                                       "SEM marca de fim (falha, morte ou encerramento prematuro)"))
                vistos[r["sid"]] = vivo
            if atual:
                log = atual["log"] if atual["log"].startswith("/") else str(ROOT / atual["log"])
                planos, cur, ini, spc, cenas, fim = estimativas(atual["sid"], log)
                rest = max(60.0, est_seg(cur, spc, cenas) - (now - ini).total_seconds()) if cur and ini else 60.0
                prox = None
                if cur in planos:
                    i = planos.index(cur)
                    prox = planos[i + 1] if i + 1 < len(planos) else None
                if now >= prep:
                    parar("00h45: preparo do encerramento (nenhuma partida nova)")
                elif prox and now + dt.timedelta(seconds=rest + est_seg(prox, spc, cenas)) > pref:
                    parar(f"a próxima partida ({prox}, ≈ {est_seg(prox, spc, cenas) / 60:.0f} min) passaria de 01h00 "
                          f"(atual {cur}: faltam ≈ {rest / 60:.0f} min)")
                # sem progresso
                mt = 0
                for f in [Path(log)] + sorted(BASE.glob("*/piloto_log.tsv"), key=lambda p: p.stat().st_mtime)[-1:]:
                    try:
                        mt = max(mt, f.stat().st_mtime)
                    except Exception:
                        pass
                if mt and time.time() - mt > SEM_PROG and atual["sid"] not in sem_prog_avisado:
                    evento(f"SEM_PROGRESSO sid {atual['sid']}: logs parados há {int((time.time() - mt) / 60)} min")
                    sem_prog_avisado.add(atual["sid"])
                elif mt and time.time() - mt <= SEM_PROG:
                    sem_prog_avisado.discard(atual["sid"])
                # encerramento por horário
                # a partir de 01h00: se a estimativa diz que a partida termina antes de 01h04, espera; senão encerra com o cartão
                # quieto (20 s sem escrita = nenhum save do jogo em curso); às 01h04m40 encerra de qualquer forma
                termina_antes = now + dt.timedelta(seconds=rest) < absl - dt.timedelta(seconds=60)
                if now >= pref and ((not termina_antes and cartao_quieto()) or now >= absl - dt.timedelta(seconds=20)):
                    encerrar_sessao(atual["sid"], f"horário ({now:%H:%M:%S}); partida em andamento: {cur}")
                    fechar_dia("limite de horário com partida em andamento (interrompida com o cartão quieto)",
                               atual["sid"], log)
                    break
                (BASE / "ESTADO_LOTES.txt").write_text(
                    f"{ts()} lote sid {atual['sid']} log {atual['log']}; partida {cur} (início {ini:%H:%M} se conhecido) "
                    f"faltam≈{rest / 60:.0f} min; próxima {prox}; {spc:.0f} s/cena; PARAR_LOTE "
                    f"{'sim' if (BASE / 'PARAR_LOTE').exists() else 'não'}\n" if ini else
                    f"{ts()} lote sid {atual['sid']} log {atual['log']}; partida {cur}\n", encoding="utf-8")
            else:
                pode = now < prep and not (BASE / "PARAR_LOTE").exists() and not fila_vazia()
                if pode and lancar_da_fila():
                    time.sleep(INTERVALO)
                    continue
                motivo = ("lotes concluídos e fila vazia" if fila_vazia() else
                          "horário de preparo (00h45) alcançado: fila mantida para a próxima sessão autorizada" if now >= prep else
                          "PARAR_LOTE presente: fila mantida")
                fechar_dia(motivo)
                break
            time.sleep(INTERVALO)
    finally:
        try:
            if pidf.read_text().split()[0] == str(os.getpid()):
                pidf.unlink()
        except Exception:
            pass


if __name__ == "__main__":
    main()
