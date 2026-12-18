"""Servidor de comandos: mantém o PPSSPP isolado rodando e executa comandos enviados por arquivo.

Criado em 06/12/2026 (etapa D) para percorrer o jogo de forma interativa e reproduzível sem relançar o emulador.
Só usa a API de depuração (entrada de botões, leitura da VRAM/RAM). Nada é gravado na ISO; escrita na RAM só pelo
comando `write` (experimentos em memória, registrados no log).

Uso: rodar_ppsspp.sh <ISO> ferramentas/ppsspp/cenarios/servidor_comandos.py <saida>
Cliente: ferramentas/ppsspp/cmd.py <saida> "<comando>" ["<comando>" ...]
Protocolo: o cliente grava <saida>/cmd/NNNNNN.txt (um comando por linha) e espera <saida>/cmd/NNNNNN.json.
Comandos:
  press BTN [frames]            botão (circle cross square triangle start select up down left right ltrigger rtrigger)
  hold BTN1,BTN2 | release      segura / solta botões (ex.: hold rtrigger)
  wait SEG
  shot NOME                     captura os 2 buffers de vídeo -> capturas/NOME_a.png, NOME_b.png (+ NOME.png = buffer exibido)
  find TEXTO                    conta cópias UTF-16 do texto na RAM
  findall T1|T2|...             idem para vários
  until TEXTO MAXSEG [BTN] [INTERVALO] [MINCOPIAS]   aperta BTN (padrão circle) até o texto ter >= MINCOPIAS cópias
  findbytes HEX | dump ADDR SIZE NOME | read ADDR SIZE | write ADDR HEX
  piloto PLANO.json             roteiro de decisões em execução normal (ferramentas/ppsspp/piloto.py; 08/12/2026)
  scan32 VALOR [INI FIM] | filter32 VALOR   busca de variáveis u32 na RAM (só leitura)
  salvar SLOT | carregar SLOT   save do próprio jogo (D1; START → Save / título → Continue), via checkpoint.py (12/12/2026)
  status | quit
"""
import argparse
import json
import struct
import sys
import time
import traceback
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1]))
from ppsspp_api import PPSSPP, rgba_to_png, FB_SIZE, FB_ADDRS  # noqa: E402

RAM0, RAMSZ = 0x08800000, 0x01800000
BOTOES = {"circle", "cross", "square", "triangle", "start", "select", "up", "down", "left", "right",
          "ltrigger", "rtrigger", "home"}


class Servidor:
    def __init__(self, p, out):
        self.p, self.out = p, out
        (out / "capturas").mkdir(parents=True, exist_ok=True)
        self.logf = open(out / "log_comandos.txt", "a", encoding="utf-8")
        self.segurando = {}

    def log(self, *x):
        self.logf.write(time.strftime("%H:%M:%S ") + " ".join(map(str, x)) + "\n")
        self.logf.flush()

    def ram(self):
        self.p.pause()
        try:
            return self.p.dump_ram(RAM0, RAMSZ)
        finally:
            self.p.resume()

    def shot(self, nome):
        self.p.pause()
        try:
            fbs = [self.p.read(a, FB_SIZE) for a in FB_ADDRS]
        finally:
            self.p.resume()
        res = {}
        for suf, fb in zip("ab", fbs):
            f = self.out / "capturas" / f"{nome}_{suf}.png"
            f.write_bytes(rgba_to_png(fb))
            res[suf] = str(f)
        return res

    def cmd(self, linha):
        a = linha.split()
        c = a[0]
        if c == "press":
            self.p.press(a[1], int(a[2]) if len(a) > 2 else 4)
            return "ok"
        if c == "hold":
            self.segurando = {b: True for b in a[1].split(",")}
            self.p.hold(self.segurando)
            return "ok"
        if c == "release":
            self.p.hold({b: False for b in self.segurando})
            self.segurando = {}
            return "ok"
        if c == "wait":
            time.sleep(float(a[1]))
            return "ok"
        if c == "shot":
            return self.shot(a[1])
        if c == "find":
            t = linha.split(" ", 1)[1]
            return self.ram().count(t.encode("utf-16-le"))
        if c == "findall":
            r = self.ram()
            return {t: r.count(t.encode("utf-16-le")) for t in linha.split(" ", 1)[1].split("|")}
        if c == "until":
            texto, maxs = a[1], float(a[2])
            btn = a[3] if len(a) > 3 else "circle"
            iv = float(a[4]) if len(a) > 4 else 1.0
            minc = int(a[5]) if len(a) > 5 else 1
            alvo = texto.encode("utf-16-le")
            t0, n = time.time(), 0
            while time.time() - t0 < maxs:
                if self.ram().count(alvo) >= minc:
                    return {"achou": True, "apertos": n, "seg": round(time.time() - t0, 1)}
                if btn != "none":
                    self.p.press(btn, 3)
                n += 1
                time.sleep(iv)
            return {"achou": False, "apertos": n}
        if c == "apishot":   # captura pela API (renderização por hardware; resolução interna) -> capturas/NOME_api.png
            png, w, h = self.p.screenshot_png()
            f = self.out / "capturas" / f"{a[1]}_api.png"
            f.write_bytes(png)
            return {"arq": str(f), "w": w, "h": h}
        if c == "pause":
            self.p.pause()
            return "ok"
        if c == "resume":
            self.p.resume()
            return "ok"
        if c == "apirender":  # buffer de renderização atual (hardware) via gpu.buffer.renderColor -> NOME_render.png
            import base64
            self.p.pause()
            try:
                m = self.p.request("gpu.buffer.renderColor", type="uri")
            finally:
                self.p.resume()
            f = self.out / "capturas" / f"{a[1]}_render.png"
            f.write_bytes(base64.b64decode(m["uri"].split(",", 1)[1]))
            return {"arq": str(f), "w": m.get("width"), "h": m.get("height")}
        if c == "req":       # req EVENTO {json}
            ev, js = (linha.split(" ", 2) + ["{}"])[1:3]
            return self.p.request(ev, **json.loads(js))
        if c == "findbytes":
            alvo, r, res, i = bytes.fromhex(a[1]), self.ram(), [], -1
            while len(res) < 20:
                i = r.find(alvo, i + 1)
                if i < 0:
                    break
                res.append(hex(RAM0 + i))
            return res
        if c == "dump":   # dump ADDR SIZE NOME -> <saida>/dumps/NOME.bin
            d = self.out / "dumps"
            d.mkdir(exist_ok=True)
            (d / f"{a[3]}.bin").write_bytes(self.p.read(int(a[1], 0), int(a[2], 0)))
            return str(d / f"{a[3]}.bin")
        if c == "read":
            return self.p.read(int(a[1], 0), int(a[2], 0)).hex()
        if c == "write":
            self.log("WRITE_RAM", a[1], a[2])
            self.p.write(int(a[1], 0), bytes.fromhex(a[2]))
            return "ok"
        if c == "piloto":    # piloto PLANO.json -> ferramentas/ppsspp/piloto.py (08/12/2026; só botões e leitura de RAM)
            import importlib
            import piloto
            importlib.reload(piloto)
            return piloto.rodar(self, a[1])
        if c in ("salvar", "carregar"):
            # 12/12/2026 (pedido do Mike "otimização da validação das rotas"): SAVE DO PRÓPRIO JOGO (START → Save → espaço; no título:
            # Continue → espaço), pela sequência mapeada em ferramentas/ppsspp/checkpoint.py. Só D1 (NPJH50568; oráculo 0x08B0D1E8,
            # cena 0x08B0D1E4). Devolve a cena/bloco antes e depois, para conferência (nada é escrito na RAM).
            import checkpoint
            def pos():
                return {"cena": struct.unpack("<I", self.p.read(0x08B0D1E4, 4))[0],
                        "bloco": struct.unpack("<I", self.p.read(0x08B0D1E8, 4))[0]}
            slot = int(a[1])
            antes = pos()
            if c == "salvar":
                mudou = checkpoint.salvar(self.p, slot)
                r = {"slot": slot, "mudou": mudou, "antes": antes, "depois": pos(), "diag": dict(checkpoint.ULTIMO)}
            else:
                checkpoint.carregar(self.p, slot)
                r = {"slot": slot, "antes": antes, "depois": pos()}
            self.log(c.upper(), json.dumps(r))
            return r
        if c == "scan32":    # scan32 VALOR [INICIO FIM] -> endereços alinhados com esse u32 (guarda para filter32)
            v = struct.pack("<I", int(a[1], 0))
            lo = int(a[2], 0) if len(a) > 2 else RAM0
            hi = int(a[3], 0) if len(a) > 3 else RAM0 + RAMSZ
            r = self.ram()[lo - RAM0:hi - RAM0]
            self.cands = [lo + i for i in range(0, len(r) - 3, 4) if r[i:i + 4] == v]
            return {"n": len(self.cands), "primeiros": [hex(x) for x in self.cands[:20]]}
        if c == "filter32":  # filter32 VALOR -> mantém só os candidatos do scan32 com esse u32 agora
            v = int(a[1], 0)
            r = self.ram()
            self.cands = [x for x in self.cands if struct.unpack_from("<I", r, x - RAM0)[0] == v]
            return {"n": len(self.cands), "primeiros": [hex(x) for x in self.cands[:20]]}
        if c == "status":
            return {"cpu": self.p.request("cpu.status"), "game": self.p.request("game.status")}
        raise ValueError("comando desconhecido: " + c)

    def laco(self):
        d = self.out / "cmd"
        d.mkdir(exist_ok=True)
        (self.out / "PRONTO").write_text(time.strftime("%Y-%m-%d %H:%M:%S"))
        self.log("servidor pronto")
        while True:
            pend = sorted(f for f in d.glob("*.txt") if not f.with_suffix(".json").exists())
            if not pend:
                time.sleep(0.2)
                continue
            f = pend[0]
            res = []
            sair = False
            for linha in f.read_text(encoding="utf-8").splitlines():
                linha = linha.strip()
                if not linha:
                    continue
                if linha == "quit":
                    sair = True
                    break
                try:
                    r = self.cmd(linha)
                    res.append({"cmd": linha, "ok": True, "res": r})
                except Exception as e:  # noqa: BLE001
                    res.append({"cmd": linha, "ok": False, "erro": repr(e), "tb": traceback.format_exc()[-800:]})
                self.log(linha, "->", json.dumps(res[-1].get("res", res[-1].get("erro")), ensure_ascii=False)[:300])
            f.with_suffix(".json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
            if sair:
                self.log("quit")
                return


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porta", type=int, required=True)
    ap.add_argument("--saida", required=True)
    a = ap.parse_args()
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    p = PPSSPP(a.porta)
    Servidor(p, out).laco()


if __name__ == "__main__":
    main()
