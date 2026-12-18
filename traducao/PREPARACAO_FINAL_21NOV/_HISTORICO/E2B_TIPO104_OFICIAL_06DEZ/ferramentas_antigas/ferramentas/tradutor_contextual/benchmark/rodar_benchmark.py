#!/usr/bin/env python3
"""Roda o benchmark de fidelidade com o modelo REAL em várias receitas e mede tempo e memória.

  python3 ferramentas/tradutor_contextual/benchmark/rodar_benchmark.py --receitas v1 jp pers pers_glos completo
Pré-requisitos: montar_benchmark.py já executado; servidor Ollama ativo (ollama_local.sh iniciar).
Saídas: build/tradutor_contextual/benchmark/<receita>/saida.tsv (+ checkpoint, relatório, recursos.json)
        build/tradutor_contextual/benchmark/comparacao.tsv  (JP, referência, PT de cada receita, sinais, tempos)
A avaliação de SENTIDO não é automática: ver avaliacao.tsv (preenchida por um avaliador e identificada como tal).
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from tc import cli, perfis, processador  # noqa: E402
from tc.planilha import Planilha  # noqa: E402
from tc.provedores import Ollama  # noqa: E402

RAIZ = AQUI.parents[2]
BENCH = RAIZ / "build" / "tradutor_contextual" / "benchmark"


class Medidor(threading.Thread):
    """Amostra a cada 2 s: RSS do llama-server, VRAM usada, RAM disponível e swap usado."""

    def __init__(self):
        super().__init__(daemon=True)
        self.parar = False
        self.amostras = []

    @staticmethod
    def _meminfo():
        d = {}
        for lin in open("/proc/meminfo"):
            k, v = lin.split(":")
            d[k] = int(v.split()[0]) // 1024
        return d

    def run(self):
        while not self.parar:
            try:
                rss = subprocess.run(["ps", "-C", "llama-server", "-o", "rss="], capture_output=True, text=True).stdout
                rss_mb = sum(int(x) for x in rss.split()) // 1024
                vram = subprocess.run(["nvidia-smi", "--query-gpu=memory.used", "--format=csv,noheader,nounits"],
                                      capture_output=True, text=True).stdout.strip()
                m = self._meminfo()
                self.amostras.append({"rss_mb": rss_mb, "vram_mb": int(vram or 0), "ram_disp_mb": m["MemAvailable"],
                                      "swap_usado_mb": m["SwapTotal"] - m["SwapFree"]})
            except Exception:  # noqa: BLE001
                pass
            time.sleep(2)

    def resumo(self):
        a = self.amostras
        if not a:
            return {}
        return {"rss_llama_max_mb": max(x["rss_mb"] for x in a), "vram_max_mb": max(x["vram_mb"] for x in a),
                "ram_disponivel_min_mb": min(x["ram_disp_mb"] for x in a),
                "swap_usado_max_mb": max(x["swap_usado_mb"] for x in a), "amostras": len(a)}


def rodar(receita: str, modelo: str, opcoes_ollama: dict, extra: dict) -> dict:
    cfg = cli.carregar_config(None)
    args = argparse.Namespace(glossario=None, sem_glossario=False, estilo=None)
    gloss = cli.glossario_de(args, cfg)
    estilo = cli.estilo_de(args, cfg)
    dest = BENCH / extra.get("nome", receita)
    sai = dest / "saida.tsv"
    ent = Path(extra["entrada"]) if extra.get("entrada") else BENCH / "entrada.tsv"
    perf = perfis.obter(None, Planilha.ler(ent).cabecalho)
    prov = Ollama(modelo, receita=receita, **opcoes_ollama)
    rev = None
    if extra.get("estrategia") == "en_pt_revisao_jp":
        rc = dict(cfg.get("revisor") or {})
        rc.pop("provedor", None)
        if extra.get("revisor_think") is not None:
            rc["think"] = extra["revisor_think"]
            if rc["think"]:
                rc["max_tokens"] = max(rc.get("max_tokens", 900), 4000)   # o raciocínio também consome tokens
                rc["num_ctx"] = max(rc.get("num_ctx", 4096), 8192)
        rev = Ollama(extra.get("revisor_modelo") or rc.pop("modelo", "qwen3:8b"), **{k: v for k, v in rc.items() if k != "modelo"})
        okr, msgr = rev.disponivel()
        if not okr:
            sys.exit(msgr)
    ok, msg = prov.disponivel()
    if not ok:
        sys.exit(msg)
    opc = processador.Opcoes(estilo=estilo, receita=receita, tamanho_lote=10, limite=extra.get("limite"),
                             blocos=extra.get("blocos", "segmentar"), filtro=extra.get("filtro"),
                             segmento_com_linha=extra.get("segmento_com_linha", True),
                             estrategia=extra.get("estrategia", "direta"), revisao=extra.get("revisao", "sempre"),
                             verificar=tuple(extra.get("verificar", ("heuristicas",))))
    med = Medidor()
    med.start()
    t0 = time.time()
    res = processador.processar(ent, sai, perf, prov, gloss, opc, revisor=rev,
                                ao_progredir=lambda k, n, u, r: print(f"  [{receita} {k}/{n}] {u.chave} {r['status']}",
                                                                       flush=True))
    dur = time.time() - t0
    if res.interrompido:
        med.parar = True
        sys.exit(f"receita {receita} interrompida; o checkpoint permite retomar (rode de novo a mesma receita)")
    med.parar = True
    med.join()
    ck = processador.Checkpoint(str(sai) + ".checkpoint.jsonl")
    tempos = [r["meta"]["segundos"] for r in ck.registros.values() if r.get("meta")]
    log = (RAIZ / "build" / "ollama" / "serve.log").read_text(encoding="utf-8", errors="replace")
    import re as _re
    camadas = _re.findall(r"offloaded (\d+/\d+) layers to GPU", log)
    rec = {"receita": receita, "nome": extra.get("nome", receita), "modelo": modelo, "opcoes_ollama": opcoes_ollama,
           "estrategia": opc.estrategia, "revisor": rev.identificacao() if rev else None, "revisao": opc.revisao,
           "blocos": opc.blocos, "processadas": res.processadas, "traduzidas": res.traduzidas,
           "pendentes": res.pendentes, "duracao_total_s": round(dur, 1),
           "media_s_por_unidade": round(sum(tempos) / len(tempos), 2) if tempos else None,
           "recursos": med.resumo(), "camadas_gpu_ultima_carga": camadas[-1] if camadas else None,
           "servidor_env": {k: os.environ.get(k) for k in ("OLLAMA_FLASH_ATTENTION", "OLLAMA_KV_CACHE_TYPE")}}
    (dest / "recursos.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(rec, ensure_ascii=False))
    return rec


def comparar(nomes: list[str]) -> Path:
    ent = Planilha.ler(BENCH / "entrada.tsv")
    ref = Planilha.ler(BENCH / "referencia.tsv")
    regs = {n: processador.Checkpoint(BENCH / n / "saida.tsv.checkpoint.jsonl").registros for n in nomes}
    cab = ["cena", "idx", "categorias", "jp", "en", "pt_referencia", "estado_ref"]
    for n in nomes:
        cab += [f"pt_{n}", f"status_{n}", f"sinais_{n}", f"seg_{n}"]
    linhas = []
    for i in range(len(ent.linhas)):
        cena, idx = ent.valor(i, "cena"), ent.valor(i, "idx")
        chave = f"{cena}|{idx}"
        lin = [cena, idx, ref.valor(i, "categorias"), ent.valor(i, "jp"), ent.valor(i, "en"),
               ref.valor(i, "pt_referencia"), ref.valor(i, "estado_ref")]
        for n in nomes:
            r = regs[n].get(chave, {})
            sinais = (r.get("verificacao") or []) + [a for a in (r.get("avisos") or []) if "omiss" in a or "acrésc" in a]
            lin += [r.get("pt", ""), r.get("status", "—") + ("" if r.get("status") != "pendente" else f" ({r.get('motivo','')[:80]})"),
                    " / ".join(sinais), str((r.get("meta") or {}).get("segundos", ""))]
        linhas.append([x.replace("\t", " ") for x in lin])
    p = Planilha(cab, linhas)
    arq = BENCH / "comparacao.tsv"
    p.salvar(arq, backups=2)
    return arq


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--receitas", nargs="+", default=["v1", "jp", "pers", "pers_glos", "completo"])
    ap.add_argument("--modelo", default="translategemma:12b")
    ap.add_argument("--num-ctx", type=int, default=4096)
    ap.add_argument("--sufixo", default="", help="sufixo do nome da pasta (ex.: _ctx2048)")
    ap.add_argument("--blocos", default="segmentar", choices=["segmentar", "tags"])
    ap.add_argument("--so-comparar", nargs="*", help="só gera comparacao.tsv para estas pastas")
    ap.add_argument("--limite", type=int, help="só as N primeiras unidades (teste de desempenho)")
    ap.add_argument("--chave", action="append", help="só estas unidades (CENA|IDX)")
    ap.add_argument("--segmento-sem-linha", action="store_true", help="segmentos de bloco sem a linha inteira")
    ap.add_argument("--estrategia", default="direta", choices=["direta", "en_pt_revisao_jp"])
    ap.add_argument("--revisao", default="sempre", choices=["sempre", "condicional"])
    ap.add_argument("--entrada", help="TSV de entrada (padrão: benchmark/entrada.tsv)")
    ap.add_argument("--revisor-think", choices=["sim", "nao"], help="modo de raciocínio do revisor (qwen3)")
    ap.add_argument("--reiniciar", action="store_true",
                    help="reinicia o servidor Ollama local antes de cada receita (memória limpa; medição comparável)")
    a = ap.parse_args()
    if a.so_comparar:
        print(comparar(a.so_comparar))
        return
    script = AQUI.parent / "ollama_local.sh"
    for r in a.receitas:
        if a.reiniciar:
            subprocess.run([str(script), "parar"], check=False)
            time.sleep(3)
            subprocess.run([str(script), "iniciar"], check=True)
        rodar(r, a.modelo, {"num_ctx": a.num_ctx}, {"nome": r + a.sufixo, "blocos": a.blocos, "limite": a.limite,
                                                    "estrategia": a.estrategia, "revisao": a.revisao, "entrada": a.entrada,
                                                    "revisor_think": None if a.revisor_think is None else a.revisor_think == "sim",
                                                    "filtro": set(a.chave) if a.chave else None,
                                                    "segmento_com_linha": not a.segmento_sem_linha})
    print(comparar([r + a.sufixo for r in a.receitas]))


if __name__ == "__main__":
    main()
