# ORN149 PODRE — aprovação definitiva e formalização no manifesto 22NOV_ao (03/12)

## 1. Aprovação do Mike (03/12), registrada como dada

O Mike aprovou definitivamente os **três formatos do ORN149 (PODRE), derivados da matriz J**:

| formato | arquivo | sha256 | md5 |
|---|---|---|---|
| ícone 128×128 (matriz J) | `ORN149_ornament.png` | cb832959609bc12658399c0a4728589d3b0e64f4bde45fc55cc0f3c9bbe6cb40 | 8582ff1100e9c6888ec4dfb19e163815 |
| pequeno 64×48 | `ORN149_main.png` | b29dd4ae75d28205fbe68a0dbcfb4433a2e4d3c81517303a4c0652dbcad64739 | f033d37106bf91d52a93c9bdf23d1ef1 |
| cut-in 128×128, **opção A** | `CUT_ORN149.png` | 9bc76ba4729568f31a99e9fe59fc4f715abf838e015f5119a9bf30da8eabb04a | ea513fb45f0d530cb6281b604c6bfa51 |

- **Escolha do cut-in A.** A **variante B** (`alternativa_B/CUT_ORN149.png`, md5 38188cd0…) fica **exclusivamente como alternativa
  experimental documentada**. Não entra em manifesto.
- **Também aprovados** pelo Mike, com o trabalho artístico encerrado e sem novas propostas:
  - a família condensada J, a hierarquia e a composição;
  - o P atrás da cabeça e a borda vermelha;
  - fundo, vórtice, brilho e correção de cor;
  - a recuperação da personagem do EN;
  - o método de refino do pequeno;
  - a camada limpa do "Pegou!" e o cut-in A;
  - a **não aplicação** da correção dos 6 px;
  - as limitações de paleta documentadas.
- Os três PNGs ficam preservados byte a byte (0444). Nenhum arquivo de imagem foi tocado nesta etapa.

## 2. Última conferência técnica (somente leitura) — sem defeito concreto

Arquivos em `conferencia_final/`:
- `conferencia_final.json` (`ok = true`);
- folha `ORN149_PODRE_J_conferencia_final_cut_593px_03dez.png`.

Script: `scripts/conferencia_final_ORN149_J_03dez.py`.

| ponto | resultado |
|---|---|
| Integridade | sha256 e md5 dos 3 conferem. 128×128 / 64×48 / 128×128. 256 / 235 / 256 cores (≤ 256). Transparência canônica (255,255,255,0). Ciclo GIM formato 5 (P8) idêntico nos 3. `SHA256SUMS` ok |
| Os 593 px do cut-in fora da região do lettering | A matriz é idêntica ali. A diferença vem só da requantização da paleta do cut-in. Por região: vórtice/fundo 320, zona do Pegou 152, transparente-na-matriz 66, caveira 30, personagem 25. Erro contra a composição exata: J média 3,33 / máx 18,4; F1 2,67 / 18,0. Todos os 593 ficam a ≤ 18,4 do exato nos dois cuts |
| Os 72 px com diferença pré-multiplicada > 8 (J × F1) | Zona do Pegou 36, personagem 13, vórtice 13, caveira 5, transparente 5. A J fica mais perto do exato em 36 e a F1 em 36: ruído simétrico de quantização. Maior caso: (90,54), J (245,50,50,255) × F1 (246,87,87,241), exato pré-mult. (229,4; 67; 67; 240,3), erro J 17,0 / F1 15,2 |
| Personagem, vórtice, Pegou | Sem deterioração. Erro × composição: personagem 0,67/17,8 (F1 0,63/18,0); vórtice 0,45/17,0 (0,39/17,0); zona do Pegou 2,38/18,4 (2,37/18,4). Pegou opaco 0,09/4,0, idêntico ao cut aprovado. Personagem do ícone idêntica à F1 |
| Borda vermelha cabeça–P | 15 linhas conferidas, 0 falhas no ícone e no cut A. O cut é requantizado, por isso não é byte a byte igual ao ícone nessa faixa (esperado) |
| Pequeno O–D e R–E | Brancura nos vãos: P–O 94,6, O–D 130,5, D–R 122,3, R–E 107,6. O pior da J (130,5) fica abaixo do pior do EN ROTTEN (168,5) |
| Coerência medidas × relatórios | Todas verdadeiras. O glossário das métricas está no JSON: alfa, pré-multiplicado, erro de paleta 0,73, erro × composição exata 0,74/18,4, diferença visível, cor reta, erro da paleta do ícone 1,63 e o "32,2" |

Diferença visível (composta sobre preto, branco e cinza) nos 593 px: média 4,96, máx 46,2. Fica acima de 8 em 92 px e acima de 16
em 22. O máximo vem de dois cuts que erram em sentidos opostos, cada um a ≤ 18,4 do exato. Não foi feita outra rodada artística.

## 3. Manifesto 22NOV_ao (criado; o 22NOV_an fica intocado)

| | |
|---|---|
| novo | `IF/MANIFESTO_IMAGENS_FINAIS_22NOV_ao.tsv`, sha256 **fbe8a97bbbc967e70feb38e0c93e755d7c030b3923e135f6bc4afba268caec0d**, 0444, 578 linhas |
| anterior | `IF/MANIFESTO_IMAGENS_FINAIS_22NOV_an.tsv`, sha256 6767f39f… (conferido de novo depois: inalterado) |
| script | `IF/scripts/manifesto_ORN149_22nov_ao.py`: confere o sha do an, não sobrescreve, confere md5/sha256 dos PNGs e recusa texto pendente da A3 |
| comparação completa | `IF/COMPARACAO_MANIFESTOS_22NOV_an_x_ao.md` e `.tsv` (`IF/scripts/comparar_manifestos_22nov_an_ao.py`) |

- **Linhas alteradas: só 482, 550 e 551**, em 19 células. As outras 575 linhas são idênticas byte a byte.
- Nas 3 linhas, `disco`, `recurso`, `grupo`, `original_jp` e `destino_integracao` não mudam. Mudam `candidata_escolhida`,
  `caminho_completo`, `md5`, `sha256`, `aprovacao_visual` e `observacao`, que preserva o caminho, o md5, a aprovação e o ppsspp anteriores.
- A coluna `ppsspp` só mudou na 482 ("não testado no jogo (só textura)"); na 550 e na 551 já tinha esse texto.
- Linhas com texto pendente da A3 no D2: 7 no an, 5 no ao (saem a 482 e a 551).

## 4. A3

- `sobrepor_manifesto.py`:
  - `MANIFESTOS["22NOV_ao"]` com o sha256 acima;
  - **`PADRAO = "22NOV_ao"`**;
  - `PENDENTES_LISTA -= {('2', 'image_main/ORN149.gim')}`.
- Backup anterior: `execucoes/sobrepor_manifesto_ANTES_22NOV_ao.py.txt` (0444). Nada mais mudou na A3.

## 5. Testes — esperado × obtido (todos executados em 03/12)

| teste | esperado | obtido | log / pasta |
|---|---|---|---|
| `testes_a3.py` | 32/32 | **32/32**, saída 0 | `execucoes/testes_a3_22NOV_ao.log` |
| teste_anel_continuo | OK | **OK** (4 OK; C: 91 balões, 0 escurecidos) | `execucoes/teste_anel_continuo_22NOV_ao.log` |
| teste_faixa_branca | OK | **OK** (3 OK; 0 balões com faixa) | `execucoes/teste_faixa_branca_22NOV_ao.log` |
| teste_fundo_bordas | OK | **OK** (2 OK; 0 com fio no miolo) | `execucoes/teste_fundo_bordas_22NOV_ao.log` |
| teste_residuo_verde | OK | **OK** (2 OK; 0 com resíduo) | `execucoes/teste_residuo_verde_22NOV_ao.log` |
| teste_acabamento_contorno | OK | **OK** (2 OK; 0 das 91 com defeito) | `execucoes/teste_acabamento_contorno_22NOV_ao.log` |
| Simulação ORN149 isolada (F14, só leitura) | 3 linhas, 0 fora, 4 entradas RES.DAT, sem divergências | **3 / 0 / 4**, divergências [], OK | `execucoes/03dez_D2_ORN149_22NOV_ao_simulacao/` |
| Simulação D2 completa `--hud` (F14, só leitura) | **232** linhas entram, 5 fora (ver §5.1) | **232 / 5**, 371 entradas RES.DAT, 4 first.dat, divergências [], OK | `execucoes/03dez_D2_completo_hud_22NOV_ao_simulacao/` |

### 5.1 Correção da contagem esperada (233 → 232)

O plano dizia que a simulação completa do D2 teria 233 entradas. **Esse número estava errado no meu plano** (`PREPARACAO_FORMALIZACAO.md`
§1.2): não houve falha de teste.
- Na simulação do 22NOV_an (`execucoes/02dez_D2_completo_hud_22NOV_an_simulacao/`) entravam 230 de 237 linhas, com 7 fora por estado:
  453, 459, 482, 541, 546, 547 e 551.
- A linha **550 (ícone ORN149) já entrava** no an, com o PNG de 18/11, porque o texto de aprovação dela não tinha palavra pendente.
- Por isso, no ao, só a 482 e a 551 passam a entrar: 230 + 2 = **232**, com 5 fora (453 CUT_ORN120, 459 CUT_ORN126, 541 main ORN120,
  546/547 ORN126).
- Nas entradas do RES.DAT: 368 + 3 = **371** (CUT em 2 entradas + main em 1; a entrada do ícone já existia e só troca o conteúdo).
- A correção foi documentada antes de aceitar o resultado. O resultado bate exatamente com a expectativa corrigida.

### 5.2 Destinos, integridade das texturas e outros Records

Comparação linha a linha das saídas an × ao da simulação completa:
- **as únicas diferenças são as do ORN149**:
  - linhas 482 e 551 novas;
  - linha 550 com outro candidato e outro GIM;
  - entradas `image_cutin/CUT_ORN149.gim`, `script/_GSEN_0011A/000/002image_cutin/CUT_ORN149.gim` e `image_main/ORN149.gim` novas;
  - `image_ornament/ORN149.gim` com novo conteúdo.
- **Nenhum outro Record mudou.** ORN102, ORN103, ORN120, ORN126 e os demais estão idênticos.

As 3 linhas do ORN149 têm a mesma validação nas duas simulações:
- md5 e sha256 ok;
- dimensões iguais às do JP;
- formato GIM do JP = 5 (P8);
- ciclo codifica→decodifica com **0 px visíveis** diferentes;
- resultado PRONTO.

| entrada RES.DAT | sha256 depois (GIM gz) |
|---|---|
| `image_ornament/ORN149.gim` | 6d1248aaddb18e5f… |
| `image_main/ORN149.gim` | 886723d5e99bda54… |
| `image_cutin/CUT_ORN149.gim` e `script/_GSEN_0011A/000/002image_cutin/CUT_ORN149.gim` | 2323872ab6abe993… |

`alfa_igual_jp = False` é informativo e esperado: o alfa do PT é outro. O mesmo acontece em ORN102 e ORN103 já aprovados e em 199
linhas do D2.

### 5.3 `VALIDACAO_TECNICA.tsv`

As 3 linhas foram **acrescentadas**: as antigas, 43–45, ficam. O script é `IF/scripts/validacao_tecnica_ORN149_22nov_ao.py`, com as
mesmas métricas de `validar_candidatas.py`; o backup está em `IF/_historico_validacao/`.

| | tamanho = JP | alfa | cores | GIM | ciclo | px ≠ JP | isolados | verdes | técnico |
|---|---|---|---|---|---|---|---|---|---|
| ícone | sim | 0–255 | 256 | 5 | 0 | 10111 | 2 | 0 | OK |
| pequeno | sim | 0–255 | 235 | 5 | 0 | 3024 | 0 | 0 | OK |
| cut-in A | sim | 0–255 | 256 | 5 | 0 | 15064 | 3 | 0 | OK |

**Os 5 px "isolados" diferentes do JP foram examinados: não são defeito.** São ruído de quantização da paleta, invisível:
- ícone (15,60) e (50,75): (255,252,252) no lugar do branco (255,255,255), diferença máx. 3;
- cut-in, nos mesmos 2 pontos: (255,254,254), diferença 1;
- cut-in (37,17): (41,26,29) no lugar de (50,26,29), num fundo escuro uniforme (41,26,29), diferença 9.

Nenhuma alteração foi feita.

## 6. PPSSPP — NÃO REALIZADO

O procedimento está em `PROCEDIMENTO_PPSSPP_ORN149.md`:
- ponto de obtenção: `_GSEN_0011A`, bloco 143 (cut-in 49) e bloco 144 (concessão do Record 49), logo depois do @140;
- janela de uso do PODRE: bloco 172 → 193;
- caminho a partir do prólogo;
- ISO, conferência dos três formatos e registro.

**O teste no PPSSPP não foi feito e nenhuma ISO foi gerada.**

## 7. Não alterado nesta etapa

- Os 3 PNGs aprovados e a variante B.
- O manifesto 22NOV_an.
- O ORN120 e os demais Records (comprovado pela comparação an × ao e pela simulação).
- O D1.
- As consolidações anteriores (`../ORN149_definitivos_03dez/`, `_anexo24_03dez/`, `_F1_03dez/`).
- As ISOs e os builds.
- Nenhum método foi aplicado retroativamente. Os documentos desta pasta alterados nesta etapa têm a versão anterior em
  `historico/ANTES_formalizacao_22NOV_ao/`.

## 8. Próximo passo para a integração definitiva

1. **Com autorização do Mike**: gerar a ISO de teste do D2 pela A3 (`--aplicar`, completa com `--hud`, sobre a F14) →
   `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ao.iso`, e rodar `testes/verificar_recursos_finais.py`.
2. **Mike**: o teste no PPSSPP pelo `PROCEDIMENTO_PPSSPP_ORN149.md`.
3. O resultado vai para o próximo manifesto (22NOV_ap), coluna `ppsspp`.
4. Pendências gráficas do D2 que continuam fora da A3:
   - pequeno e cut-in do ORN120 (só formalização);
   - ORN126 (ícone, pequeno e cut-in);
   - bd_thelp01;
   - as 14 candidatas de degraus pontuais (aguardam o Mike).
