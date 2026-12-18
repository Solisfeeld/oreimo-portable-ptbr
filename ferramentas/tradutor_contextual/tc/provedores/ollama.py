"""Provedor local: servidor Ollama (HTTP em 127.0.0.1; nada sai da máquina). Só biblioteca padrão."""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.request

from .. import prompt
from .base import Capacidades, ErroProvedor, Provedor, Resposta


class Ollama(Provedor):
    nome = "ollama"
    capacidades = Capacidades(local=True, contexto="completo", glossario="prompt", custo="gratuito (local)",
                              testado=True)

    def __init__(self, modelo: str | None = None, url: str = "http://127.0.0.1:11434", formato: str | None = None,
                 temperatura: float = 0.0, num_ctx: int = 4096, seed: int = 42, tempo_limite: float = 600,
                 keep_alive: str = "10m", max_tokens: int = 512, receita: str | None = None, **opcoes):
        super().__init__(modelo or "translategemma:4b", **opcoes)
        self.url = url.rstrip("/")
        self.formato = formato or ("translategemma" if "translategemma" in self.modelo else "chat")
        self.temperatura, self.num_ctx, self.seed = temperatura, num_ctx, seed
        self.tempo_limite, self.keep_alive, self.max_tokens = tempo_limite, keep_alive, max_tokens
        self.receita = receita or prompt.RECEITA_PADRAO

    def _req(self, caminho: str, corpo: dict | None = None, tempo: float = 10):
        dados = json.dumps(corpo).encode() if corpo is not None else None
        req = urllib.request.Request(self.url + caminho, dados, {"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=tempo) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            corpo_erro = e.read().decode("utf-8", "replace")[:300]
            raise ErroProvedor(f"Ollama HTTP {e.code}: {corpo_erro}", transitoria=e.code >= 500) from None
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            raise ErroProvedor(f"Ollama inacessível em {self.url}: {e}", transitoria=True) from None

    def disponivel(self) -> tuple[bool, str]:
        try:
            v = self._req("/api/version")
            tags = self._req("/api/tags")
        except ErroProvedor as e:
            return False, str(e) + " (iniciar: ./ollama_local.sh iniciar)"
        nomes = {m["name"] for m in tags.get("models", [])}
        alvo = self.modelo if ":" in self.modelo else self.modelo + ":latest"
        if alvo not in nomes:
            return False, f"Ollama {v.get('version')} ativo, mas o modelo {self.modelo} não está baixado " \
                          f"(./ollama_local.sh baixar {self.modelo}); disponíveis: {sorted(nomes) or 'nenhum'}"
        return True, f"Ollama {v.get('version')} em {self.url}, modelo {self.modelo} (formato de prompt {self.formato})"

    def conversar(self, msgs: list[dict], esquema: dict | None = None) -> Resposta:
        """Chamada genérica (rascunho EN→PT e revisão). `esquema` = saída JSON estruturada do Ollama."""
        corpo = {"model": self.modelo, "messages": msgs, "stream": False, "keep_alive": self.keep_alive,
                 "options": {"temperature": self.temperatura, "num_ctx": self.num_ctx, "seed": self.seed,
                             "num_predict": self.max_tokens}}
        if esquema:
            corpo["format"] = esquema
        if self.opcoes.get("think") is not None:
            corpo["think"] = bool(self.opcoes["think"])
        t0 = time.time()
        r = self._req("/api/chat", corpo, self.tempo_limite)
        texto = (r.get("message") or {}).get("content", "")
        meta = {"segundos": round(time.time() - t0, 2), "tokens_prompt": r.get("prompt_eval_count"),
                "tokens_saida": r.get("eval_count"), "done_reason": r.get("done_reason"), "modelo": self.modelo}
        if r.get("done_reason") == "length":
            raise ErroProvedor("resposta truncada (num_predict esgotado)", transitoria=False)
        if (r.get("prompt_eval_count") or 0) >= self.num_ctx:
            raise ErroProvedor("prompt excedeu num_ctx (contexto truncado pelo servidor)", transitoria=False)
        return Resposta(texto, [], meta)

    def traduzir(self, unidade, estilo: str = "", correcao: str | None = None, receita: str | None = None,
                 fonte: str | None = None) -> Resposta:
        rec = receita or self.receita
        msgs, campos = prompt.montar(unidade, self.formato, estilo, correcao, rec, fonte)
        corpo = {"model": self.modelo, "messages": msgs, "stream": False, "keep_alive": self.keep_alive,
                 "options": {"temperature": self.temperatura, "num_ctx": self.num_ctx, "seed": self.seed,
                             "num_predict": self.max_tokens}}
        if self.opcoes.get("think") is not None:
            corpo["think"] = bool(self.opcoes["think"])
        t0 = time.time()
        r = self._req("/api/chat", corpo, self.tempo_limite)
        texto = (r.get("message") or {}).get("content", "")
        meta = {"segundos": round(time.time() - t0, 2), "tokens_prompt": r.get("prompt_eval_count"),
                "tokens_saida": r.get("eval_count"), "done_reason": r.get("done_reason"),
                "formato": self.formato, "receita": rec, "num_ctx": self.num_ctx,
                "temperatura": self.temperatura, "seed": self.seed}
        if r.get("done_reason") == "length":
            raise ErroProvedor("resposta truncada (num_predict esgotado)", transitoria=False)
        if (r.get("prompt_eval_count") or 0) >= self.num_ctx:
            raise ErroProvedor("prompt excedeu num_ctx (contexto truncado pelo servidor)", transitoria=False)
        return Resposta(texto, campos, meta)
