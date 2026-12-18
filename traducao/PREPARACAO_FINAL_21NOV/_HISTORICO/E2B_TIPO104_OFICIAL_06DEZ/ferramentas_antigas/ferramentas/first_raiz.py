"""Mecanismo de integração (preparado em 18/11; DESLIGADO por padrão — só age com as opções do construir.py):

* `--first-png CHAVE=PNG`: troca uma textura dentro do first.dat (GPDA, como o RES.DAT; ex.: "logo/tt_cesa.gim", o aviso
  de créditos) pelo PNG, codificado no formato GIM da entrada original (mesmo caminho de imagens_pt: _formatos → encode_to_gim
  → _trocar, que reconstrói só os GPDAs que mudam);
* `--raiz-iso CAMINHO=ARQ`: substitui um arquivo da ISO fora do RES.DAT (ex.: /PSP_GAME/ICON0.PNG, /PSP_GAME/PIC1.PNG);
  confere que o arquivo original existe na ISO-base e, para PNG, que o tamanho em pixels é o mesmo do original extraído.

Sem as opções, o construtor se comporta exatamente como antes (nenhuma ISO entregue muda).
Teste: python3 testes/teste_first_raiz.py
"""
from pathlib import Path

import imagens_pt
from imagens_pt import _chave, _formatos, _trocar
from oreimo_core.scene_images import encode_to_gim

ROOT = Path(__file__).resolve().parent.parent


def pares(lista):
    """["A=B", ...] -> {A: Path(B)} (o arquivo precisa existir)"""
    out = {}
    for item in lista or []:
        if "=" not in item:
            raise SystemExit(f"esperado CHAVE=ARQUIVO: {item!r}")
        k, v = item.split("=", 1)
        p = Path(v)
        if not p.is_file():
            raise SystemExit(f"arquivo não encontrado: {p}")
        out[k.strip()] = p
    return out


def trocar_first(first: bytes, novos_png: dict) -> tuple[bytes, list]:
    """-> (first.dat novo, caminhos trocados). Erro se uma chave não existir no first.dat ou não for usada."""
    if not novos_png:
        return first, []
    fmt = _formatos(first, set(novos_png))
    faltam = sorted(set(novos_png) - set(fmt))
    if faltam:
        raise KeyError(f"texturas sem original no first.dat: {faltam}")
    gims = {}
    for k, p in novos_png.items():
        g, aviso = encode_to_gim(Path(p).read_bytes(), fmt[k])
        if aviso:
            raise ValueError(f"{k}: o PNG precisou de quantização na codificação ({aviso}) — entregar já em ≤ 256 cores")
        gims[k] = g
    rep = []
    novo = _trocar(first, gims, "", rep)
    usadas = {_chave(c, gims) for c in rep}
    if set(gims) - usadas:
        raise KeyError(f"chaves não usadas no first.dat: {sorted(set(gims) - usadas)}")
    return novo, rep


def raiz(novos: dict, iso_base, extraido: Path | None = None) -> dict:
    """{caminho na ISO: bytes} conferidos (o arquivo existe na ISO-base; PNG com o mesmo tamanho do original extraído)"""
    import isofs
    out = {}
    for caminho, p in novos.items():
        if not caminho.startswith("/PSP_GAME/"):
            raise SystemExit(f"caminho da ISO inesperado: {caminho}")
        isofs.find(str(iso_base), caminho)                      # erro se não existir na ISO-base
        dados = Path(p).read_bytes()
        if caminho.upper().endswith(".PNG"):
            from PIL import Image
            novo = Image.open(p)
            if extraido is not None and (extraido / Path(caminho).name).exists():
                orig = Image.open(extraido / Path(caminho).name)
                if novo.size != orig.size:
                    raise ValueError(f"{caminho}: {novo.size} ≠ original {orig.size}")
        out[caminho] = dados
    return out
