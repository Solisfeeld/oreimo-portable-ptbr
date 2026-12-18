# ISO de teste sem arquivos do patch inglês (01/11/2026)

Arquivo: `build/iso_teste/Oreimo_Disco1_PTBR_TESTE_sem_ingles.iso`, 1.494.978.560 bytes.
MD5 `d5323d86b46f7d23285a9574784654b7`, SHA-256 `2e524cf87f62ca70a6361602908870bdff52549bcf71c2d4a16a25446cd1e3db`.
Reconstruir: `build/venv/bin/python ferramentas/fonte_pt.py` e `python3 ferramentas/construir.py --base-jp --saida <iso> --dir-saida build/saida_sem_en`.
A ISO aprovada (md5 55305fb6…) não foi alterada. Esta ISO NÃO está aprovada.

| dependência | antes | agora |
|---|---|---|
| font.pgf | 1.476.536 bytes do EN | FONTE.PGF: 1.837.560 bytes, gerada da Noto Sans JP 500 a 18,4 px por `ferramentas/fonte_pt.py` |
| EBOOT | EN decifrado | JP decifrado + `eboot_pt.fonte_propria`: 6 constantes, troca de importação, 2 instruções e o caminho da fonte |
| ICON0/PIC1 | iguais ao EN | originais JP |
| 96 voicepack | iguais ao EN | originais JP; 87 tinham o mesmo conteúdo, 8 só outra ordem, 1 (BKIR_0125A) perdia 33 arquivos |
| 596 strings envpsp | base EN | 595 iguais ao JP; título romanizado no envpsp.tsv |
| base da ISO | EN | JP: só 7 arquivos diferem dela e nenhum é igual ao EN |

Voicepack = sincronia de boca (`.wav.vol`), não áudio. Em BKIR_0125A, blocos 579–657, as vozes tocam nas duas ISOs (45 falas com energia equivalente, v82); na aprovada faltam 33 arquivos de sincronia. O efeito visual não foi conferido.

Permanece: tabela `avancos_fonte.tsv` e limites do cabeçalho em `fonte_pt.LIMITES`, valores numéricos medidos na fonte anterior para manter as quebras e o entrelinhamento.

## Testes
* Integridade 13/13, scripts 0 problemas, quebras 73.916/73.916.
* Recursos 15/17: G1 e M1 comparam com a árvore e o manifesto da base inglesa; as diferenças são EBOOT, 96 voicepack e TKD0080E.gim (só no EN, não referenciado pelo script).
* PPSSPP: AKYO_0000A 61/61 e AKYO_0010A 60/60 (v80 antes do ajuste de entrelinhamento; depois dele AKYO_0000A 61/61), BKIR_0000A 23/24, CKUR_0000A 23/33 (mesmo desvio do JP), DSAO_0009G 17/17, EMAN_0000A 42/42, FAYA_0001A 35/35, GIFG_0000A 98/98, JROC_0000E 113/113.
* Interface, rodapés, Extras e título capturados (v81); revisão visual lado a lado feita em comparacao_rodada_final/sem_ingles/.
* Vídeos: os 2 PMF são idênticos aos da ISO aprovada; o GEB01 roda em AKYO_0010A.
* Vozes: áudio idêntico (17 testes de recursos, A1/A2). Gravação AKYO_0000A × rodada anterior: 18 falas comuns, mediana 0,68, medida sensível ao tempo.
* Não testado: Windows, Android, PSP real; jogo completo; AKYO_0010A depois do ajuste final da fonte.

## Acentos e símbolos no jogo (v83/v84)
Minúsculas e maiúsculas acentuadas, dígitos e pontuação em caixa real: corretos. Símbolos usados no texto: corretos (2/2); `【】` não são desenhados, são marcadores do jogo. Uma frase de teste com caracteres que o jogo não usa deixou a caixa vazia e o jogo parado; a causa exata não foi isolada, mas não foi reproduzida com o texto real do jogo.
