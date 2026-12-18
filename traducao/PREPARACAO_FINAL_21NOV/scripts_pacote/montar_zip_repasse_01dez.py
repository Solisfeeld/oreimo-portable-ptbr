#!/usr/bin/env python3
"""ZIP de REPASSE (01/12/2026, encerramento da sessão): leva o contexto para um chat novo ou outra conta.

Conteúdo: documentação essencial, manifesto vigente 22NOV_aa, índice e ZIP das pendências (com as folhas restantes), log de decisões,
registro de aprovações, LEIA-ME da A3, documentação dos scripts da sessão, referências do Mike (amostras do Figma).

Não inclui ISOs, RES.DAT nem textos do jogo (regra 5 do CLAUDE.md). Uso privado do Mike; nada público. Recusa sobrescrever.
  python3 montar_zip_repasse_01dez.py"""
import zipfile
from pathlib import Path

T = Path(__file__).resolve().parents[2]; R = T.parent; PF = T / "PREPARACAO_FINAL_21NOV"; IF = T / "IMAGENS_FINAIS_AUDITORIA_17NOV"
OUT = PF / "OREIMO_REPASSE_01DEZ.zip"
ARQ = [
 ("00_LEIA_PRIMEIRO/PROMPT_RETOMADA_01DEZ.md", R / "PROMPT_RETOMADA_01DEZ.md"),
 ("00_LEIA_PRIMEIRO/REPASSE_IA_01DEZ.md", PF / "REPASSE_IA_01DEZ.md"),
 ("00_LEIA_PRIMEIRO/INDICE_PENDENCIAS_01DEZ.md", PF / "INDICE_PENDENCIAS_01DEZ.md"),
 ("01_regras_e_estado/CLAUDE.md", R / "CLAUDE.md"), ("01_regras_e_estado/STATUS.md", R / "STATUS.md"),
 ("01_regras_e_estado/FORMATOS.md", R / "FORMATOS.md"), ("01_regras_e_estado/GLOSSARIO.md", R / "GLOSSARIO.md"),
 ("02_registros/HANDOFF_COMPLETO_22NOV.md", PF / "HANDOFF_COMPLETO_22NOV.md"),
 ("02_registros/DECISOES_MIKE_22NOV.tsv", PF / "DECISOES_MIKE_22NOV.tsv"),
 ("02_registros/REGISTRO_APROVACOES_ICONES_SELOS_22nov.tsv", IF / "candidatas/REGISTRO_APROVACOES_ICONES_SELOS_22nov.tsv"),
 ("02_registros/LEIA-ME_A3.md", PF / "ferramenta_a3/LEIA-ME.md"),
 ("02_registros/LEIA-ME_SCRIPTS_30NOV_01DEZ.md", IF / "scripts/LEIA-ME_SCRIPTS_30NOV_01DEZ.md"),
 ("02_registros/LEIA-ME_fontes.md", R / "ferramentas/fontes/LEIA-ME.md"),
 ("03_manifesto_vigente/MANIFESTO_IMAGENS_FINAIS_22NOV_aa.tsv", IF / "MANIFESTO_IMAGENS_FINAIS_22NOV_aa.tsv"),
 ("04_pendencias/OREIMO_PENDENCIAS_GRAFICAS_01DEZ.zip", PF / "OREIMO_PENDENCIAS_GRAFICAS_01DEZ.zip"),
]
for sub in ("figma_missao_01dez", "figma_missao_d1_01dez"):
    ARQ += [(f"05_referencias_mike/{sub}/{p.name}", p) for p in sorted((IF / "referencias_mike" / sub).iterdir())]


def main():
    assert not OUT.exists(), OUT
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for nome, src in ARQ:
            assert src.exists(), src; z.write(src, nome)
    OUT.chmod(0o444); print(OUT, len(ARQ), "arquivos", OUT.stat().st_size)


if __name__ == "__main__":
    main()
