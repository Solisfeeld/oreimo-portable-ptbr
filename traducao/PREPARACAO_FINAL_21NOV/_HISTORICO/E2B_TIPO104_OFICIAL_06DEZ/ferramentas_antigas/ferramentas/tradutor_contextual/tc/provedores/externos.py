"""Provedores opcionais (NÃO testados nesta máquina: exigem chave ou servidor que não estão configurados).

* DeepL API (paga/limitada; texto enviado à DeepL). Usa o campo `context` documentado (não traduzido e não cobrado)
  para falante/ouvinte/gêneros/referências/glossário em texto livre, e `tag_handling=xml` para as tags <fN>.
  Glossário nativo NÃO é usado: a documentação consultada lista pares de glossário sem português; confirmar com
  GET /v2/glossary-language-pairs antes de ativar.
* LibreTranslate (local ou remoto). A API /translate só recebe o texto: falante, gênero, contexto, EN/ES e
  glossário NÃO chegam ao mecanismo. JA→PT é feito via inglês (pivô do Argos).
"""
from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

from .. import prompt
from .base import Capacidades, ErroProvedor, Provedor, Resposta


def _post(url: str, corpo: dict, cabecalhos: dict, tempo: float = 60) -> dict:
    req = urllib.request.Request(url, json.dumps(corpo).encode(), {"Content-Type": "application/json", **cabecalhos})
    try:
        with urllib.request.urlopen(req, timeout=tempo) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise ErroProvedor(f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:300]}",
                           transitoria=e.code in (429, 500, 502, 503, 504, 529)) from None
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        raise ErroProvedor(f"servidor inacessível: {e}") from None


class DeepL(Provedor):
    nome = "deepl"
    capacidades = Capacidades(local=False, contexto="parcial", glossario="prompt", custo="pago por caractere "
                              "(plano Free com cota mensal)", testado=False)

    def __init__(self, modelo: str | None = None, chave_env: str = "DEEPL_API_KEY", **opcoes):
        super().__init__(modelo or "quality_optimized", **opcoes)
        self.chave = os.environ.get(chave_env, "")
        self.url = opcoes.get("url") or ("https://api-free.deepl.com" if self.chave.endswith(":fx")
                                         else "https://api.deepl.com")

    def disponivel(self):
        if not self.chave:
            return False, "DEEPL_API_KEY não definida (provedor externo; envia o texto à DeepL)"
        return True, f"DeepL em {self.url} (não testado nesta instalação)"

    def traduzir(self, unidade, estilo: str = "", correcao: str | None = None, receita: str | None = None,
                 fonte: str | None = None) -> Resposta:
        ctx, campos = prompt.contexto_texto(unidade, estilo, receita or "completo")
        corpo = {"text": [fonte if fonte is not None else unidade.fonte_modelo], "source_lang": "JA", "target_lang": "PT-BR", "context": ctx,
                 "tag_handling": "xml", "model_type": self.modelo, "split_sentences": "nonewlines"}
        t0 = time.time()
        r = _post(self.url + "/v2/translate", corpo, {"Authorization": f"DeepL-Auth-Key {self.chave}"})
        texto = r["translations"][0]["text"]
        return Resposta(texto, ["jp", "contexto(campo context)"] + campos,
                        {"segundos": round(time.time() - t0, 2), "model_type_used": r["translations"][0].get("model_type_used")})


class LibreTranslate(Provedor):
    nome = "libretranslate"
    capacidades = Capacidades(local=True, contexto="nenhum", glossario="nenhum", custo="gratuito (servidor próprio)",
                              testado=False)

    def __init__(self, modelo: str | None = None, url: str = "http://127.0.0.1:5000", alvo: str = "pt", **opcoes):
        super().__init__(modelo or "argos", **opcoes)
        self.url, self.alvo = url.rstrip("/"), alvo
        self.chave = os.environ.get("LIBRETRANSLATE_API_KEY", "")

    def disponivel(self):
        try:
            with urllib.request.urlopen(self.url + "/languages", timeout=5) as r:
                langs = json.load(r)
        except Exception as e:  # noqa: BLE001
            return False, f"LibreTranslate inacessível em {self.url}: {e}"
        ja = next((x for x in langs if x["code"] == "ja"), None)
        if not ja or self.alvo not in ja.get("targets", []):
            return False, f"LibreTranslate ativo, mas sem par ja→{self.alvo}"
        return True, f"LibreTranslate em {self.url} (só texto; sem contexto/glossário; não testado nesta instalação)"

    def traduzir(self, unidade, estilo: str = "", correcao: str | None = None, receita: str | None = None,
                 fonte: str | None = None) -> Resposta:
        corpo = {"q": fonte if fonte is not None else unidade.fonte_modelo, "source": "ja", "target": self.alvo, "format": "html"}
        if self.chave:
            corpo["api_key"] = self.chave
        t0 = time.time()
        r = _post(self.url + "/translate", corpo, {})
        return Resposta(r.get("translatedText", ""), ["jp"], {"segundos": round(time.time() - t0, 2)})
