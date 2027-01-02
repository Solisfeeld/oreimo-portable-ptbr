# Distribuição dos dois discos: situação

**Situação em 02/01/2027: as ISOs dos dois discos estão disponíveis, com os links no [README](../README.md#-download). Não há patch independente nem instalador de patch.**

Dados da versão atual (v16), para conferir o arquivo baixado:

| arquivo | bytes | MD5 | SHA-256 |
|---|---|---|---|
| `Oreimo_Disco1_PTBR.iso` | 1.697.382.400 | `5df3a2e0a29e77a946235447467f8116` | `ac042e73db853f46107c3b2b1de2a9d7fbf6c31239ad1ecd053e3fa64c948898` |
| `Oreimo_Disco2_PTBR.iso` | 1.502.027.776 | `f874806787a63ae2f5cb8ec507614375` | `c8370664d60df00c6968939b354a8a1758d1e1dd1a4744770b875baf25a5057a` |

Versões anteriores, já substituídas: v15 (MD5 `d8773744d0fc61906f8aaebe35947a06` no Disco 1 e `a8542e7999bb5346064bcfe792a38d44` no Disco 2), v14 (MD5 `e52556589489110c086f4c41d887dd84` no Disco 1 e `86b89f501f3acf6d962109277866a0a6` no Disco 2), v13 (MD5 `5cb61ab392a3465d44e91f270bc3ba56` no Disco 2; o Disco 1 é o mesmo da v14), v12 (MD5 `18639d585db66325b0ee18bfcbaac761` no Disco 1 e `9785bc5ca5edfa69d6ad738274a6d114` no Disco 2), v11 (MD5 `c0419e0c2584bc8f40fb0be10ea1195d` no Disco 1 e `0fbd9a94f3f2ecd5caad2f064e6f77f4` no Disco 2), v10 (MD5 `eb70f9bcae791f31777407663a6b738c` no Disco 2; o Disco 1 é o mesmo da v11), v9 (MD5 `1e4257353a9c676bbfd780e365798f41` no Disco 1 e `13d731db471ab57624a6c99b6dce134a` no Disco 2), v8 (MD5 `c5d592d3ff9f7682f1289faa35b48a0f` no Disco 1 e `3ab5060e320f40b0bfab94ca258e21a9` no Disco 2), v7 (MD5 `f7eaa44566993ea297ed0ace9951f9a8` no Disco 1 e `48dab9815b429f8eb5465bfed77badfa` no Disco 2), v6 (MD5 `d3ce9e0dc76e233200412d86c40ff159` no Disco 1 e `4be3f69fdbf7a0a8c07df40682c5cf0b` no Disco 2) e a primeira do Disco 1 (MD5 `53eab2987b900657fc51d702f92518aa`).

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
