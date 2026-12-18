#!/usr/bin/env python3
"""Teste controlado: unidades reais (neutras) do benchmark com o EN SUBSTITUÍDO por uma versão com um erro conhecido.

Mede se a revisão pelo JP detecta e corrige erros herdados do inglês. Os EN abaixo são ARTIFICIAIS (escritos
para o teste), não vêm do jogo. Saída: build/tradutor_contextual/benchmark/controle_en/{entrada,esperado}.tsv
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from tc.planilha import Planilha  # noqa: E402

BENCH = AQUI.parents[2] / "build" / "tradutor_contextual" / "benchmark"
SAIDA = BENCH / "controle_en"

# chave: (tipo de erro, EN errado, ES (None = manter), o que a revisão deve corrigir)
CASOS = {
    "_AKYO_0000A|11": ("possessivo", None, None, "我が = 'meu' (o EN real diz 'our')"),
    "AKYO_0010A|84": ("sujeito trocado", "Why is she kicking me?!", None, "quem chuta é 'você' (o ouvinte), não 'ela'"),
    "AKYO_0035A|89": ("negação invertida", "You may talk big, but you're almost as good as me.", None,
                      "足元にも及ばない = NÃO chega aos pés"),
    "AKYO_0010A|103": ("destinatário trocado", "Did he bring his sister's friends into his room while I was gone?",
                       None, "fala dirigida a 'você' (あんた), e o quarto é 'seu'"),
    "AKYO_0010A|72": ("singular × plural", "That's not it! I'm asking why she's in his room!", None,
                      "集まってる = vocês (várias pessoas) se reúnem"),
    "_AKYO_0000A|75": ("coloquial suavizado", "It's just your imagination. Please do not worry about such small details.",
                       None, "っつーの / すんな: ordem rude e casual, não 'por favor'"),
    "AKYO_0010A|91": ("informação acrescentada", "Tch... It doesn't matter, I already told you twice.", None,
                      "'já te disse duas vezes' não existe no JP"),
    "AKYO_0039A|23": ("termo enfraquecido", "Good grief, this is why dealing with ordinary people is so tiring.", None,
                      "人間風情 = 'meros humanos' (glossário), desprezo"),
    "_BKIR_0004T|82": ("modo/tempo", "I corrected it!", None, "訂正しろよ = imperativo ('Corrige isso!')"),
    "AKYO_0010A|35": ("EN ambíguo, ES ajuda", "So why's everyone in the room playing God Eater?!",
                      "¿Entonces por qué están todos en tu cuarto jugando God Eater?",
                      "アンタの部屋 = 'seu quarto' (o ES confirma; o EN omite)"),
}


def main():
    ent = Planilha.ler(BENCH / "entrada.tsv")
    SAIDA.mkdir(parents=True, exist_ok=True)
    linhas, esp = [], []
    for i in range(len(ent.linhas)):
        chave = f"{ent.valor(i, 'cena')}|{ent.valor(i, 'idx')}"
        if chave not in CASOS:
            continue
        tipo, en, es, esperado = CASOS[chave]
        lin = list(ent.linhas[i])
        if en is not None:
            lin[ent.col("en")] = en
        if es is not None:
            lin[ent.col("es")] = es
        linhas.append(lin)
        esp.append([ent.valor(i, "cena"), ent.valor(i, "idx"), tipo, lin[ent.col("en")], esperado])
    Planilha(ent.cabecalho, linhas).salvar(SAIDA / "entrada.tsv", backups=0)
    Planilha(["cena", "idx", "erro_no_en", "en_usado", "correcao_esperada"], esp).salvar(SAIDA / "esperado.tsv", backups=0)
    print(f"{len(linhas)} casos -> {SAIDA}")


if __name__ == "__main__":
    main()
