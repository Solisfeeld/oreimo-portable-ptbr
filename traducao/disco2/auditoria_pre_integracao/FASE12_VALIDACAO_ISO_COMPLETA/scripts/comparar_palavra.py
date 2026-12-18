#!/usr/bin/env python3
"""Fase 12: desempate MÉTRICO para linha no limite da tolerância — compara a tinta da última palavra da linha com a MESMA
palavra (mesma sequência de caracteres) desenhada em outra caixa capturada (Fases 10 e 12). Mesma sequência de glifos →
mesmo perfil de colunas (a menos de deslocamento); uma letra a menos muda a largura e o perfil. Não imprime o texto.

uso: comparar_palavra.py EXECUCAO CENA BLOCO LINHA(1..3)
"""
import glob
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import medir_caixa as M  # noqa: E402

EXE = ["/home/mike/Documentos/Oreimo/testes/inspecao_f12/execucoes", "/home/mike/Documentos/Oreimo/testes/inspecao_v4_f10/execucoes"]


def recorte_palavra(caminho, texto, li, idx_palavra):
    """perfil de colunas da palavra idx_palavra (pelas posições previstas dos espaços, refinadas pelos vãos sem tinta)"""
    loc, corpo = M.osc.split_speaker(texto)
    ln = corpo.split("＿")[li]
    fala = loc is not None
    m, _ = M.mascara(caminho)
    y0, y1 = M.LINHAS_Y[li]
    col = m[y0:y1, M.X0:M.X1].sum(axis=0)
    c, k = (M.FALA[0], M.FALA[1]) if fala else M.NARR
    pal = ln.split(" ")
    pre = " ".join(pal[:idx_palavra])
    x_ini = c + k * (M.C.width(pre, False) + (6 if idx_palavra else 0)) - M.X0
    x_fim = c + k * M.C.width(" ".join(pal[:idx_palavra + 1]), False) - M.X0
    a, b = int(x_ini) - 3, int(x_fim) + 1   # fim: +1 px (a tinta acaba 2–3 px antes do avanço; o espaço tem ~4,5 px)
    seg = col[max(0, a):b].astype(float)
    nz = np.nonzero(seg)[0]
    if not len(nz):
        return None
    return seg[nz[0]:nz[-1] + 1]


def main():
    ex, cena, bloco, linha = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]) - 1
    d = json.loads(Path(EXE[0], ex, "relatorio.json").read_text(encoding="utf-8"))
    cx = next(x for x in d["caixas"] if x["cena"] == cena and x["bloco"] == bloco)
    _, corpo = M.osc.split_speaker(cx["texto"])
    ln = corpo.split("＿")[linha]
    palavra = ln.split(" ")[-1]
    alvo = recorte_palavra(Path(EXE[0], ex, "c", cx["captura"]), cx["texto"], linha, len(ln.split(" ")) - 1)
    res = []
    for base in EXE:
        for rj in glob.glob(f"{base}/*/relatorio.json"):
            dd = json.loads(Path(rj).read_text(encoding="utf-8"))
            for c in dd.get("caixas", []):
                t = c.get("texto")
                if not t or (rj.endswith(f"{ex}/relatorio.json") and c["bloco"] == bloco) or "｛" in t:
                    continue
                _, co = M.osc.split_speaker(t)
                for li, l2 in enumerate(co.split("＿")):
                    ps = l2.split(" ")
                    for j, p in enumerate(ps):
                        if p == palavra and not (j == 0 and li == 0):
                            r = recorte_palavra(Path(rj).parent / "c" / c["captura"], t, li, j)
                            if r is None:
                                continue
                            n = min(len(r), len(alvo))
                            dif = float(np.abs(r[:n] / max(r.max(), 1) - alvo[:n] / max(alvo.max(), 1)).mean())
                            res.append({"execucao": Path(rj).parent.name, "bloco": c["bloco"], "largura_outra": len(r),
                                        "largura_alvo": len(alvo), "dif_perfil": round(dif, 3)})
    print(json.dumps({"cena": cena, "bloco": bloco, "linha": linha + 1, "n_letras_ultima_palavra": len(palavra),
                      "largura_tinta_alvo_px": len(alvo), "ocorrencias_da_mesma_palavra": res[:12]},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
