#!/usr/bin/env python3
"""MANIFESTO 22/11 — só CORREÇÃO DE DESTINOS (autorizada pelo Mike em 21–22/11). Nenhuma imagem é alterada; nada é integrado.
* entrada: MANIFESTO_IMAGENS_FINAIS_21NOV.tsv (fica intacto, somente leitura; cópia em candidatas/_HISTORICO_CG30x/)
* saída:   MANIFESTO_IMAGENS_FINAIS_22NOV.tsv
  1. D1 ICON0: recurso "ISO:PSP_GAME/ICON0.PNG" → "ISO:PSP_GAME/INSDIR/ICON0.PNG" (a imagem aprovada foi reconstruída sobre o
     ícone de /PSP_GAME/INSDIR/ — difere dele só na faixa da legenda; do ícone da raiz difere em 6.331 px). O ICON0 da RAIZ não
     ganha linha: só tem o logotipo, sem legenda (conferido JP/EN/PT, folha SISTEMA_D1_ICON0_PIC1_save.png).
  2. PIC1 (D1 e D2): a linha "ISO:PSP_GAME/PIC1.PNG" ganha a linha-irmã "ISO:PSP_GAME/INSDIR/PIC1.PNG" com a MESMA candidata —
     os dois arquivos JP são idênticos byte a byte (md5 6d2508fa… no D1, 5bd49e80… no D2), mesmas dimensões (480×272), mesma
     função (fundo do jogo no menu do PSP: um para o jogo, outro para os dados de instalação) e o EN trocou os dois pelo mesmo
     arquivo. O estado continua o da candidata (aguarda avaliação): a correção de destino NÃO aprova a imagem.
  O 3º lugar onde o mesmo PIC1 aparece (first.dat › save/PIC1.PNG, fundo dos dados salvos) NÃO entra: decisão pendente do Mike.
  build/venv/bin/python traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/manifesto_destinos_22nov.py
"""
import csv, hashlib, shutil
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent
M21 = OUT / "MANIFESTO_IMAGENS_FINAIS_21NOV.tsv"; M22 = OUT / "MANIFESTO_IMAGENS_FINAIS_22NOV.tsv"
SHA21 = "2173fd53e643204124c09a4a22d4a8b967bcf60dc8c49cd39bc55b95caadb57d"


def main():
    b = M21.read_bytes(); assert hashlib.sha256(b).hexdigest() == SHA21, "manifesto de 21/11 mudou"
    hist = OUT / "candidatas/_HISTORICO_CG30x/MANIFESTO_IMAGENS_FINAIS_21NOV_ANTES_dos_destinos_22nov.tsv"
    if not hist.exists():
        shutil.copy2(M21, hist); hist.chmod(0o444)
    assert M22.exists() is False, "a saída já existe (nunca sobrescrever)"
    linhas = list(csv.DictReader(open(M21, encoding="utf-8"), delimiter="\t")); campos = list(linhas[0])
    saida, log = [], []
    for r in linhas:
        if r["disco"] == "1" and r["recurso"] == "ISO:PSP_GAME/ICON0.PNG":
            r = dict(r, recurso="ISO:PSP_GAME/INSDIR/ICON0.PNG",
                     destino_integracao="raiz da ISO PSP_GAME/INSDIR/ICON0.PNG (PNG; ícone dos DADOS DE INSTALAÇÃO) — corrigido em 22/11 (antes: PSP_GAME/ICON0.PNG, que é o ícone do jogo, só com o logotipo)",
                     observacao=r["observacao"] + " · 22/11: destino corrigido para INSDIR (autorizado pelo Mike); imagem inalterada")
            saida.append(r); log.append("D1 ICON0: destino → /PSP_GAME/INSDIR/ICON0.PNG"); continue
        saida.append(r)
        if r["recurso"] == "ISO:PSP_GAME/PIC1.PNG":
            irma = dict(r, recurso="ISO:PSP_GAME/INSDIR/PIC1.PNG",
                        destino_integracao="raiz da ISO PSP_GAME/INSDIR/PIC1.PNG (PNG; mesmo arquivo JP da raiz, byte a byte) — acrescentado em 22/11",
                        observacao=r["observacao"] + " · 22/11: 2º destino do mesmo PIC1 (autorizado pelo Mike); estado inalterado (aguarda avaliação)")
            saida.append(irma); log.append(f"D{r['disco']} PIC1: + /PSP_GAME/INSDIR/PIC1.PNG")
    with open(M22, "w", encoding="utf-8", newline="") as fo:
        w = csv.DictWriter(fo, fieldnames=campos, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(saida)
    M22.chmod(0o444)
    print("\n".join(log)); print("linhas:", len(linhas), "→", len(saida), "· sha256", hashlib.sha256(M22.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
