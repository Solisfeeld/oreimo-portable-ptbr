# Checklist antes de importar as 2.610 traduções do Disco 2

> **Atualização 07/11 (2ª sessão)** — detalhes em `RELATORIO_PENDENCIAS_07NOV.md`. Na cópia
> `humana/…_2610_TRABALHO_07NOV.tsv` estão **resolvidos** os 4 escapes CSV, o `=`, a divergência de `_FAYA_0014A` @32
> (correção ainda aguardando confirmação do Mike), a CURTA de `_GSEN_0021G` @40 e a caixa MEIO de `_GSEN_0011A` @279.
> O formato de importação está pronto em `importacao_preparada/` (0 APROVADA; `validar` = 0 erros). As decisões estão em
> `DECISOES_PENDENTES_07NOV.tsv` (18). A revisão linguística pendente é de 309 unidades (303 + 6), todas para o revisor
> humano. O `＿` de `_GSEN_0007A` @183 foi mantido de propósito (efeito do JP). Os itens abaixo ficam como registro histórico.

Cada item é verificável por arquivo ou comando. "Mike" = aprovação do responsável pelo projeto.

## A. Bloqueios técnicos (resolver primeiro)

- [ ] **Escape CSV** em 4 células `pt-br`: `_DSAO_0012A` @160, `_FAYA_0002A` @124, `_FAYA_0027A` @55, `_LTAM_0002A` @439. Usar o texto das devoluções Codex, que já está correto, ou decodificar a célula. Não importar a célula crua.
- [ ] **`=` sem glifo na fonte** em `_GSEN_0009T` @184. Trocar por um equivalente suportado sem mudar o sentido. É conteúdo restrito: decisão do revisor humano.
- [ ] **`_FAYA_0014A` @32:** a versão do consolidado diverge do JP e da devolução Codex. Usar "Hum, só estou fazendo isso a contragosto porque você pediu, Onii-san, viu? Eu sou uma garota séria......".
- [ ] **Caixa CURTA** (bloqueia no `integrar`) em `_GSEN_0021G` @40. Remover o `＿` herdado: a fala volta a 1 caixa.
- [ ] **Formato de entrada do importador:** `humana_disco2.importar` exige TSV puro com coluna `pt` e `estado=APROVADA`. O consolidado tem `pt-br` e não tem `estado`. Gerar um arquivo de importação novo, sem editar o consolidado, só com as unidades aprovadas.

## B. Decisões de conteúdo (revisor humano / Mike)

- [ ] **As 232 externas: escolher entre FRESCURA e Excel com base no JP.** Nenhuma comparação foi feita; a FRESCURA está no consolidado só provisoriamente. Usar `CONFERENCIA_232.tsv`. Se escolher a versão Excel, tirar antes o nome e os 「」 (130 casos) e rever os `＿` copiados do EN.
- [ ] Revisar com um revisor de japonês as 1.122 unidades restritas: 677 Claude 2, 213 Codex e 232 externas. Ver `COBERTURA_AUDITORIA.tsv`, coluna `verificacao_linguistica` = "NÃO REVISADA — fora do escopo".
- [ ] **Gênero do 店員** em `_FAYA_0028A` @69/@74 (e na integrada @55): conferir no áudio JP e uniformizar. O EN diz "she".
- [ ] Decidir as 8 notas opcionais de `REVISAO_SEMANTICA.tsv` (resultado `OK-NOTA`).
- [ ] **Marcar APROVADA:** só o Mike, unidade por unidade. "Tradução presente" e "revisada sem divergência" não equivalem a aprovação.

## C. Apresentação (decidir; depois testar no PPSSPP)

- [ ] **`＿` a remover:** `_GSEN_0007A` @183 (mesmo nº de caixas sem ele). Avaliar `_GSEN_0011A` @279, onde a divisão em caixas fica mecânica e a caixa 1 termina no meio.
- [ ] **19 falas com REFORMULAR?** (18 externas e `_GSEN_0013T` @126): o construtor cria caixa de continuação. Reformular só se houver forma fiel; nunca cortar conteúdo.
- [ ] **Medida da escala:** 3 linhas passam da área segura (`_FAYA_0006G` @73, `_GSEN_0003A` @52 e @72). Conferir no PPSSPP se o motor escala os espaços dentro de `｛N：｝`. Se sim, corrigir a medida no `construir.py` (`_escala_por_palavra` × `_juntar_escala`): ferramenta compartilhada, **pedir autorização**.
- [ ] **`…` → `...`** nas 2 externas que usam U+2026 (padrão das integradas).

## D. Testes depois do build de teste (nunca na entrega)

- [ ] `python3 ferramentas/auditoria_pre_integracao_d2.py`: 0 BLOQUEANTE e 0 ALTA nas unidades aprovadas.
- [ ] `python3 ferramentas/humana_disco2.py validar <arquivo de importação>`: 0 erros.
- [ ] `python3 ferramentas/verificar.py --disco 2`, `python3 ferramentas/auditar_caixas.py`, `python3 testes/teste_quebra.py`.
- [ ] Build **de teste** em `build/iso_teste/` (nunca em `entrega/`). Depois rodar `testes/verificar_recursos_finais.py`.
- [ ] **PPSSPP, visual (Mike):**
  - as 87 falas com `｛N：｝`, mais 6 das 438; animação por sílaba em `_CKUR_0015A` @53, `_CKUR_0018B` @29, `_GSEN_0011A` @279, `_FAYA_0001A` @111 e `_GSEN_0024A` @25;
  - as 24 falas de 2 caixas;
  - as 4 linhas acima de 484;
  - o ¶ de `_GSEN_0019A` @110.
- [ ] Histórico (△) das mesmas cenas: nenhuma palavra cortada.
- [ ] Disco 1 intocado: `md5sum entrega/Oreimo_Disco1_PTBR.iso` = `53eab2987b900657fc51d702f92518aa`.

## E. As 438 integradas (opcional; mexe em scripts oficiais)

- [ ] Revisar as 98 com gatilho potencialmente sexual (revisor humano).
- [ ] Decidir os 2 `＿` no meio da frase (`_CKUR_0011A` @33 e @43), as 3 REFORMULAR? e a linha de 489 unidades (`_GSEN_0024A` @329). Qualquer mudança passa pelo fluxo normal das cenas, com autorização.

## F. Pendência de arquivo

- [ ] `traducao/disco2/humana/censurados.tsv` sumiu em 07/11, às 14:26, fora desta auditoria. Confirmar se foi intencional; os motivos continuam em `pendentes.tsv`.
