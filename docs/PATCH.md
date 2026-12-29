# Distribuição dos dois discos: situação

**Situação em 29/12/2026: as ISOs dos dois discos estão disponíveis, com os links no [README](../README.md#-download). Não há patch independente nem instalador de patch.**

Dados da versão atual, para conferir o arquivo baixado:

| arquivo | bytes | MD5 | SHA-256 |
|---|---|---|---|
| `Oreimo_Disco1_PTBR.iso` | 1.697.132.544 | `d3ce9e0dc76e233200412d86c40ff159` | `2ceb699deff032aedb2638976e988d584fd255d6c8ca8bfc15f6c496c5676ec3` |
| `Oreimo_Disco2_PTBR.iso` | 1.502.027.776 | `4be3f69fdbf7a0a8c07df40682c5cf0b` | `bfa09db44f1a0f7ca4c94aaf994efbbfca8a6b8cc5d385da6d9a5a3be33fa03f` |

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
