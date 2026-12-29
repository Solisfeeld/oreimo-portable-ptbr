# Distribuição dos dois discos: situação

**Situação em 29/12/2026: as ISOs dos dois discos estão disponíveis, com os links no [README](../README.md#-download). Não há patch independente nem instalador de patch.**

Dados da versão atual (v7), para conferir o arquivo baixado:

| arquivo | bytes | MD5 | SHA-256 |
|---|---|---|---|
| `Oreimo_Disco1_PTBR.iso` | 1.697.382.400 | `f7eaa44566993ea297ed0ace9951f9a8` | `520b83d23a920bbb04e693a462b688a43f4ca6d4c3a6e4d3ffde8175c3a2b47c` |
| `Oreimo_Disco2_PTBR.iso` | 1.502.027.776 | `48dab9815b429f8eb5465bfed77badfa` | `c0e93c830068df0e5779c5c8df7fec06157f3e64e40fe32699fab08f33b0bf1c` |

Versões anteriores, já substituídas: v6 (MD5 `d3ce9e0dc76e233200412d86c40ff159` no Disco 1 e `4be3f69fdbf7a0a8c07df40682c5cf0b` no Disco 2) e a primeira do Disco 1 (MD5 `53eab2987b900657fc51d702f92518aa`).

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
