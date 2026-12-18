# Validação da ISO Temporária — Teste PPSSPP V4 (Disco 2)

Data: 2026-11-08

## ISOs construídas

| ISO | Tamanho | Tipo | Cena inspecionada |
|-----|---------|------|-------------------|
| `Oreimo_Disco2_PTBR_V4_TESTE.iso` | 1,499,793,408 B (1.40 GB) | completa | prólogo (_AKYO_0000A) |
| `Oreimo_D2_inspecao__CKUR_0018A.iso` | 1.40 GB | inspeção | _CKUR_0018A (6 mudanças V4) |
| `Oreimo_D2_inspecao__FAYA_0027A.iso` | 1.40 GB | inspeção | _FAYA_0027A (5 mudanças V4) |
| `Oreimo_D2_inspecao__GSEN_0028A.iso` | 1.40 GB | inspeção | _GSEN_0028A (2 mudanças V4) |

## Método de construção

1. Cópias físicas de todos os 269 arquivos de cena criadas em `build/`
2. Todas as 2610 traduções da V4 escritas nas linhas `PT:` vazias das cópias
3. Swap atômico de diretório (`os.rename`) com `try/finally` para restauração garantida
4. Build via `construir.py --disco 2 --base-jp` (e `--inspecao` para ISOs de inspeção)
5. Restauração do diretório original verificada por hash SHA-256

## Integridade dos arquivos protegidos

Todos os hashes conferidos antes e depois de cada build:

| Arquivo | Hash (prefixo 16) | Status |
|---------|-------------------|--------|
| TRABALHO (consolidado 2610) | `4011e34b413549f6` | INTACTO |
| Cenas oficiais (dir) | `07048beb23c4dc41` | INTACTO |
| pendentes.tsv | `51e98bd74056a45f` | INTACTO |
| reservadas.tsv | `63110047f8588a1c` | INTACTO |
| V3 (cópia revisada) | `fdb13868d7531859` | INTACTO |
| V4 (cópia revisada) | `0366f463d075b7b1` | INTACTO |

## Natureza temporária

Estas ISOs são **exclusivamente para teste** — geradas a partir de cópias descartáveis,
sem modificação dos arquivos oficiais. Devem ser apagadas quando substituídas por versões
mais recentes (regra de espaço em disco, CLAUDE.md §6).
