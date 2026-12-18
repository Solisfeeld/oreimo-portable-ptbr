# Bateria final do Disco 1 — contorno dos avisos (31/10/2026)

Relatórios: `rodada_contorno/` (última; selos em `11_selos_tecnico.md`). Comparação: `testes/visuais/comparacao_rodada_final/contorno_avisos/`.

| item | valor |
|---|---|
| arquivo | `entrega/Oreimo_Disco1_PTBR.iso` |
| tamanho | 1.405.437.952 bytes |
| MD5 | `55305fb6cb578730496672e5b44939c6` |
| SHA-256 | `c772d9d21b6165636d04b0f66ff30a563fb06d256435cb3a275ee5c24ecd5561` |

Integridade 13/13; scripts 0 problemas; quebras 73.916/73.916; roundtrip 35/35; recursos, áudio e cenas 17/17; reconstrução byte a byte igual; só `sg_systex` e o índice first.dat diferem da ISO anterior. PPSSPP: AKYO_0000A 61/61, AKYO_0010A 60/60, Extras e interface revisados. Amostra de rotas e vozes não reexecutadas: scripts, áudio, EBOOT e envpsp iguais aos da rodada anterior.

---

# Bateria final do Disco 1 — versão definitiva (31/10/2026)

Relatórios: `rodada_ajustes/` (última) e `rodada_final/`. Comparações: `testes/visuais/comparacao_rodada_final/ajustes_finais/` e `final_31out/`.

| item | valor |
|---|---|
| arquivo | `entrega/Oreimo_Disco1_PTBR.iso` |
| tamanho | 1.405.437.952 bytes |
| MD5 | `48eec89716e95d560aec1609c79363ce` |
| SHA-256 | `baa2c214c4916865c2ff1ec92ad866ddd5887f3318aff6e8ecfb22a8a9a96c7f` |

Integridade 13/13; scripts 0 problemas; quebras 73.916/73.916; roundtrip 35/35; recursos, áudio e cenas 17/17; reconstrução byte a byte igual; 9 recursos diferentes da ISO anterior e o índice first.dat. Na rodada anterior: vozes 14 de 14 ≥ 0,80 e 472 caixas confirmadas numa amostra de 9 cenas; áudio e scripts não mudaram depois dela.

---

# Bateria final do Disco 1 (31/10/2026)

Relatórios desta versão: `rodada_31out/`. Os arquivos soltos nesta pasta são da versão anterior (30/10, md5 37370ce7…).

| item | valor |
|---|---|
| versão | v0.1.0-disc1 (pré-versão, aguardando a conferência manual) |
| arquivo | `entrega/Oreimo_Disco1_PTBR.iso` |
| tamanho | 1.405.437.952 bytes |
| MD5 | `4252605a45c7183c867d19649442edab` |
| SHA-256 | `f1e5748b33fa33044907040de6e16430da14a25b6f8446c0ef789227a7c14c71` |
| PPSSPP | 1.20.4 (flatpak, Linux), isolado, renderizador por software |

| verificação | resultado |
|---|---|
| Integridade da ISO | 13/13 |
| Scripts e diálogos | 299 cenas, 0 pendentes, 0 problemas |
| Quebras de linha | 73.916/73.916 |
| Roundtrip | 35/35 |
| Recursos, áudio e cenas | 17/17 |
| Comparação com a ISO anterior | 12 recursos e first.dat (índice), nada além |
| Reconstrução | byte a byte igual |
| Interface, título, rodapés | capturas revisadas (v69) |
| Extras | 5 opções, 0 pixels diferentes do JP fora dos rótulos (v68/v69) |
| Cenas | AKYO_0000A 61/61, AKYO_0010A 60/60, BKIR_0000A 23/24, CKUR_0000A 23/33 (ramo, igual ao JP), DSAO_0009G 17/17, EMAN_0000A 42/42, FAYA_0001A 35/35, GIFG_0000A 98/98, JROC_0000E 113/113 |
| Vozes | áudio byte a byte igual ao JP; gravação: 9 de 14 ≥ 0,80, mediana 0,897 (medida oscila entre execuções) |

Amostras, não conferência integral. Música, animações e sincronia de ouvido dependem do Mike. Comparações: `testes/visuais/comparacao_rodada_final/extras_31out/` e `minijogo_31out/`.

---

# Registro anterior (30/10)

## Versão

| item | valor |
|---|---|
| versão | v0.1.0-disc1 (pré-versão, aguardando a conferência manual) |
| arquivo | `entrega/Oreimo_Disco1_PTBR.iso` |
| tamanho | 1.405.437.952 bytes |
| MD5 | `37370ce729b7c89ada8408db0c618e15` |
| SHA-256 | `499ef3a59c5abe1c603fdfe24ef26233c4f780f1be4a0ba7c2f68230485a9df9` |
| PPSSPP | 1.20.4 (flatpak, Linux), isolado, renderizador por software |

## Resultados

| # | verificação | resultado | relatório |
|---|---|---|---|
| 1 | Integridade e estrutura da ISO | 13/13 | `01_integridade_iso.txt` |
| 2 | Scripts e diálogos | 299 cenas, 0 unidades pendentes, 0 problemas | `02_scripts_dialogos.txt` |
| 3 | Quebras de linha | 73.916/73.916 (18.475 falas) | `03_quebras.txt` |
| 4 | Roundtrip de extração e reconstrução | 35/35 | `04_roundtrip.txt` |
| 5 | Recursos gráficos | 13.650 texturas abrem; dimensões e formato iguais aos do JP, com a exceção documentada de `sg_hint_good/bad` (P4 → P8) | `05_recursos_audio_cenas.txt` |
| 6 | Inicialização no PPSSPP | abre, título reconhecido, partida inicia | `testes/visuais/v66_inicio/` |
| 7 | Menus e interfaces | 18 telas, 42 capturas dos Extras, 6 do título e rodapés: capturas revisadas | `testes/visuais/v66_interface`, `_extras`, `_titulo`, `_rodapes` |
| 7 | Cenas | 8 de 9 sem desvio; 1 com desvio igual ao do JP (abaixo) | `testes/visuais/v66_*` |
| 8 | Áudio e vozes | 5 AWB e 713 HCA idênticos ao JP e ao EN; áudio dos vídeos idêntico ao JP, pack a pack; 18.132 ids de voz na ordem do JP | `05_recursos_audio_cenas.txt` |
| 8 | Vozes tocando | AKYO_0000A gravada: 12 de 14 falas com locutor ≥ 0,80, mediana 0,970 × gravação JP | `08_vozes.txt` |
| 9 | Comparação com a estável anterior | 275 arquivos internos: 135 balões + 140 cópias nas cenas; nada além | `09_comparacao_estavel_anterior.txt` |
| 10 | Reprodutibilidade | ISO reconstruída byte a byte igual à entrega; 1.151 arquivos aprovados no manifesto | `10_reconstrucao_comparacao.txt` |

### Cenas no PPSSPP (oráculo do bloco em execução)

| cena | resultado |
|---|---|
| AKYO_0000A | 61/61 |
| AKYO_0010A | 60/60 |
| BKIR_0000A | 23/24; 1 inconclusiva, 0 divergências |
| CKUR_0000A | 23/33; igual à ISO JP (abaixo) |
| DSAO_0009G | 17/17 |
| EMAN_0000A | 42/42 |
| FAYA_0001A | 35/35 |
| GIFG_0000A | 98/98 |
| JROC_0000E | 113/113 |

Total: 472 caixas confirmadas. É uma amostra: não são as 299 cenas.

**CKUR_0000A**: o teste percorre a cena em linha reta e esperava o bloco 72, mas o motor foi para o 109, pulando um ramo do script. A mesma cena na ISO japonesa original
faz exatamente o mesmo desvio (`testes/visuais/v66_CKUR_0000A_JP/`), e os saltos das duas são iguais. Não é defeito da tradução. O ramo 72–92 não foi visto nesta execução.

## O que estes testes não provam

* Não houve leitura manual integral nem jogo completo: as cenas no PPSSPP são amostras.
* A medida das vozes é de energia do áudio: detecta voz ausente ou fora do lugar, não a qualidade nem a sincronia fina. As 2 falas abaixo de 0,80 (blocos 74 e 77) caem também entre duas gravações
  da mesma versão, então são limitação da medida.
* Música, animações e transições não têm medida automática: dependem da conferência manual.
* Não foi testado em PSP real nem em outros sistemas.

## Correção feita nesta bateria

A 1ª reconstrução saiu igual em todos os arquivos, menos os 2 vídeos: o x264 não repete os mesmos bytes. `construir.py` agora reutiliza os vídeos aprovados de `build/video_aprovado/`
(`--regerar-videos` recodifica). A ISO de entrega não mudou.

## Conferência manual

`testes/manuais/CONFERENCIA_FINAL.md`. Depende do Mike.
