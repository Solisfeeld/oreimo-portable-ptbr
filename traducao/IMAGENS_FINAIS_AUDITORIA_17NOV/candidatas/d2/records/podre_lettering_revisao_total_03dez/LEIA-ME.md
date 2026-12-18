# ORN149 PODRE — revisão total do lettering, incluindo a P (03/12) — CANDIDATAS, nada aprovado

A etapa artística foi reaberta sobre a C pré-aprovada. Só o ícone 128×128. Nada foi formalizado ou consolidado e nenhum derivado
foi gerado. O manifesto, a A3, o ORN120, os demais Records, o D1, as ISOs e os builds ficaram intocados.

| | O que é | sha256 |
|---|---|---|
| **C** | controle: a matriz pré-aprovada, cópia byte a byte | 414c0c37504ac11b95e79a808cd73e3a17fe3f853fc9e25735f2c6a13460a960 |
| **F** | a C com a **P redesenhada**; O, D, R, E e disposição iguais às da C | 40ff51e68d95dea96ddacdcb450567b2232d417b813e6c3502a8272c19e9c9a8 |
| **G** | **família unificada**: P redesenhada + O, D, R, E da referência; hierarquia revista | bdd7c1bf562a7c1b0e6872c2590c21979a191c205a84623f1081ab5f9af85bc9 |

## Leitura crítica da C (o que motivou a revisão)

- **P (herdada da cc4b).** É a letra mais pesada: traço p50 de 4,75 e p90 de 7,25, com uma cunha na base da haste. A silhueta
  esquerda tem dois calombos, o bojo é largo (21 px) e a contraforma é torta. Ao lado da D nova, limpa, ela parecia de outra fonte.
- **Família partida.** A D vem da referência e é limpa, mas O, R e E são cc4b, de contorno mole e terminais em gota. A O cc4b inclina
  37,6°, bem mais que as outras, e parece "cair".
- **Já estava bom e foi mantido:** a disposição (POD na base do P, RE descendo, como ROT/TEN), os espaçamentos e a leitura no pequeno.

## A P redesenhada (F e G)

- **Liberdade real:** só y ≈ 11–34 px. O topo encosta na fumaça do anexo 22 e o pé é a região do pé aprovada; as duas ficam byte a byte.
- **Ajuste da P da referência limpa (anexo 26):**
  - altura 32,6, itálico 8°, rotação −3°, traço 5,0;
  - posição escolhida por busca que maximiza a coincidência com a P atual, com peso 4× junto das zonas fixas para dar continuidade
    no topo e no pé.
- **Fusão por campo de distância:**
  - P antiga até 1,6 px das regiões protegidas, P nova a partir de 3,0 px, transição linear entre elas;
  - 0 px mudados na zona fixa;
  - sem degrau visível na borda da fumaça do anexo 22: a fumaça gerada muda no máximo 47 níveis em 4 px do anel de 2 px (folha 3).
- **Resultado:**
  - haste reta, bojo regular, serifa superior, pé discreto, sem os calombos;
  - continua sendo a inicial mais pesada (traço 4,91, como o R do ROTTEN, 5,75);
  - largura de 21,25 para 19,5 px; contraforma de 53 para 45,8 px²;
  - mesma altura e mesmo espírito.
- **Testes descartados:**
  - suavizar a P cc4b: engorda e continua mole;
  - fundir só 40–70 % com a referência (H interna): os calombos voltam;
  - usar a P da referência sem alinhar: a haste não encontra o pé e vira um "ℓ".

## G — família unificada

- **O:** da referência, oval mais regular, 30,7°.
- **D:** da referência, 1,05× (alt. 25,1). É a "coluna" da palavra, como o T1 do ROTTEN.
- **R:** da referência, mais em pé (11,7°), com perna reta e serifada.
- **E:** da referência, 0,96×, braços reforçados de 1,5 para 2,0 px.
- **Pesos:** P 4,91; O 4,03; D 4,37; R 4,04; E 3,72. A P lidera e as outras variam de propósito, numa faixa estreita.
- **Alturas:** 33,0 / 19,1 / 25,1 / 22,1 / 23,4, alternadas, sem redução progressiva.
- **Inclinações:** 22° / 31° / 25° / 12° / 18°, cada letra com a sua.

## Avaliação

| Critério | C | F | G |
|---|---|---|---|
| Fidelidade ao JP (conceito "podre", impacto) | ok | ok | ok |
| Proximidade do EN sem exagero | boa | boa | **a melhor**: o ROTTEN é um serifado condensado desgastado, como esta família |
| Coerência da família | partida (D limpa, O/R/E/P moles) | melhor, ainda partida (P/D limpas, O/R/E moles) | **una** |
| P como letra | fraca (calombos, cunha) | **boa** | **boa** |
| Elegância | boa | boa | **a melhor** |
| Variedade entre as letras | boa | boa | **boa**: alturas e inclinações alternadas, R em pé dá ritmo |
| Ondulação e disposição | ROT/TEN | igual | igual, D um pouco mais alto |
| Espaçamento (menor / médio, alvo 3,55) | 1,33/4,39 · 2,02/3,59 · 1,51/3,54 · 1,38/3,77 | 1,33/4,54 · 2,02/3,59 · 1,51/3,54 · 1,38/3,77 | 1,33/4,44 · 2,37/3,50 · 1,40/3,74 · 1,40/3,89 |
| Leitura a 128 e no pequeno | boa | boa | **a melhor**: R e E mais nítidos |
| Limpeza (soltos, buracos, componentes < 6 px) | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| E até a borda direita | 4,0 px | 5,1 px | 5,25 px |

**Recomendação: G.**
- É a única em que as cinco letras parecem da mesma família.
- A P passa a ser uma P de verdade sem perder o peso de inicial.
- Fica mais próxima da linguagem do ROTTEN sem ser mais estilizada que ele.

**F** é a alternativa conservadora, se o Mike quiser manter a textura mais "mole" das O, R e E da C.

**Pontos de atenção (G)**
- P–O continua o par mais aberto (4,4). É o espaço sob a barriga do P, o mesmo nas três; fechar mais faria as letras se tocarem.
- Os braços do E têm 2,0 px (o ROTTEN tem 1,95), legíveis no pequeno simulado. Conferir no PPSSPP.

## Validação (medidas.json de cada pasta; auditoria_defeitos.json)

- C, F e G:
  - 128×128, 256 cores (até 256), transparente (255,255,255,0);
  - **ciclo GIM 5 idêntico**.
- Personagem, caveira, cópia EN, junção, pé do P e fumaça do anexo 22 **byte a byte iguais**. Fora da região das letras, a imagem é
  idêntica à matriz.
- **Brilho:** contagem do vermelho forte no raio 36 = matriz 1510 · C 1556 · F 1555 · G 1540. Ela só muda pelos contornos das letras;
  o brilho em si não muda.
- **Vermelho (239,0,0):** a cor não muda. A contagem fica entre 6100 e 6132 pixels, conforme o fundo que as letras cobrem.
- **Paleta:** erro médio 1,66–1,67 em F e G (C 1,61); 133–148 pixels opacos levados à cor opaca mais próxima, para não abrir alfa.
- **Alfa parcial cercado de opacos fora do miolo:** 1 ponto em F e 2 em G, todos com alfa 238–239, invisíveis. O ponto de alfa 112 da C
  (fresta do vórtice entre O e D) não existe mais em G.

## Arquivos

- `C/`, `F/`, `G/`, um por candidata:
  - PNG;
  - `letras_8x.npz`;
  - letras brancas e contorno+fumaça isolados;
  - `px_alterados_vs_C.png`, `mascara_regiao.png`;
  - `SIMULACAO_pequeno_64x48_nao_e_derivado.png`;
  - `medidas.json`.
- `P_8x.npz`: P cc4b × P redesenhada.
- `medidas.json`: parâmetros da P e do E, e as três candidatas.
- `auditoria_defeitos.json`.
- Folhas, também copiadas para `IMAGENS_FINAIS_AUDITORIA_17NOV/folhas/`:

| Folha | Conteúdo |
|---|---|
| 1 | ícones 1×/3× nos quatro fundos (JP, EN, C, F, G) |
| 2 | 6× e 12× |
| 3 | detalhes 24× (P, O–D, D–R, R–E) |
| 4 | letras isoladas, máscaras e mapas |
| 4b | a P |
| 5 | pequeno simulado |
| 6 | tabela |

Reprodução, a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/` com `build/venv/bin/python`:
1. `podre_lettering_revisao_total_03dez.py`
2. `folha_podre_lettering_revisao_total_03dez.py`

Nenhum dos dois sobrescreve nada. As rodadas anteriores (`podre_lettering_rodada_final_03dez/`, rascunhos e auditoria da C) ficam
intactas.

**Plano posterior preservado:** pequeno, Pegou limpo, os 6 px da sombra, documentação, formalização e PPSSPP. Ele só roda depois da
escolha do Mike.
