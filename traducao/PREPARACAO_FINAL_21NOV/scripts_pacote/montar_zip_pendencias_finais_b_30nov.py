#!/usr/bin/env python3
"""ZIP consolidado das pendências gráficas VIGENTES — revisão b (30/11, depois do encerramento do SIM/NÃO e do manifesto 22NOV_m).
= o ZIP 'FINAIS_30NOV' sem o grupo SIM/NÃO (ORN100/101 e CUT_ORN100/101 ENCERRADOS) e com o índice atualizado. Mesmas folhas (atualizadas).
Recusa sobrescrever."""
import sys, zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import montar_zip_pendencias_finais_30nov as Z  # noqa: E402

OUT = Z.PF / "OREIMO_PENDENCIAS_GRAFICAS_FINAIS_30NOV_b.zip"
INDICE = """# Pendências gráficas VIGENTES — 30/11/2026, revisão b (manifesto vigente 22NOV_m)
Encerrados (não reabrir): lettering dos Extras, 'CUIDADO!', ícones/círculo 'Disc', CGs aprovadas, 'Pegou!' (lote final), SIM/NÃO (ORN100/101 + CUT_ORN100/101).
Nenhuma tradução faltando. Nenhuma correção pendente.

| Disco | Situação | Itens |
|---|---|---|
| D1 e D2 | aguarda aprovação visual | PIC1 V2 (3 destinos/disco), selo V5b, tt_cesa, bd_mstart/mclear/mlost/mcomp, glifo Á |
| D2 | aguarda aprovação visual | bd_tbg; Records ORN123/124/146/155 (12 arquivos); CG201C; KIFK_0028TD; fl_info2; fl_info; 9 balões |
| D2 | aguarda formalização | image_main/ORN102, 103, 120, 149 + CUT_ORN102, 103, 120, 149 (8) |
| D1 e D2 | decisão do Mike | bd_thelp01 |
| D2 | decisão do Mike | ORN126 (recuo; 3 arquivos) |

Contagem (critério do §9 do handoff): D1 — 10 aprovações, 1 decisão; D2 — 36 aprovações, 8 formalizações, 4 decisões; 0 correções, 0 envios.
"""


def main():
    assert not OUT.exists(), OUT
    grupos = [g for g in Z.GRUPOS if "DEPENDE_DE_ARQUIVOS" not in g[0]]
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_STORED) as z:
        z.writestr("INDICE_PENDENCIAS_VIGENTES_30NOV_b.md", INDICE); n = 0
        for pasta, leia, arqs in grupos:
            pasta = pasta.replace("4_DECISAO", "3_DECISAO")
            z.writestr(f"{pasta}/LEIA.txt", leia + "\n")
            for a in arqs:
                nome, src = (a if isinstance(a, tuple) else (a.name, a)); assert Path(src).exists(), src
                z.write(src, f"{pasta}/{nome}"); n += 1
    OUT.chmod(0o444); print(OUT, n, "arquivos", OUT.stat().st_size)


if __name__ == "__main__":
    main()
