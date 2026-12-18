# T-8 (Dicas O.R.E.) — títulos longos do D1: nova diagramação da SIMULAÇÃO (15/12/2026)

Pedido: `AG/PROMPT_MIKE_15DEZ_T8_DICAS_TITULOS_LONGOS_LAYOUT.md`. **Estado: diagramação APROVADA VISUALMENTE pelo Mike em 16/12 (`AG/PROMPT_MIKE_16DEZ_G8_APROVACAO_ORN149_T8_DIAGRAMACAO.md`); análise técnica em `ANALISE_TECNICA_16DEZ.md`; T-8 continua PENDENTE até a validação no PPSSPP.** **16/12 (tarde): teste em memória feito, resultado em `teste_memoria_16dez/LEIA-ME.md`: título em 2 linhas não suportado pelo jogo; descrição deslocada funciona.** É só a
apresentação da simulação: nenhum texto mudou, nada foi aplicado, nenhuma ISO, nada no manifesto. A folha de 06/12
(`AG06_dicas_sobre_icone/revisao_E4/simulacao/SIM_titulos_longos_D1.png`) fica como está.

## O que mudou na composição
* Base idêntica: o script reproduz a folha de 06/12 pixel a pixel antes de mudar o layout. Mesmo fundo, interface, pontilhado
  (x 296–440, y 40–170), fonte aprovada, escalas (título 0,81, corpo 0,68), cores, contorno, x 55 e entrelinha 24.
* **Título:** quebra só em espaço, terminando antes do pontilhado (até x 293, 3 px de folga para o contorno). A 2ª linha fica 28,5 px
  abaixo (a entrelinha do corpo na escala do título). Os seis títulos passaram a ter 2 linhas.
* **Descrição:** desce exatamente uma linha (24 px) para dar lugar à 2ª linha do título; as quebras da descrição não mudam.
* Onde a quebra pelo maior trecho partiria uma expressão, usei a quebra natural (mesmos caracteres):

  | título | quebra usada | a quebra pelo maior trecho daria |
  |---|---|---|
  | 2536 | Um dos lugares aonde Manami / quer ir na viagem escolar. | (a mesma) |
  | 2542 | Quanto mais chance / de vencer, melhor | … de vencer, / melhor (palavra solta) |
  | 2578 | Papel absorvente / da tradicional loja de washi | … da tradicional / loja de washi (parte o nome) |
  | 2593 | Irmão mais velho da Kirino, / não é? | … Kirino, não / é? |
  | 2670 | Nem Buda aguenta / mais de três vezes | … mais de três / vezes |
  | 2728 | Não tem como minha irmã ser / tão fofa assim | (a mesma) |

## Medido (`medidas_diagramacao.json`)
* Pixels de texto dentro do pontilhado, antes → depois: 2536 1.931 → 0; 2542 472 → 0; 2578 1.063 → 0; 2593 51 → 0; 2670 401 → 0; 2728 1.101 → 0.
* Texto no rodapé (y ≥ 244): 0 nas seis. A página mais justa é a 2542 (6 linhas de descrição), com a última tinta em y 241.

## Atenção (técnico, não verificado)
É uma SIMULAÇÃO de diagramação. Não está verificado se o jogo aceita quebra de linha no título das Dicas, nem onde ele põe a 2ª linha
e a descrição. Isso só se confirma no PPSSPP, se o Mike aprovar este caminho.

## Arquivos
* `SIM_titulos_longos_D1_diagramacao_15dez.png` (folha corrigida), `medidas_diagramacao.json`, `geracao.log`.
* Script: `AG/scripts/t8_dicas_titulos_longos_layout_15dez.py` (reaproveita `e4_simulacao_dicas.py` e `conferencia_textual_06dez.py`).
