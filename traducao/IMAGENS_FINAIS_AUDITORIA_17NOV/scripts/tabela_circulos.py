#!/usr/bin/env python3
"""Tabela das ocorrências do círculo 'Disc 1/2' (22/11): caminho exato, dimensões, hashes do arquivo ORIGINAL JP, posição do círculo, conteúdo.
Hashes: arquivos da ISO extraídos direto das ISOs JP (somente leitura); first.dat: igualdade byte a byte registrada na auditoria (classificacao_d*.tsv).
Saída: candidatas/_DISCO_CIRCULOS/OCORRENCIAS_circulos_Disc_22nov.tsv
"""
import hashlib, json, sys
from pathlib import Path
from PIL import Image

OUT = Path(__file__).resolve().parent.parent; S = OUT / "candidatas/_DISCO_CIRCULOS"
ISO = Path("/tmp/claude-1000/-home-mike-Documentos-Oreimo/fb6fa101-582d-4870-976d-ee43d6876aa0/scratchpad/iso_jp")
PX = Path("/home/mike/Documentos/Oreimo/traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/dados/png")


def h(p):
    b = p.read_bytes(); return hashlib.md5(b).hexdigest(), hashlib.sha256(b).hexdigest()


def main():
    R = json.load(open(S / "circulos.json"))
    linhas = [["disco", "caminho_exato", "dimensoes", "md5_original_JP", "sha256_original_JP", "circulo_centro_raio", "area_Disc_original", "conteudo_original", "candidata_base_PT", "chave"]]
    for d, n in (("D1", "1"), ("D2", "2")):
        for cam, arq, chave, base in ((f"ISO /PSP_GAME/ICON0.PNG", ISO / f"{d}__PSP_GAME_ICON0.PNG.png", f"{d}_raiz_ICON0", "JP (sem legenda; só o logotipo com o círculo)"),
                                      (f"ISO /PSP_GAME/INSDIR/ICON0.PNG", ISO / f"{d}__PSP_GAME_INSDIR_ICON0.PNG.png", f"{d}_INSDIR_ICON0", "ícone DADOS DE INSTALAÇÃO (D1 aprovado; D2 candidata)"),
                                      (f"first.dat save/ICON1.PNG", None, f"{d}_INSDIR_ICON0", "= INSDIR/ICON0 (mesmo arquivo, byte a byte no JP)"),
                                      (f"first.dat save/ICON0.PNG", None, f"{d}_save_ICON0", "ícone DADOS DE SALVAMENTO (VB escolhida)"),
                                      (f"ISO /PSP_GAME/PIC1.PNG", ISO / f"{d}__PSP_GAME_PIC1.PNG.png", f"{d}_PIC1", "PIC1 candidato PT (créditos)"),
                                      (f"ISO /PSP_GAME/INSDIR/PIC1.PNG", ISO / f"{d}__PSP_GAME_INSDIR_PIC1.PNG.png", f"{d}_PIC1", "= PIC1 da raiz (byte a byte)"),
                                      (f"first.dat save/PIC1.PNG", None, f"{d}_PIC1", "= PIC1 da ISO (byte a byte no JP)")):
            info = R[chave]; c = info["circulo"]; t = info["tinta_Disc_original"]
            if arq and arq.exists():
                md5, sha = h(arq); dim = "×".join(map(str, Image.open(arq).size))
            elif "save/ICON0" in cam:
                md5, sha = "(dentro do first.dat; conteúdo = " + ("b8c4e639…" if d == "D1" else "6f70cb0b…") + " na auditoria)", "—"; dim = "144×80"
            else:
                md5, sha = "(dentro do first.dat; idêntico ao arquivo da ISO acima)", "—"; dim = "144×80" if "ICON" in cam else "480×272"
            linhas.append([d, cam, dim, md5, sha, f"({c['cx']}, {c['cy']}) r {c['raio']}", f"x {t['x']} y {t['y']}", f"'Disc' + '{n}' em branco no círculo", base, chave])
    o = S / "OCORRENCIAS_circulos_Disc_22nov.tsv"; o.write_text("\n".join("\t".join(map(str, l)) for l in linhas) + "\n", encoding="utf-8")
    for l in linhas:
        print(" | ".join(map(str, l[:8])))


if __name__ == "__main__":
    main()
