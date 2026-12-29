# Distribuição dos dois discos: situação

**Situação em 28/12/2026: as ISOs dos dois discos estão prontas e os links entram em breve no [README](../README.md#-download). Não há patch independente nem instalador de patch.**

Dados da versão nova, para conferir o arquivo baixado:

| arquivo | bytes | MD5 | SHA-256 |
|---|---|---|---|
| `Oreimo_Disco1_PTBR.iso` | 1.697.132.544 | `5c9ad4bede7f2f0a8339f2a733f9360f` | `cae8b34d5af2725c067af63dcd568cbdcf8501f22218c647c4da4cce2be7bd1c` |
| `Oreimo_Disco2_PTBR.iso` | 1.502.027.776 | `b7373ce0e5d501e1014dc622eb9e3d67` | `057176810129453bfbf32cf7eb206e232ed0c6fe51eef914f128def11f7a75d7` |

A versão anterior do Disco 1 (MD5 `53eab2987b900657fc51d702f92518aa`) foi substituída.

A primeira análise mostrou que a versão traduzida dependia de arquivos do patch inglês. As versões atuais dos dois discos partem da base japonesa e deixam de usar esses arquivos, com uma exceção decidida pelo projeto: a fonte.

## O que mudou no Disco 1 em relação à primeira versão

| item | antes | agora |
|---|---|---|
| Fonte | `font.pgf` (FTT-NewRodin Pro DB), vinda do patch inglês | Mantida, com o "Á" redesenhado e as letras latinas um pouco mais grossas |
| Executável | Baseado no do patch inglês | Baseado no japonês, com alterações próprias do projeto |
| Imagens de instalação | Do patch inglês | As originais japonesas |
| Dados de boca das vozes | 96 tabelas do patch inglês, sem dados de 33 falas | As tabelas originais japonesas, completas |
| Textos do `envpsp.dat` | 596 textos vindos da base inglesa | 595 eram iguais ao japonês; 1 título foi romanizado pelo projeto |

Fora a fonte, nenhum arquivo vem da versão inglesa.

## O que ainda falta

Não há patch independente para aplicar a outra cópia do jogo. Para jogar com as ISOs, veja [USO.md](USO.md).

A hospedagem externa das ISOs não altera o alcance das licenças do repositório, descrito em [LICENCAS.md](LICENCAS.md).

Este documento é uma análise técnica, não um parecer jurídico.
