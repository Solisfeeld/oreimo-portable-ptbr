from .base import Capacidades, ErroProvedor, Provedor, Resposta  # noqa: F401
from .externos import DeepL, LibreTranslate
from .ollama import Ollama
from .simulado import Simulado, SimuladoConversa  # noqa: F401

PROVEDORES = {"ollama": Ollama, "deepl": DeepL, "libretranslate": LibreTranslate, "simulado": Simulado}


def criar(nome: str, modelo: str | None = None, **opcoes) -> Provedor:
    try:
        cls = PROVEDORES[nome]
    except KeyError:
        raise ValueError(f"provedor desconhecido: {nome} (disponíveis: {', '.join(PROVEDORES)})") from None
    return cls(modelo, **opcoes)
