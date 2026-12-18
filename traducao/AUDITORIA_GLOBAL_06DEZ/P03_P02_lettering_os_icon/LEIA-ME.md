# os_icon — lettering ESCOLHA / ESCOLHER / USAR? (complemento do Mike, itens 1 e 2) — 06/12/2026, etapa D

Estado: **CANDIDATAS PARA REVISÃO DO MIKE — NADA FORMALIZADO.** O vigente continua sendo o v6 (manifesto 22NOV_ap, linhas 347/350).
Nenhuma ISO, manifesto ou A3 foi tocado. Teste no PPSSPP: **não realizado** (exigiria ISO nova, não autorizada nesta etapa).

## 1. Item 1 — "acabamento antigo do d1pt/branco"

| versão | arquivo | situação |
|---|---|---|
| D1 JP | `referencias_extraidas/d1jp_os_icon.png` (RES.DAT JP do D1) | placa com borda semitransparente borrada; letras em tons de pêssego/verde-claro (antisserrilhado largo); sombra preta (alfa 16 no SELECT, 47–64 no SET?) |
| **D1 ENTREGUE** (ISO `entrega/Oreimo_Disco1_PTBR.iso`, md5 53eab298…) | `referencias_extraidas/d1ent_os_icon.png` | **acabamento antigo**: placa clareada (135,225,70 em vez de 111,219,34), letras borradas (42 px brancos + 101 meios-tons no ESCOLHA), 0 vazados; massa 95,7 px-equivalentes (JP 63,4) — é o "pesado" da referência 09 |
| D1 v6 vigente | `ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/recursos/d1_os_icon_v6.png` (manifesto 22NOV_ap linha 347, "ESCOLHIDA 17/11") | **já é o padrão limpo**, idêntico em desenho ao do D2 (mesmos glifos, borda de 1 px, cantos recortados), com as cores e a sombra do JP do D1 |
| D2 JP / D2 v6 (= ISO de teste 22NOV_ap, 0 px de diferença) | — | padrão limpo |

**Origem da diferença D1×D2:** o D1 entregue foi construído antes do v6 (17/11) e nunca foi reconstruído (regra: D1 intocado). O
v6 do D1 existe e está no manifesto vigente; **falta só integrá-lo num build do D1**, o que exige autorização do Mike (o D1 é
entregue/aprovado). A diferença de cores entre os discos (D1 SELECT verde / SET? laranja; D2 o inverso; sombra preta no D1 e cinza
clara no D2) vem dos próprios originais JP de cada disco e deve ser mantida.
Folhas: `folhas/FOLHA_item1_D1xD2_cel0_…png` e `…cel2…png` (D1 JP | D1 ENTREGUE | D1 v6 | D2 JP | D2 v6; fundos xadrez/branco/preto/cinza;
×10 com grade e guias + 1:1 e 2×).

Achados paralelos (registrados, não corrigidos):
* as células 0 e 1 (e 2 e 3) do os_icon **não são cópias**: diferem no círculo (quadros da animação do direcional/botão); o texto é
  o mesmo. Corrige a frase do `P02_P03_os_icon_comandos/DIAGNOSTICO_P02_P03.md` §4;
* o círculo do v6 do D2 difere levemente do JP por quantização (127 cores): o miolo do □ ficou rosado (237,230,229 contra 232 cinza
  no JP) e há 5 px com diferença >16 por célula (1 px de até 160 na célula 0). Pequeno; candidato a correção futura só se o Mike
  quiser (não preparado).

## 2. Item 2 — tratamento interno das letras

### 2.1 O que o JP faz (medido pixel a pixel, `METRICAS_lettering_os_icon.tsv` e mapas de cobertura no relatório da etapa)
* traço de 1 px; miolo das letras de 3–4 px; 0–1 px de placa entre letras;
* **as curvas e pontas são meios-tons**, não branco cheio: no SELECT do D2 só 47 px são branco cheio e 42 são meios-tons (D1: 19 e
  78). O C tem a haste mais fraca no meio (56 % + 23 % para fora: a curva), cantos abertos e barras com ponta a ~80 %; o S tem
  os cantos em 22–40 %;
* **placa = 1 px em volta da tinta** (dilatação 3×3), opaca; onde a letra se abre para fora a ≥2 px da tinta (boca do C, lado
  direito do T/L, pescoço e base do ?) a placa é **vazada** e aparece a sombra/fundo (6–17 px vazados). Contraformas de 2 px
  (dentro do E, do O etc.) **não** são vazadas — ficam na cor da placa;
* a sombra é a placa deslocada (+1,+1).

### 2.2 O v6 vigente
Já segue a mesma regra de placa (1 px, vazados pela distância; 10 px vazados no ESCOLHA, incl. a boca do C) e o mesmo traço de 1 px,
mas **todas as letras são branco cheio em blocos** (80 px brancos, 0 meios-tons): é isso que o faz parecer mais "grosso" e mais duro
que o SELECT, embora a massa por letra seja quase a mesma (11,4 contra 10,5 px).
Restrição registrada: a **v5 foi rejeitada** (17/11) por letras menores e mais fracas, "?" copiado e borrado e cantos
semitransparentes — por isso a candidata **não diminui as letras** nem deixa a borda semitransparente.

### 2.3 Candidatas (`candidatas/`, script `scripts/candidata_lettering_os_icon.py`)
* mesma geometria do v6 (posição, altura 6/7 linhas, largura, espaçamento de 1 px, base nas linhas 36/116) — **o método com os
  glifos binários do v6 reproduz o v6 bit a bit** (verificação automática do script);
* glifos com **meios-tons do JP**: S, C, L e ? usam os valores de cobertura do próprio SELECT/SET? do D2 (o D2 é o mais limpo dos
  dois originais; o mesmo desenho vai para os dois discos, por coerência D1×D2); O = C espelhado e fechado; H/E/A/U/R no mesmo
  idioma (pontas de barra a ~80 %, cantos de curva a 10–15 %);
* placa de 1 px opaca, cantos externos recortados como no v6; vazados só onde a anatomia abre para fora (boca do C, lado do L);
  **nenhum vazado forçado** em O/A/H/U/R (contraformas de 2 px);
* cores/sombra do JP de cada disco; círculo, USOU!! (edição do Mike) e tudo fora das faixas dos rótulos = v6 (verificado).

| arquivo | conteúdo | md5 |
|---|---|---|
| `d2_os_icon_CANDIDATA_lettering_ESCOLHA_USAR.png` | ESCOLHA + USAR? (? com os tons do JP) | bf62e628… |
| `d2_os_icon_CANDIDATA_lettering_ESCOLHA_USAR_interrog_v6.png` | idem, "?" = desenho do v6 com ponta em meio-tom (alternativa, pela rejeição do "?" copiado na v5) | 1cb8c6fb… |
| `d2_os_icon_CANDIDATA_lettering_ESCOLHER_USAR.png` | ESCOLHER (P03, opção B/C) + USAR? | c8cbe615… |
| `d1_…` (mesmos três) | idem com cores/sombra do D1 | 3db3f25b… / 28b2d49a… / aae1d7d3… |

### 2.4 Resultado medido (honesto)
| | massa (px-equiv.) | branco cheio | meios-tons |
|---|---|---|---|
| D2 JP SELECT / v6 ESCOLHA / cand. ESCOLHA | 62,9 / 80,1 / 78,8 | 47 / 80 / 67 | 42 / 1 / 43 |
| D2 JP SET? / v6 USAR? / cand. USAR? (? v6) | 55,2 / 66,0 / 71,8 (70,3) | 34 / 66 / 61 (64) | 57 / 0 / 29 (19) |

* ESCOLHA: desenho mais próximo do SELECT (curvas e pontas em meio-tom, S e C do JP), massa praticamente igual (−1,6 %).
* USAR?: o S e o ? do JP têm mais pixels que os desenhados no v6 → **a massa sobe 6–9 %**; o aspecto fica menos "em blocos", mas
  **não fica mais leve em quantidade de branco**. Ficar realmente mais leve exigiria letras mais estreitas (o caminho da v5,
  rejeitado) — decisão do Mike.
* ESCOLHER: 37 px de miolo (x 1–37), placa até x 0–38; fica ~1 px à direita do centro do SELECT; cabe na célula (P03 §3.4).
* Paleta: 152–161 cores (D2) e 234–245 (D1), dentro do limite P8 de 256.

### 2.5 Folhas (`folhas/`)
`FOLHA_D{1,2}_cel{0,2}_JP_v6_candidatas_4fundos.png`: JP | v6 vigente | candidata | candidata com "?" do v6 | ESCOLHER, nos fundos
xadrez, branco, preto e cinza; faixa do rótulo ×10 com grade de 1 px e guias (magenta = topo das maiúsculas do JP, ciano = base);
ícone inteiro em 1:1 e 2×.

## 3. Pendente / dependente do Mike
1. escolher entre v6 (manter), candidata (tons do JP), candidata com "?" do v6, ou pedir versão mais leve (letras mais estreitas);
2. P03: ESCOLHA × ESCOLHER (opções A/B/C do `DIAGNOSTICO_P02_P03.md` §3.3);
3. autorizar a integração do d1_os_icon_v6 (ou da candidata escolhida) num build do D1 para eliminar o acabamento antigo;
4. depois da escolha: PNG→GIM, ISO de teste, conferência no PPSSPP (janela de Record → ícone ESCOLHA; ← → → USAR?).

## 4. Reprodução
```
build/venv/bin/python traducao/AUDITORIA_GLOBAL_06DEZ/scripts/candidata_lettering_os_icon.py 2 escolha  SAIDA.png [q=v6]
build/venv/bin/python traducao/AUDITORIA_GLOBAL_06DEZ/scripts/candidata_lettering_os_icon.py 2 escolher SAIDA.png
build/venv/bin/python traducao/AUDITORIA_GLOBAL_06DEZ/scripts/folha_lettering_os_icon.py SAIDA.png 0 10 "rot=arq.png" ...
```
Texturas de referência extraídas com `scripts/extrair_texturas.py` (RES.DAT JP D1/D2 em `build/extraido/`, RES.DAT do D1 entregue e da
ISO de teste 22NOV_ap lidos das ISOs, sem modificá-las); índice em `referencias_extraidas/indice_extracao.tsv`.
