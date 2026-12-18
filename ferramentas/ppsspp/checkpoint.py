"""Checkpoints de teste com o SAVE DO PRÓPRIO JOGO, no memory stick isolado do projeto.

Fluxo (mapeado em testes/visuais/save1, FORMATOS.md §10):
  salvar:   START (menu de sistema) → ○ Save → ↓×(slot-1) → ○ → "Will you save?"
            (o cursor começa em No) → ← → ○ → espera gravar → × × (volta ao jogo)
  carregar: título → → (つづきから / Continue) → ○ → ↓×(slot-1) → ○ → ← → ○

Cada checkpoint é uma cópia da pasta SAVEDATA/NPJH50568 em
build/checkpoints/<nome>/ + checkpoint.json (cena, bloco do oráculo, ISO, data,
captura). Para continuar de um checkpoint, `restaurar()` copia a pasta de volta
para o SAVEDATA isolado e `carregar()` faz o Load pelo título.

Compatibilidade: um save do jogo guarda a posição no script. Se o script da cena
mudar (nova tradução com mais/menos caixas), o ponto pode não bater → o roteiro
confere o oráculo depois do Load e marca INCONCLUSIVO/INCOMPATIVEL se divergir.
Nunca apaga checkpoints; sobrescrever exige nome igual (decisão do roteiro).
"""
import json
import os
import shutil
import struct
import time
from pathlib import Path

ORACULO = 0x08B0D1E8
GAME_ID = "NPJH50568"


def savedata_dir() -> Path:
    return Path(os.environ["XDG_CONFIG_HOME"]) / "ppsspp" / "PSP" / "SAVEDATA" / GAME_ID


def checkpoints_dir() -> Path:
    # build/ppsspp/config -> build/checkpoints
    return Path(os.environ["XDG_CONFIG_HOME"]).parents[1] / "checkpoints"


def _sig():
    d = savedata_dir()
    return {f.name: (f.stat().st_size, f.stat().st_mtime_ns) for f in d.glob("*")} if d.exists() else {}


def oraculo(p):
    p.pause()
    try:
        return struct.unpack("<I", p.read(ORACULO, 4))[0]
    finally:
        p.resume()


def _amostra(p):
    """Amostra dos 2 buffers de vídeo (1 byte a cada 64) para comparar telas (12/12/2026)."""
    from ppsspp_api import FB_ADDRS, FB_SIZE
    return b"".join(p.read(a, FB_SIZE)[::64] for a in FB_ADDRS)


def _dif(x, y):
    return sum(abs(i - j) for i, j in zip(x, y)) / max(1, len(x))


# Limiares medidos em 12/12 (capturas da sondagem s107_sonda_save): jogo × menu Sistema ≈ 65; jogo × jogo com a caixa oculta ≈ 7;
# mesma tela = 0; caixa de texto surgindo ≈ 0,8.
MENU_ABERTO = 25.0
DE_VOLTA = 3.0
ULTIMO = {}   # diagnóstico do último salvar() (para o log de quem chama)


def salvar(p, slot=1, shot=None, log=None):
    """Salva no espaço `slot` (START → Save → espaço → Sim). -> True só se o cartão mudou E o jogo voltou à mesma tela.

    12/12/2026: (1) espera a tela parar de mudar (texto completo; com o texto ainda surgindo o START não abre o menu e os ○ da
    sequência avançavam o texto: s107b, FAYA_0000A@88 e FAYA_0035A@141); (2) confere pela imagem que o menu abriu antes de qualquer
    outro botão (até 3 tentativas; se não abrir, não aperta mais nada e devolve False); (3) fecha o aviso "Dados salvos" com ○ e sai
    com × ×; (4) confere pela imagem que voltou à tela de antes."""
    ULTIMO.clear()
    antes = _sig()
    prev, t = _amostra(p), time.time()
    while time.time() - t < 20:
        time.sleep(0.6)
        cur = _amostra(p)
        if _dif(prev, cur) < 0.3:
            break
        prev = cur
    base = cur
    aberto = False
    for tent in range(3):
        p.press("start", 6)
        time.sleep(3.0)
        dm = _dif(base, _amostra(p))
        ULTIMO.setdefault("menu", []).append(round(dm, 1))
        if dm > MENU_ABERTO:
            aberto = True
            break
        time.sleep(2.0)
        base = _amostra(p)
    if shot:
        shot("cp_salvar_menu", 0)
    if not aberto:
        ULTIMO["erro"] = "menu Sistema não abriu"
        if log is not None:
            log.append(("checkpoint_salvo", slot, False))
        return False
    seq = [("circle", 3.0)] + [("down", 0.8)] * (slot - 1) + [("circle", 2.5), ("left", 1.0), ("circle", 3.0)]
    for i, (b, w) in enumerate(seq):
        p.press(b, 6)
        time.sleep(w)
        if shot:
            shot(f"cp_salvar_{i:02d}_{b}", 0)
    t = time.time()
    while _sig() == antes and time.time() - t < 15:   # espera a gravação no cartão
        time.sleep(0.5)
    time.sleep(2.0)
    mudou = _sig() != antes
    # Depois de gravar, o jogo mostra "Dados salvos. ○ Pressione um botão" e espera ○ (× não fecha esse aviso); ○ volta à lista,
    # × ao menu Sistema, × ao jogo (sondagem s107_sonda_save, capturas m4–m8). A versão anterior só apertava esse ○ quando o cartão
    # ainda não tinha mudado, e o jogo ficava preso na tela de save (s107r1, AKYO_0045A@262).
    p.press("circle", 6)
    time.sleep(2.5)
    for b in ("cross", "cross"):
        p.press(b, 6)
        time.sleep(2.5)
    dv = _dif(base, _amostra(p))
    for _ in range(2):                 # ainda num menu (diferença grande): mais um ×
        if dv <= MENU_ABERTO:
            break
        p.press("cross", 6)
        time.sleep(2.5)
        dv = _dif(base, _amostra(p))
    ULTIMO.update(mudou=mudou, volta=round(dv, 1))
    if shot:
        shot("cp_salvar_fim", 0)
    ok = mudou and dv < DE_VOLTA
    if log is not None:
        log.append(("checkpoint_salvo", slot, ok))
    return ok


def registrar(nome, cena, bloco, iso, extra=None):
    """Copia o SAVEDATA atual para build/checkpoints/<nome>/ com metadados."""
    dst = checkpoints_dir() / nome
    if dst.exists():
        shutil.rmtree(dst / GAME_ID, ignore_errors=True)
    dst.mkdir(parents=True, exist_ok=True)
    shutil.copytree(savedata_dir(), dst / GAME_ID)
    meta = {"nome": nome, "cena": cena, "bloco": bloco, "iso": os.path.basename(iso),
            "data": time.strftime("%Y-%m-%d %H:%M:%S"), **(extra or {})}
    (dst / "checkpoint.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    return meta


def restaurar(nome):
    """Copia o checkpoint de volta para o SAVEDATA isolado. -> metadados."""
    src = checkpoints_dir() / nome
    meta = json.loads((src / "checkpoint.json").read_text())
    d = savedata_dir()
    d.mkdir(parents=True, exist_ok=True)
    for f in (src / GAME_ID).glob("*"):
        shutil.copy2(f, d / f.name)
    return meta


def carregar(p, slot=1, shot=None, log=None):
    """Na tela de título: Continue → slot → Yes. -> índice do oráculo depois do Load."""
    seq = [("right", 1.2), ("circle", 3.5)] + [("down", 0.8)] * (slot - 1) + \
          [("circle", 2.5), ("left", 1.0), ("circle", 12.0)]
    for i, (b, w) in enumerate(seq):
        p.press(b, 6)
        time.sleep(w)
        if shot:
            shot(f"cp_carregar_{i:02d}_{b}", 0)
    v = oraculo(p)
    if log is not None:
        log.append(("checkpoint_carregado", slot, v))
    return v
