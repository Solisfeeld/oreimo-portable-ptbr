# ISO de teste: base japonesa com a fonte aprovada (01/11/2026)

`build/iso_teste/Oreimo_Disco1_PTBR_TESTE_base_jp_fonte_aprovada.iso`
1.494.616.064 bytes; md5 53eab2987b900657fc51d702f92518aa; sha256 7cfecbde7222111d3941952b8f04116589e80741788184733507f563348e4d89.
**Não aprovada.** A ISO definitiva não mudou (md5 55305fb6cb578730496672e5b44939c6). Registros preservados: `build/iso_teste/Oreimo_Disco1_PTBR_TESTE_sem_ingles.iso` (Noto, d5323d86…) e `build/iso_teste/base_jp_fonte_aprovada_995c9a3e.iso` (antes da quebra de @173).

## Composição
Base JP; EBOOT JP com alterações próprias; `FONTE.PGF` = fonte FTT-NewRodin Pro DB, byte a byte a da ISO aprovada. Em relação à aprovada, dentro do RES.DAT: 98 de 5.987 arquivos internos, 96 tabelas de boca JP, `TKD0080E.gim` ausente (só no EN, sem referência) e `AKYO_0010A` (quebra de @173). Lista em `comparacao_aprovada.txt`.

## Ajuste pontual de @173 (AKYO_0010A)
PT: `Preciso dar um jeito de acalmar a minha irmã＿furiosa—`. O texto do script tem "a minha"; preservado. Frente à ISO anterior, só esse OBJ e o first.dat mudaram (EBOOT, envpsp e fonte idênticos; OBJ difere só no bloco 173). 1ª linha com 400 unidades, limite 480; 2ª com 78. Conferida no PPSSPP na caixa e no Histórico (v88). `auditar_caixas.py` marca ORFA nessa fala: é a palavra solta pedida.

## Testes estáticos (ISO final)
integridade 13/13; scripts 0 problemas; quebras 73.916/73.916; roundtrip 35/35; recursos 17/17 (`--base-jp`, com a exceção declarada de AKYO_0010A).

## PPSSPP
* v85, ISO anterior a @173 (só um OBJ diferente da final): BKIR_0000A 23/24, CKUR_0000A 23/33 (mesmo desvio 72→109 da ISO JP), DSAO_0009G 17/17, EMAN_0000A 42/42, FAYA_0001A 35/35, GIFG_0000A 98/98, JROC_0000E 113/113; interface, Extras, rodapés, título.
* v88, ISO final: AKYO_0000A 61/61, AKYO_0010A 60/60, rodapés/Histórico.
* Comparação com a aprovada, 473 caixas: 198 iguais, 179 só a seta animada, 19 só sprite, 77 digitação em outro ponto. Telas estáveis de Opções, Saves, Histórico e Extras idênticas pixel a pixel; o que difere é animação de entrada e personagem sorteado no título.
* Vozes (v85): 14 de 14 falas ≥ 0,80 × JP, mediana 0,963; medida de energia, não conferência de ouvido.

## Boca em BKIR_0125A
Os 33 arquivos: 13 da Kirino (KI_1076–1088 = msg_id − 1370 = blocos PT 591, 597, 616, 624, 626, 628, 630, 632, 638, 640, 647, 649, 650) e 20 do Kyousuke (KY_1599–1612, KY_11210–11215).
* Com sprite: 591 e 597. Boca conferida no vídeo (v88_boca_*): correlação com o JP 1,00 nas duas, sem defasagem; aprovada 0,51 e 0,90 com atraso. Controles: 570 1,00 (aprovada 0,60), 577 0,96 (0,13), 583 0,96 (0,68).
* Em CG: as outras 11 da Kirino não têm boca animada no JP, nem nas outras ISOs (v89_boca_jp, v87_boca_*). Nada a ver nelas.
* Kyousuke: sem camada de sprite, sem boca visível.
* A digitação depende desses dados: nas falas de 584 em diante a aprovada mostra o texto quase de uma vez, e JP e ISO nova digitam no mesmo ritmo.

Imagens: `testes/visuais/comparacao_rodada_final/base_jp/`. Análise: `analise_boca/`.
