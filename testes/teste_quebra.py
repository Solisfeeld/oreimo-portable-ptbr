#!/usr/bin/env python3
"""Testes da divisão de falas em caixas/linhas (ferramentas/quebra.py).

Casos fixos (inclui o defeito "…na mesma / hora." relatado pelo Mike) + auditoria de
todas as falas traduzidas: nenhuma caixa de continuação curta (1–2 palavras), nenhuma
caixa terminando em preposição/artigo, nenhuma divisão dentro de expressão fixa,
nenhuma linha acima da largura máxima, ≤3 linhas por caixa e texto preservado.

Uso: python3 testes/teste_quebra.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir  # noqa: E402
import quebra  # noqa: E402
import tradfile  # noqa: E402

ok = falhas = 0


def check(cond, msg):
    global ok, falhas
    if cond:
        ok += 1
    else:
        falhas += 1
        print("[FALHA]", msg)


def flat(boxes):
    return " ".join(" ".join(b) for b in boxes).split()


# 1. o caso relatado: frase de 4 linhas não pode deixar "hora." sozinha
t = ("E se essa irmã tiver nas mãos DVDs de anime infantil, jogos e coisas assim que não "
     "combinam nada com ela, é melhor cair na estrada na mesma hora.")
bx = construir.layout(t, False)
check(all(len(" ".join(b).split()) > 2 for b in bx), f"caixa curta: {bx}")
check(flat(bx) == t.split(), "texto alterado")
check(not quebra.auditar(bx, 0) or all(s.startswith(("REFORMULAR", "MEIO")) for s in quebra.auditar(bx, 0)),
      f"sinais: {quebra.auditar(bx, 0)}")

# 2. expressão fixa e preposição não ficam na fronteira entre caixas
for t in [
    "Eu tinha certeza de que ela ia aparecer de qualquer maneira, mesmo depois de tudo o que aconteceu "
    "naquele dia horrível, e foi exatamente o que aconteceu por causa de uma bobagem que eu falei.",
    "Quando eu cheguei em casa naquela noite, cansado depois de um dia inteiro de aulas e de broncas, "
    "a minha irmã estava sentada no sofá da sala esperando por mim com uma cara de poucos amigos.",
]:
    bx = construir.layout(t, False)
    sig = quebra.auditar(bx, 0)
    check(not any(s.startswith(("CURTA", "PREP", "EXPR")) for s in sig), f"{sig} {bx}")
    check(flat(bx) == t.split(), "texto alterado")

# 3. falas curtas originais nunca são sinalizadas
for t in ["......", "Hã?", "Glup.", "Kyou-chan?"]:
    check(construir.layout(t, True) == [[t]], f"fala curta alterada: {t}")
    check(quebra.auditar(construir.layout(t, True), 1) == [], f"fala curta sinalizada: {t}")

# 4. nomes compostos não são quebrados na linha
lines = construir._LAYOUT.lines("É um santuário em honra de Sugawara no Michizane.".split(), False, 3)
check(not any(l.endswith(("Sugawara", "no")) for l in lines[:-1]), f"nome quebrado: {lines}")

# 5. auditoria de todas as falas traduzidas
n = 0
for f in sorted((ROOT / "traducao" / "disco1" / "cenas").glob("*.txt")):
    scene, ents = tradfile.parse(f)
    for e in ents:
        if not e.pt or e.type != 100:
            continue
        n += 1
        sp = e.speaker_jp is not None
        bx = construir.layout(e.pt, sp)
        sig = [s for s in quebra.auditar(bx, 0) if s.startswith(("CURTA", "PREP", "EXPR"))]
        check(not sig, f"{scene} @{e.idx}: {sig}")
        check(all(len(b) <= 3 for b in bx), f"{scene} @{e.idx}: mais de 3 linhas")
        check(all(construir.width(l, sp) <= construir.MAX_UMA_LINHA for b in bx for l in b),
              f"{scene} @{e.idx}: linha larga demais")
        check(flat(bx) == e.pt.replace("¶", " ").replace("＿", " ").split(), f"{scene} @{e.idx}: texto alterado")

print(f"falas auditadas: {n}")
print(f"RESUMO: {ok}/{ok + falhas} verificações OK")
sys.exit(1 if falhas else 0)
