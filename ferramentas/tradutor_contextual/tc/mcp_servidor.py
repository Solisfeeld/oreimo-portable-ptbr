"""Servidor MCP (stdio, JSON-RPC 2.0) opcional: só CONTROLA o tradutor. Biblioteca padrão.

As traduções são feitas pelo processo `tradutor.py traduzir` com o provedor configurado (Ollama local por padrão);
o cliente MCP (ex.: Claude Code) nunca gera traduções por aqui. Caminhos ficam restritos a TRADUTOR_RAIZ
(padrão: raiz do projeto).

Registro no Claude Code:
  claude mcp add tradutor-contextual -- python3 /CAMINHO/ferramentas/tradutor_contextual/tc/mcp_servidor.py
"""
from __future__ import annotations

import contextlib
import fcntl
import io
import json
import os
import signal
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from tc import __version__, cli, processador  # noqa: E402

RAIZ = Path(os.environ.get("TRADUTOR_RAIZ", AQUI.parents[2])).resolve()
TRADUTOR = AQUI.parent / "tradutor.py"
PROTOCOLO = "2025-06-18"


def _caminho(x: str, existe: bool = False) -> Path:
    p = Path(x)
    p = (p if p.is_absolute() else RAIZ / p).resolve()
    if RAIZ not in (p, *p.parents):
        raise ValueError(f"caminho fora de {RAIZ}: {p}")
    if existe and not p.exists():
        raise ValueError(f"arquivo inexistente: {p}")
    return p


def _cli(argv: list[str]) -> str:
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        try:
            rc = cli.main(argv)
        except SystemExit as e:
            rc = e.code
    return buf.getvalue() + (f"\n(código de saída {rc})" if rc else "")


def _em_execucao(saida: Path) -> int | None:
    lock = processador.caminhos(saida)["lock"]
    if not lock.exists():
        return None
    fd = os.open(lock, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_SH | fcntl.LOCK_NB)
        fcntl.flock(fd, fcntl.LOCK_UN)
        return None
    except BlockingIOError:
        txt = lock.read_text().strip()
        return int(txt) if txt.isdigit() else -1
    finally:
        os.close(fd)


# ---------------------------------------------------------------- ferramentas
def t_estado(a):
    saida = f"tradutor contextual {__version__}; raiz {RAIZ}\n" + _cli(["provedores"])
    if a.get("saida"):
        pid = _em_execucao(_caminho(a["saida"]))
        saida += f"\nexecução em andamento nesta saída: {'sim (pid %s)' % pid if pid else 'não'}"
    return saida


def t_inspecionar(a):
    argv = ["inspecionar", str(_caminho(a["entrada"], True))]
    if a.get("mostrar_pedido"):
        argv += ["--mostrar-pedido", a["mostrar_pedido"]]
    return _cli(argv)


def t_iniciar_lote(a):
    ent, sai = _caminho(a["entrada"], True), _caminho(a["saida"])
    if ent == sai:
        raise ValueError("a saída não pode ser a entrada")
    if sai.suffix.lower() != ".tsv":
        raise ValueError("a saída deve ser um .tsv")
    if _em_execucao(sai):
        raise ValueError("já há uma execução nesta saída")
    argv = [sys.executable, str(TRADUTOR), "traduzir", str(ent), "--saida", str(sai)]
    for k in ("limite", "modelo", "provedor", "perfil", "cenas", "estrategia", "receita", "revisao"):
        if a.get(k) is not None:
            argv += [f"--{k}", str(_caminho(a[k], True) if k == "cenas" else a[k])]
    if a.get("caixas_oreimo"):
        argv.append("--caixas-oreimo")
    sai.parent.mkdir(parents=True, exist_ok=True)
    log = sai.with_name(sai.name + ".execucao.log")
    with open(log, "a", encoding="utf-8") as f:
        p = subprocess.Popen(argv, stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                             start_new_session=True, cwd=str(RAIZ))
    return f"lote iniciado (pid {p.pid}); acompanhe com `progresso`; log: {log}\ncomando: {' '.join(argv)}"


def t_parar(a):
    pid = _em_execucao(_caminho(a["saida"]))
    if not pid or pid < 0:
        return "nenhuma execução em andamento nesta saída"
    os.kill(pid, signal.SIGINT)   # o processador grava a saída e o checkpoint antes de sair
    return f"sinal de interrupção enviado ao pid {pid}; o que já foi traduzido está no checkpoint"


def t_progresso(a):
    sai = _caminho(a["saida"])
    pid = _em_execucao(sai)
    return _cli(["progresso", "--saida", str(sai)]) + f"\nem execução: {'sim (pid %s)' % pid if pid else 'não'}"


def t_resultados(a):
    argv = ["mostrar", "--saida", str(_caminho(a["saida"], True)), "--max", str(a.get("max", 20))]
    if a.get("estado"):
        argv += ["--estado", a["estado"]]
    if a.get("cena"):
        argv += ["--cena", a["cena"]]
    return _cli(argv)


def t_validar(a):
    argv = ["validar", "--saida", str(_caminho(a["saida"], True))]
    if a.get("caixas_oreimo"):
        argv.append("--caixas-oreimo")
    return _cli(argv)


def t_caminhos(a):
    c = processador.caminhos(_caminho(a["saida"]))
    linhas = [f"{k}: {v} {'(existe)' if v.exists() else '(ainda não existe)'}" for k, v in c.items()]
    log = c["saida"].with_name(c["saida"].name + ".execucao.log")
    return "\n".join(linhas + [f"log: {log}"])


_S = {"type": "string"}
FERRAMENTAS = {
    "estado": (t_estado, "Provedores configurados, disponibilidade e (opcional) se há execução numa saída.",
               {"saida": _S}, []),
    "inspecionar": (t_inspecionar, "Colunas, perfil detectado e contagens de uma planilha; opcionalmente mostra o "
                    "pedido exato que seria enviado ao provedor para uma unidade (CENA|IDX).",
                    {"entrada": _S, "mostrar_pedido": _S}, ["entrada"]),
    "iniciar_lote": (t_iniciar_lote, "Inicia em segundo plano a tradução de um lote pelo provedor configurado "
                     "(não pelo cliente MCP). A entrada nunca é alterada; retoma do checkpoint se já existir.",
                     {"entrada": _S, "saida": _S, "limite": {"type": "integer"}, "modelo": _S, "provedor": _S,
                      "perfil": _S, "cenas": _S, "caixas_oreimo": {"type": "boolean"},
                      "estrategia": {"type": "string", "enum": ["direta", "en_pt_revisao_jp"]},
                      "receita": _S, "revisao": {"type": "string", "enum": ["sempre", "condicional"]}},
                     ["entrada", "saida"]),
    "parar": (t_parar, "Interrompe com segurança a execução numa saída (grava checkpoint e TSV).", {"saida": _S},
              ["saida"]),
    "progresso": (t_progresso, "Cobertura, pendências e se a execução está ativa.", {"saida": _S}, ["saida"]),
    "resultados": (t_resultados, "Lista unidades processadas (JP/EN/PT/avisos/motivo).",
                   {"saida": _S, "estado": {"type": "string", "enum": ["traduzida", "pendente"]}, "cena": _S,
                    "max": {"type": "integer"}}, ["saida"]),
    "validar": (t_validar, "Confere a saída contra a entrada: ids, ordem, colunas não editáveis, códigos, "
                "checkpoint; opcionalmente avisos de caixa do jogo.", {"saida": _S, "caixas_oreimo": {"type": "boolean"}},
                ["saida"]),
    "caminhos": (t_caminhos, "Caminhos do TSV de saída, checkpoint, relatório, registro de erros e log.",
                 {"saida": _S}, ["saida"]),
}


def tratar(msg: dict) -> dict | None:
    mid, metodo, par = msg.get("id"), msg.get("method"), msg.get("params") or {}
    if mid is None:
        return None   # notificação
    try:
        if metodo == "initialize":
            res = {"protocolVersion": par.get("protocolVersion", PROTOCOLO), "capabilities": {"tools": {}},
                   "serverInfo": {"name": "tradutor-contextual", "version": __version__}}
        elif metodo == "ping":
            res = {}
        elif metodo == "tools/list":
            res = {"tools": [{"name": n, "description": d, "inputSchema": {"type": "object", "properties": props,
                                                                           "required": req}}
                             for n, (_, d, props, req) in FERRAMENTAS.items()]}
        elif metodo == "tools/call":
            nome = par.get("name")
            if nome not in FERRAMENTAS:
                return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32602, "message": f"ferramenta desconhecida: {nome}"}}
            try:
                texto, erro = FERRAMENTAS[nome][0](par.get("arguments") or {}), False
            except Exception as e:  # noqa: BLE001
                texto, erro = f"erro: {e}", True
            res = {"content": [{"type": "text", "text": texto}], "isError": erro}
        else:
            return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"método não suportado: {metodo}"}}
        return {"jsonrpc": "2.0", "id": mid, "result": res}
    except Exception as e:  # noqa: BLE001
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32603, "message": repr(e)}}


def main():
    for linha in sys.stdin:
        linha = linha.strip()
        if not linha:
            continue
        try:
            msg = json.loads(linha)
        except json.JSONDecodeError:
            resp = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "JSON inválido"}}
        else:
            resp = tratar(msg)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
