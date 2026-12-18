# CANDIDATA_EDITORIAL (Fase 13): arquivos isolados para futura integração

**Nada aqui foi aplicado ao projeto.** As cenas e o consolidado oficiais, o envpsp, o construtor e as ISOs continuam como
estavam.

| Arquivo | O que é | Base |
|---|---|---|
| `cenas/*.txt` (269) | estado completo das cenas candidatas: 2.567 importadas, 43 V4, 7 restauradas e as 29 unidades alteradas na Fase 13 | `build/fase11/raiz/traducao/disco2/cenas` (= ISO de ensaio validada nas Fases 11–12); 19 arquivos diferem, só na linha `PT:` das unidades alteradas |
| `CONSOLIDADO_CANDIDATO_2610.tsv` | o consolidado das 2.610 com as 13 alterações que caem nele | `RECUPERACAO_INTEGRIDADE_09NOV/COPIA_RESTAURADA_2610.tsv`, editado linha a linha, de forma crua (aspas literais preservadas) |
| `envpsp.tsv` | textos de sistema: 2619 (resumo, lolicon) e 6109 (título vazio) | `traducao/disco2/sistema/envpsp.tsv` |
| `MANIFESTO.tsv` | SHA-256 de cada arquivo e da base correspondente | — |
| `GLOSSARIO_PROPOSTA.md` | entradas a registrar no GLOSSARIO | — |

ISO experimental feita com estes arquivos (só teste, fora do projeto):
`build/fase13/raiz/build/iso_teste/F13_candidata_editorial.iso`, conferida por `scripts/verificar_iso_candidata.py`.

## Para integrar (só com autorização)

A ordem segura (`RELATORIO_FINAL.md` §9) mantém:
- **migração dos motivos de reserva primeiro;**
- **patch dos Records antes de importar;**
- **patch das 7;**
- **trocas condicionadas:** cada alteração confere o texto antigo esperado (`ALTERACOES_EDITORIAIS.tsv`) e recusa se não bater;
- **sem `--sobrescrever`.**
