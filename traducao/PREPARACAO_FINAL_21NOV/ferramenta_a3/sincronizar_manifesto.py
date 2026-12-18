#!/usr/bin/env python3
"""Sincroniza a A3 com uma nova revisão do manifesto (30/11): acrescenta a entrada em MANIFESTOS, troca o PADRAO e (opcional) tira recursos da PENDENTES_LISTA.
Faz backup em execucoes/sobrepor_manifesto_ANTES_<NOVA>.py.txt (recusa sobrescrever). Uso: sincronizar_manifesto.py ANTERIOR SHA_ANT NOVA SHA_NOVA "comentário" [D:recurso …]"""
import shutil, sys
from pathlib import Path

A3 = Path(__file__).resolve().parent / "sobrepor_manifesto.py"
ant, sha_ant, nova, sha_nova, com = sys.argv[1:6]; tirar = [a.split(":", 1) for a in sys.argv[6:]]
bk = A3.parent / "execucoes" / f"sobrepor_manifesto_ANTES_{nova}.py.txt"; assert not bk.exists(); shutil.copy2(A3, bk); bk.chmod(0o444)
t = A3.read_text(encoding="utf-8")
velho = f'                          "{sha_ant}")}}\nPADRAO = "{ant}"'; assert t.count(velho) == 1, "fim do dicionário/PADRAO não encontrado"
t = t.replace(velho, f'                          "{sha_ant}"),\n              "{nova}": (ROOT / "traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_{nova}.tsv",      # {com}\n'
                     f'                          "{sha_nova}")}}\nPADRAO = "{nova}"')
if tirar:
    ancora = "\nDISC_ID = "; assert t.count(ancora) == 1
    linha = f"\n# 30/11 ({nova}): {com} — saem da lista\nPENDENTES_LISTA -= {{{', '.join(f'({d!r}, {r!r})' for d, r in tirar)}}}"
    i = t.index("PENDENTES_LISTA -= {(\"2\", \"image_ornament/ORN123.gim\")"); j = t.index("\n", i)
    t = t[:j] + linha + t[j:]
A3.write_text(t, encoding="utf-8"); print("ok", nova)
