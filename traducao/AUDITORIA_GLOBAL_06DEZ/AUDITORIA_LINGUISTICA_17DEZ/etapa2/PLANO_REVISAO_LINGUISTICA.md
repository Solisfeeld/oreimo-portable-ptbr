# Plano para concluir a revisão linguística do D1 e do D2 (17/12/2026)

**Estado: plano para aprovação do Mike. Nada foi executado além das etapas 1 e 2 descritas aqui.** Pedido 9 de
`PROMPT_MIKE_17DEZ_T5_CONFIRMACAO_AUDITORIA_10_PONTOS.md`.

Todos os números foram medidos em 17/12 nos arquivos de cena oficiais. A unidade de contagem é a fala (tipos 100 e 104) com PT.

## 1. Cobertura real das revisões anteriores

### D1: 18.475 falas, 371.652 caracteres JP

| Revisão anterior | Falas | O que cobriu | O que **não** cobriu |
|---|---|---|---|
| Auditoria de fidelidade de 06/11 (`traducao/disco1/auditoria_fidelidade/`): VERIFICADA | 14.398 | JP e PT lidos inteiros e comparados: sentido, omissão, acréscimo, falante, pronome | **naturalidade em PT-BR, pontuação e coerência de estilo** (adaptação natural contava como fiel) |
| Mesma auditoria: FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA | 4.073 | nada semântico (romance, intimidade ou sexualidade com personagem menor, ou romance entre irmãos) | tudo: reservadas a conferência externa ou humana, **nunca feita** |
| Mesma auditoria: divergências | 4 falas + 4 avisos | 7 CONFIRMADAS + 1 SUSPEITA | 7 abertas, hoje nas propostas L23–L26 |
| ST (revisão de pronomes e estado) | 18.475 = ok | passagem rev1 → ok com `revisar_pronomes.py` | — |
| Auditoria linguística, etapa 1 (17/12): varredura automática | 18.475 (100 %) | padrões objetivos: pontuação, espaços, gagueira, repetição, gênero na 1ª pessoa, ortografia (palavras fora do dicionário) | leitura humana do texto |

### D2: 18.681 falas, 369.964 caracteres JP

| Revisão anterior (marca na NT) | Falas | Caracteres JP | O que cobriu |
|---|---|---|---|
| "revisada e integrada" (fases 8–12, IA, JP × PT) | 14.005 | 283.537 | fidelidade e revisão da fase; **ST continua rev1** (sem aprovação editorial) |
| A6 G1: "revisada individualmente JP×PT (F13, IA)" | 1.609 | 31.231 | fidelidade |
| A6 G2: "só verificação objetiva (conteúdo sugestivo com menor)" | 655 | 12.899 | só checagem objetiva: **reservada** |
| A6 G3: "reservada para revisão humana especializada" | 257 | 8.212 | nada semântico: **reservada** |
| A6 G4: "decisão de 07/11 (resolvida pela F13, IA)" | 14 | 388 | fidelidade |
| sem marca de revisão (1.947 sem NT, 193 com outras notas) | 2.141 | 33.697 | nenhuma revisão documentada |
| Etapa 1 (17/12): varredura automática | 18.681 (100 %) | — | padrões objetivos (como no D1) |
| Etapa 1 (17/12): leitura manual JP × PT (cena `_AKYO_0000A` inteira + as 368 do T-5) | 572 | — | sentido, naturalidade, pontuação, diagramação |

As 572 da leitura manual são 247 das fases 8–12, 239 sem marca, 43 G1, 33 G2 e 10 G3. Nas 43 G2/G3, a leitura foi só a do T-5
(escala e layout); a revisão de conteúdo dessas continua reservada.

### O que a etapa 2 (hoje) acrescentou, sem aplicar nada
- 80 propostas por gravidade (`PROPOSTAS_v2.md`); 2 retiradas, 12 novas e 3 reformuladas na conferência individual.
- 310 falas sem pontuação final conferidas uma a uma: 60 propostas.
- 2.429 travessões inventariados com a norma proposta.
- Reticências medidas: o D2 está fora do glossário em cerca de 3.850 lugares.
- Níveis escolares: 123 falas e 8 textos de interface.
- T-6: as 18 falas apresentadas.

## 2. Trabalho restante

Só eu posso ler (fora das reservas). Unidade de medida: o bloco de leitura manual da etapa 1, que foi de **572 falas
conferidas com JP, EN, vizinhas e layout**, num bloco de trabalho em 17/12. Esse é o único ritmo medido. Ele varia com a
densidade da cena e não é promessa de prazo.

| Etapa | Conteúdo | Falas | Blocos de ~570 (estimativa) | Depende de |
|---|---|---|---|---|
| **L0** decisões | Mike decide: 80 propostas, 60 de pontuação, norma T1–T7, reticências (R-A/B/C), níveis escolares (A/B/C), T-6 | — | — | Mike |
| **L1** aplicação das aprovadas | script com backup, registro (`APROVACOES_EDITORIAIS_*`), simulação de layout e regressões (`teste_estado_d2_pos_A6`, `teste_dialogos_escala_100`, `verificar`, `area_segura`); D1 só no `traducao/`, nunca na ISO entregue | conforme aprovação | < 1 | L0 |
| **L2** D2 sem revisão documentada | leitura integral JP × PT, como a etapa 1 | 1.902 (2.141 − 239 já lidas) | ≈ 3–4 | — |
| **L3** D2 revisadas por IA (F8–F12, G1, G4) | passada **linguística** (naturalidade, decalques, pontuação, coerência de termos e de tratamento). A fidelidade já foi revisada: o JP é consultado em toda fala, mas o foco é o PT-BR. Por rota, cena a cena | 15.338 (14.005 + 1.609 + 14 − 290 já lidas) | ≈ 27 | — |
| **L4** D1 VERIFICADAS | mesma passada linguística do L3. A fidelidade já foi verificada em 06/11; o D1 entregue só muda num build novo, autorizado | 14.398 | ≈ 25 | — |
| **L5** aplicação das normas aprovadas | travessão (198 casos para conferir, fora da norma ou a revisar), reticências do D2 (≈ 3.850 se R-A), pontuação final; caso a caso com o JP e com script de apoio | conforme norma | ≈ 2–8 (depende de R-A) | L0 |
| **L6** reservas | D1 4.073 FORA DO ESCOPO; D2 655 G2 e 257 G3 | 4.985 | — | **decisão do Mike** (conferência externa ou humana; não é trabalho meu) |
| **L7** validação | capturas na ISO de teste consolidada (já planejada para T-5/G-9/G-10…) por amostra das falas alteradas, sw 1× e GL 2× | amostra | — | build autorizado |

**Total de leitura que me cabe (L2 + L3 + L4):** cerca de 31.600 falas, ≈ 55 blocos do tamanho do medido em 17/12. A L5 depende das
normas aprovadas.

## 3. Como fazer sem refazer o que já foi validado e sem baixar a qualidade

- **Reaproveitamento:**
  - não se repete a comparação de fidelidade nas falas já VERIFICADAS ou revisadas, mas o JP é lido em toda fala, e qualquer
    dúvida de sentido volta para análise completa;
  - não se mexe em fala aprovada pelo Mike (T-1…T-5, T-8, ST ok do D1) sem novo motivo documentado.
- **Ferramentas:**
  - os scripts da etapa 1 e da etapa 2 separam os casos objetivos (pontuação, espaços, termos do glossário) da leitura humana;
  - a leitura humana é por cena inteira, na ordem da rota, para pegar contexto, tratamento e pronomes.
- **Saída de cada bloco:**
  - propostas com JP, EN, PT, proposto, vizinhas, justificativa e layout simulado;
  - registro de cobertura (`COBERTURA_LEITURA_MANUAL_*.tsv`);
  - nenhuma aplicação sem aprovação.
- **Ordem sugerida:**
  1. L0 e L1, para fechar o que já está pronto;
  2. L2, a parte sem nenhuma revisão;
  3. L3, por rota do D2, que só tem ISOs de teste e pode receber correções antes da entrega;
  4. L4, o D1, que já foi entregue: as correções esperam um build novo autorizado;
  5. L5, depois das normas;
  6. L7, no build consolidado.
- **Entregas:** uma conferência por rota (Kirino, Kuroneko, Saori, Manami, Ayase, Kanako, Sena, extras), no mesmo formato desta
  etapa.
