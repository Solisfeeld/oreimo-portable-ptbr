# Relatório final da etapa gráfica — Discos 1 e 2

Período: 13 a 15/11/2026. Trabalho feito só em cópias isoladas, nesta pasta. Para avaliar, comece por `INDICE.md`.

## 1. Situação

- A etapa está preparada para a sua avaliação visual geral. **Nenhuma imagem está aprovada** e nada foi integrado.
- São 491 candidatas (`MANIFESTO_CANDIDATAS.tsv`): 328 do Disco 1 e do material comum, o resto do Disco 2.
- Todas passam na conferência de codificação: entram no formato P8 da textura japonesa sem perda.
- 14 itens têm alternativas guardadas à espera da sua escolha (`ALTERNATIVAS_PARA_ESCOLHA.md`).
- 41 itens permanecem em japonês, com o motivo registrado (`RECURSOS_AINDA_EM_JAPONES.tsv`).

## 2. O que não foi tocado

- As ISOs japonesas.
- A ISO de entrega do Disco 1 (md5 53eab298…) e a candidata F14 do Disco 2.
- As cenas, os construtores e os consolidados oficiais.
- O SAVEDATA real e o do projeto: conferido "INALTERADO" depois de cada execução do PPSSPP.
- Os 2.610 motivos de reserva do Disco 2; `exportar` não foi executado.
- Nenhuma ISO antiga foi apagada. Só as ISOs temporárias de teste de cada rodada, criadas por mim, foram removidas.

## 3. Critérios aplicados

1. **Referência:** o original japonês do próprio disco. As diferenças entre os discos são respeitadas (cores, estilo
   dos letreiros, ornamentos).
2. **JP × EN × PT (sua orientação de 15/11):** não presumir tradução. Para cada imagem com texto, ver o que o
   japonês faz, o que o inglês fez e decidir pela função do texto: manter o japonês, seguir o inglês ou adaptar.
   Resultado neste lote:
   - rótulos e contadores de interface: adaptados (Extras, HUD);
   - CG226B: "Love" do inglês, por decisão sua;
   - cartões os01–07: nomes do inglês, por decisão sua;
   - CG312A: adaptada, provisória;
   - ícones de Record, cartões bloqueados, marca-d'água "Omake Scenario": mantidos.
3. **Menor intervenção:** onde o gerador aprovado já acerta o estilo, só os parâmetros mudam (cores dos menus,
   "g" do "Pegou!", formatação dos letreiros do Disco 1).
4. **Nada de pixels inventados quando existe fonte limpa:** "???" do `bd_smenu`, ícones dos Extras e arte dos
   cartões vêm do JP; os nomes dos cartões e o "Love" vêm do inglês, sem nova renderização.
5. **Alternativas:** na dúvida, a mais fiel ao japonês fica como candidata e as outras ficam guardadas.

## 4. Resumo por grupo

| Grupo | O que foi feito | Estado |
|---|---|---|
| A. Fonte | Acento do "Á" deslocado 2 px (só esse glifo) | visto nos dois discos |
| B. Avisos de ficção | Marca-d'água do logotipo restaurada (CG200A, CG300A) | não exibidos nos percursos |
| C. Interface | Balão "página"; abas auto/pular do Disco 2; ESCOLHA e USAR? em letras de pixel, USOU!! preservado | abas e ícones do Disco 2 vistos |
| D. Carimbos dourados | v11: ponta P3, Medium, frases 31 e "Kyousuke" 26, contorno e sombra como o JP | uso no jogo não localizado |
| E. Balões de réplica | 323 com o degradê do miolo; 61 do Disco 2 com o anel na cor da borda; "Era só vir como Bajeena" | 13 vistos |
| F. Minijogo | Nomes (`bd_smenu`), botões, HUD, letreiros de missão dos dois discos | Disco 2 percorrido no jogo |
| G. Extras | Rótulos do Disco 2 | versão de 6 ícones vista |
| H. "Pegou!" | 119 cut-ins com o "g" compacto | 3 vistos |
| I. CGs com texto | CG226B com "Love"; CG312A com o título em PT (provisório) | não alcançadas |
| J. Cartões | Nomes da versão inglesa sobre o cartão japonês | não alcançados |

O histórico detalhado dos lotes 1 a 7 está em `RELATORIO_GRAFICO.md`; o do lote 8, em
`PREVIAS_PARA_AVALIACAO/LOTE_08/LEIA-ME.md`.

## 5. Testes

- **Automáticos:** codificação sem perda de cada candidata (`scripts/verificar_codificacao.py`) e auditoria contra
  o JP (`AUDITORIA_CANDIDATAS.tsv`: dimensões, número de cores, transparência, borda).
  - A auditoria marca "VER" em 323 balões e 74 cut-ins. Não é defeito novo: nos balões é o próprio degradê
    corrigido; nos cut-ins é a paleta de 256 cores sobre a arte, como na versão anterior.
- **PPSSPP:** perfil e SAVEDATA descartáveis, uma execução por vez, ISOs de teste temporárias. Todas as execuções
  estão em `TESTES_PPSSPP.tsv`.
- **Descoberta do lote 8:** o minijogo do Disco 2 abre pelos Extras desde a tela de título. Isso permitiu ver no
  jogo vários recursos que constavam como inacessíveis. O do Disco 1 continua sem acesso.
- **O que vi no jogo é validação técnica automatizada, não aprovação visual sua.**

## 6. Limitações

- **Não alcançados no PPSSPP:** "Missão Cumprida!", "Missão Completa!" e o botão "Próximo" (exigem vencer a
  fase); `et_icon2` e os cartões (Cenários extras bloqueados); CG226B e CG312A (rotas avançadas); carimbos, avisos
  de ficção e balão "página" (gatilho não localizado); todo o minijogo do Disco 1.
- **Amostragem:** 13 de 323 balões e 3 de 119 cut-ins foram vistos no jogo.
- **CG312A:** o termo do título é provisório e a fonte de pincel não reproduz toda a aspereza do original.
- **CG226B:** no inglês a inscrição rosa desce em dois níveis (LO / VE); mantive como está.
- **Letreiros do Disco 2:** "Fracassada!" define o corpo comum das palavras de baixo (23 px de altura, contra 27
  da palavra inglesa do JP).
- **Revisão de tradução dos balões:** feita por mim, não é revisão humana.

## 7. Depois da sua avaliação

1. Ajustes que você pedir, ainda em cópia isolada.
2. Escolha das alternativas.
3. Integração controlada das candidatas aprovadas, com a fala @100 de `_DSAO_0003T` junto do balão do Bajeena.
4. Decisão sobre o Disco 1: as candidatas dele só entram na entrega com autorização expressa.
5. Testes finais e preparação das duas ISOs de entrega.
