# Parecer de conferência — Reavaliação Crítica V4 (Disco 2)

**Escopo da conferência:** cruzamento das tabelas `TABELA_APROVACAO_43.tsv`, `TABELA_REAVALIACAO_43.tsv` e `TRADUCOES_FINAIS_PROPOSTAS.tsv`, leitura dos três documentos explicativos e exame linguístico das 43 entradas com o contexto resumido fornecido nos TSVs. **Não** foram recebidos nesta etapa os arquivos completos das cenas, o glossário integral, as ISOs ou o áudio japonês; por isso, as inferências sobre contexto são condicionais. Não foram executados testes PPSSPP nem verificados hashes dos arquivos oficiais.

## 1. Conferências estruturais confirmadas

- 43 entradas distintas e 43 identificadores `cena + idx` em cada um dos dois novos TSVs; nenhum identificador duplicado.
- Mesmas decisões, propostas finais e níveis de confiança nas duas tabelas.
- Distribuição: 30 `APROVAR_V4`, 12 `AJUSTAR_V4`, 1 `RETRADUZIR`.
- Confiança: 35 `ALTO`, 8 `MEDIO`.
- As 30 propostas `APROVAR_V4` são textualmente idênticas à respectiva coluna `pt_v4`; as 13 outras propostas diferem da V4.

## 2. Divergência técnica: caracteres do original eliminados na tabela nova

O marcador de largura total `＿` consta no **japonês da tabela original** e desapareceu no japonês da reavaliação nas sete entradas abaixo:

| Cena | @idx | Diferença |
|---|---:|---|
| `_CKUR_0018B` | 85 | `＿` removido; também foi removido dos campos PT anterior, PT V4 e tradução proposta |
| `_FAYA_0002A` | 121 | `＿` removido no JP |
| `_FAYA_0027A` | 83 | `＿` substituído por espaço comum no JP |
| `_GSEN_0002A` | 51 | `＿` removido no JP |
| `_GSEN_0027E` | 13 | `＿` removido no JP |
| `_GSEN_0027E` | 15 | `＿` removido no JP |
| `_GSEN_0028A` | 280 | `＿` removido no JP |

**Ação:** identificar o significado de `＿` na estrutura do projeto (separador de bloco, quebra de linha, marca de extração etc.) antes de aplicar textos. Se for marcador estrutural, restaurá-lo nas posições previstas pelo arquivo oficial. Não inserir nem retirar marcadores com base em suposições. Essa constatação é sobre os arquivos TSV de auditoria; **não** é evidência de que algum arquivo oficial foi alterado.

## 3. Pontos editoriais que merecem uma última correção dirigida

| Entrada | Avaliação e ação recomendada |
|---|---|
| **#6 `_CKUR_0018A @73`** | A V4 `enrolou nos meus olhos um pedaço de pano` é menos natural do que a ordem objeto→destino do PT anterior. Não há fundamento convincente para considerar a reordenação uma melhoria. Preferir `enrolou um pedaço de pano que estava por perto nos meus olhos` ou ajustar para `enrolou um pano em volta dos meus olhos`, se adequado ao contexto e limites da caixa. |
| **#22 `_GSEN_0002A @51`** | A proposta corrige corretamente `学んでる` para `aprendendo`, mas é repetitiva: `aprendendo tudo passo a passo... O que será que estão estudando`. Considerar `Num quarto fechado, o que será que estão aprendendo, passo a passo, senpai? Fuhihihihi!`. Checar registro de senpai e pontuação. |
| **#28 `_GSEN_0009T @163`** | `ツユだく` comporta humor culinário e conotação sugestiva; `tudo encharcado` elimina a metáfora culinária e pode sugerir rascunhos fisicamente molhados. O JP não explicita sujeito nessa oração. A afirmação categórica de que o sujeito *só pode* ser o conteúdo dos desenhos está mais forte do que a evidência disponível. Reavaliar com as falas vizinhas; oferecer 2 redações com trade-offs claros. O nível `ALTO` parece excessivo. |
| **#38 `_KIFK_0003A @86`** | A metade final (`Nem sentiu o coração disparar...`) é boa candidata para `ドキドキ`; porém a primeira metade `passou o óleo com uma cara de quem tava com um saco enorme` continua pouco idiomática e pode gerar conotação indesejada. Considerar `Você passou o óleo com a maior má vontade. Nem sentiu o coração disparar...` — confirmar naturalidade e contexto. |
| **#31 `_GSEN_0022A @28`** | O próprio parecer diz que o glossário registra `お兄ちゃん` como `Onii-chan`, mas aprova `maninho` por precedente local. Verificar se o glossário é mandatório ou se permite equivalentes contextualizados; manter a decisão consistente com a convenção aprovada, sem depender da pendência de outra personagem. |
| **#2 `_CKUR_0017B @88`** | A reavaliação reconhece que `あの人の――` é possessivo interrompido, mas aprova `foi ele—` com confiança `ALTO`. A fala pode depender da continuação; inspecionar a fala seguinte antes de fechar a redação. Não impor `foi dele—`, que isoladamente é pouco natural em português. |
| **#13 `_DSAO_0031A @70`** | `três medidas` restaura `３サイズ`. Porém substituir `――` por um travessão único e mudar a capitalização pode ser apenas escolha editorial; verificar a convenção do projeto e a capacidade de exibição no PSP antes de adotar a pontuação definitiva. |
| **#43 `_LTAM_0003A @1`** | `Viva os Lolicons!` é plausível, mas confirmar se títulos seguem *Title Case*. Sem regra específica, em PT-BR seria mais usual `Viva os lolicons!`, como na fala #39. A interpretação em plural continua defensável, não obrigatória para todo contexto. |
| **#20 `_FAYA_0032A @57`** | `não voltam mais pra casa hoje` é compreensível; `meus pais foram viajar e não voltam mais hoje` pode ser mais fluido mantendo `もう`. Mudança opcional. |

### Ressalva interpretativa adicional

**#17 `_FAYA_0027A @77`:** a ausência de um `ない` explícito em `そこは……` não demonstra, por si só, que `aí não...` seja necessariamente uma tradução errada. Fala elíptica pode veicular recusa, constrangimento ou surpresa conforme atuação. A versão V4 `Ah, aí...` é conservadora e aceitável; só não convém chamar a alternativa de erro sem ouvir/observar a cena.

## 4. Cinco casos ambíguos descritos pelo Claude

O arquivo `CASOS_AMBIGUOS_PARA_DECISAO.md` lista #38 (onomatopeia), #28 (duplo sentido), #6 (ordem sintática), #31 (maninho) e #20 (`mais`), além de duas pendências externas (`店員`, `maninha/mana`). O relatório marcou 0 `CONFERENCIA_HUMANA`, embora declare escolhas editoriais pendentes. Isto não invalida a contagem das 43; **é necessário distinguir decisões opcionais já recomendadas de bloqueios que realmente exigem áudio, imagem ou deliberação humana**.

## 5. Conclusão e autorização recomendada

**Não integrar a partir dos TSVs atuais sem uma checagem técnica dos sete marcadores e uma correção editorial dirigida.** Não há necessidade de recomeçar as 43 entradas do zero: a estrutura geral é coerente e a maioria das propostas parece defensável com base no texto fornecido. Priorizar #28, #38, #22, #6 e #31; checar #2, #13 e #43 por consistência/contexto.

Depois de resolver os pontos, gerar apenas um delta rastreável (`cena + idx`, PT atual, PT final, justificativa, marcadores preservados), comparar os arquivos oficiais com hashes anteriores e proceder à integração **somente após autorização humana explícita**. Os 30 casos ainda sem testes PPSSPP permanecem pendência técnica separada.
