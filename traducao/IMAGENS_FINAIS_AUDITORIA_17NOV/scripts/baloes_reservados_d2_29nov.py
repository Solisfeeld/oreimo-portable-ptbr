#!/usr/bin/env python3
"""D2 — os 9 balões de réplica reservados (textos escolhidos pelo Mike, 29/11), com o MÉTODO APROVADO dos balões PT (o mesmo da Fase 14 e do
Disco 1): ferramentas/tukkomi.py da raiz isolada da F14 (sem alteração) — tukkomi.limpar() + tukkomi.desenhar_linha() (Noto Sans CJK Bold
25 px, sempre 1 linha, centro no □, linha de base fixa, contorno branco + halo verde, anel verde quando a letra sai do balão); moldes limpos
do Disco 1 (_trabalho/tukkomi da F14). Base = balão JP do D2. Saída SÓ em candidatas/d2/baloes_reservados_29nov/ (os balões aprovados, o
CANDIDATA_RECURSOS e o pt_ui da raiz F14 não são tocados). Revisão humana das falas citadas = pendência independente.
Rodar com build/fase14/raiz/build/venv/bin/python."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
R = Path("/home/mike/Documentos/Oreimo"); R14 = R / "build/fase14/raiz"
# 01/12 (origem do anel escurecido): o tukkomi da raiz F14 é a versão LEGADA (sombra composta POR CIMA do anel → anel verde escurecido →
# laranja escuro na conversão do D2). Usa-se o ferramentas/tukkomi.py corrigido (anel por cima da sombra; idêntico ao da F14 no resto).
# Reproduzir byte a byte as saídas de 29/11: OREIMO_ANEL_LEGADO=1.
sys.path.insert(0, str(R / "ferramentas"))
import tukkomi  # noqa: E402
F14 = R / "traducao/disco2/auditoria_pre_integracao/FASE14_RECURSOS_RESTANTES"; JP2 = R / "build/imagens/disco2/jp"
tukkomi.DIR = F14 / "_trabalho/tukkomi"; tukkomi._MOLDES = None
tukkomi.png_jp = lambda nome: Image.open(JP2 / f"image_tukkomi__{nome}.gim.png").convert("RGBA")
OUT = R / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/baloes_reservados_29nov"
TEXTOS = {"CKUR_0016TA": "Então tudo bem", "CKUR_0016TB": "Não é nada", "CKUR_0016TC": "É um mal-entendido!", "CKUR_0020TB": "Não vi",
          "CKUR_0020TC": "Claro", "FAYA_0005TC": "Queria ter visto", "GSEN_0001TC": "É-é que... com uma coisa daquelas...",
          "GSEN_0005TA": "Isso é um problemão!", "KIFK_0030TA": "Jogo erótico"}


def main():
    med = {}
    for nome, txt in TEXTOS.items():
        jp = tukkomi.png_jp(nome); base, faixa = tukkomi.limpar(jp); im = tukkomi.desenhar_linha(base, txt, jp)
        p = OUT / f"{nome}.gim.png"
        if p.exists():
            assert np.array_equal(np.array(Image.open(p).convert("RGBA")), np.array(im.convert("RGBA"))), f"{p} já existe com outro conteúdo"
        else:
            im.save(p); p.chmod(0o444)
        a, j, b = np.array(im.convert("RGBA")).astype(int), np.array(jp).astype(int), np.array(base).astype(int)
        tinta = (a[..., :3].mean(2) < 70) & (a[..., 3] > 200) & (np.abs(a - b).sum(-1) > 60); xs = np.where(tinta.any(0))[0]; ys = np.where(tinta.any(1))[0]
        balao = b[..., 3] >= 128; mudou = np.abs(a - j).sum(-1) > 0; fora = np.ones(mudou.shape, bool); fora[22:95] = False
        interior = np.where(balao[61])[0]
        med[nome] = dict(pt=txt, forma=tukkomi.forma(jp), tinta_x=[int(xs.min()), int(xs.max())], tinta_y=[int(ys.min()), int(ys.max())],
                         largura_tinta=int(xs.max() - xs.min() + 1), balao_x_linha61=[int(interior.min()), int(interior.max())],
                         letra_fora_do_balao_px=int((tinta & ~balao).sum()), pixels_alterados_fora_da_faixa=int((mudou & fora).sum()),
                         dimensoes=list(im.size), md5=hashlib.md5(p.read_bytes()).hexdigest(), sha256=hashlib.sha256(p.read_bytes()).hexdigest())
        print(nome, txt, "| tinta", med[nome]["tinta_x"], "larg", med[nome]["largura_tinta"], "| balão", med[nome]["balao_x_linha61"], "| fora do balão", med[nome]["letra_fora_do_balao_px"], "| fora da faixa", med[nome]["pixels_alterados_fora_da_faixa"])
    (OUT / "medidas.json").write_text(json.dumps(med, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
