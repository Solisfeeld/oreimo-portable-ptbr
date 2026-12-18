# Indicadores do projeto por disco — 07/12/2026 (item 6 do pedido de continuidade pós-A6)

Só contagens medidas nos arquivos oficiais, no manifesto 22NOV_ap, na matriz `COBERTURA_JOGO_D1_D2_v2_posA6_06dez.tsv` e em
`OCORRENCIAS_06DEZ.tsv`. Nenhum percentual estimado. **Simulação não conta como teste no jogo**, e PT preenchido não é cobertura de jogo.
Estados detalhados: `ESTADOS_COBERTURA_SEPARADOS_06DEZ.md`.

| indicador | Disco 1 | Disco 2 | os dois |
|---|---|---|---|
| **tradução textual — cenas** | 18.852 de 18.852 unidades com PT | 19.004 de 19.006 (faltam as 2 de depuração de `_AASTARTPOINT`) | 37.856 de 37.858 |
| tradução textual — fora das cenas | envpsp: 0 tokens japoneses sem PT; Álbum 87/87; Fluxograma 0 faltando | envpsp: 0 tokens japoneses sem PT; **Álbum 58/71** (13 reservados); Fluxograma 0 faltando; balões: 9 reservados em JP | Álbum 145/158 |
| **revisão editorial** | 18.852 com ST ok; entrega aprovada | ST ok 0. Revisões registradas nos relatórios: G1 1.628 (JP×PT pela IA), G2 665 (só verificação objetiva), G3 260 (reservadas a revisão humana), G4 14 (aguardam o Mike), 18 do tipo 104 (aguardam o Mike), 43 da V4 sem ST; nenhuma aprovação do Mike registrada por unidade | — |
| **localização gráfica** (manifesto 22NOV_ap) | 340 linhas, 0 pendentes para a A3; ocorrências abertas só registradas (AG02/AG03/AG04/AG14) | 236 linhas (+1 comum): **232 entram, 5 fora** (ORN120 ×2, ORN126 ×3, pendentes); abertas: P03/P05/P10/P11/AG05/AG07/AG09/AG10 (candidatas aguardam o Mike), P04 Sim/Não (EBOOT, depende de autorização), P08 (texto) | 577 linhas |
| **integração** | ISO de entrega (md5 53eab298) | Textos: tudo nos arquivos oficiais (A6 + tipo 104 em 06/12). Gráficos: pela A3 sobre uma ISO. **ISO com o estado oficial pós-A6: não gerada** (plano em `PLANO_ISO_TESTE_D2_POS_A6_06DEZ.md`) | — |
| **reprodutibilidade** | OBJ dos oficiais = entrega, salvo 4 cenas (M7); build exige `OREIMO_ANEL_LEGADO=1` enquanto as 119 correções não forem autorizadas | OBJ dos oficiais = F14 em 269 de 269 cenas (em memória), salvo os 18 blocos do tipo 104; envpsp = F14; gráficos = manifesto + A3 (simulação 232/5/371/4 = ISO 22NOV_ap) | — |
| **teste no PPSSPP — recursos gráficos** | 308 de 340 linhas vistas (66 vistas + 242 por amostra); 13 só textura; 16 não alcançadas/inconclusivas | 152 de 236 vistas (71 + 81 por amostra); 65 só textura; 19 não alcançadas/inconclusivas | 460 de 576 |
| teste no PPSSPP — cenas citadas por nome em sessões registradas | 34 de 299 | 7 de 269 | 41 de 568 |
| teste no PPSSPP — telas e funções (matriz, PARTE 2) | auditoria por arquivo, sem sessão nesta etapa | 9 vistas; 7 não vistas (sg_auto_skip, sg_systex, Opções, Extras, Conexão de dados, Instalar, Finais/créditos) | — |
| validado no jogo pelo Mike (n8) | não registrado por cena | não registrado por cena; ORN149: teste técnico feito (sw1x + OpenGL 2×, capturas), **avaliação visual do Mike pendente** (`ORN149_PPSSPP_06dez/ESCLARECIMENTO_07DEZ.md`) | — |
| transparências (E5) | 84 candidatas prontas (simulação da A3 OK; entrega intocada; sem build) | 53 integradas na ISO EXPERIMENTAL (md5 0f8c3adc); validadas no jogo por amostra (OpenGL 2×, vídeo); aprovação do lote: Mike; ORN118/ORN149 fora; CUT_ORN120/126 com o vigente | 137 |
| integração (ISO experimental D2, 07/12) | — | A6 + 18 do tipo 104 + 22NOV_ap + E5 numa ISO de teste; contra a 22NOV_ap muda só o esperado; regressões e roundtrip OK | — |
| cobertura real no PPSSPP (07/12) | — | título, menu, Extras, Lista O.R.E., Dicas, Carregar, prólogo (ramo B do 104, "não jogou", cut-ins, escolhas), Histórico, USOU!! (`COBERTURA_SESSOES_07DEZ.md`) | — |
| armazenamento (07/12) | — | — | camadas 1–2 executadas: 16,10 GiB recuperados, livre 20,95 GiB; camadas 3–4 não autorizadas |

## Pendências para a entrega

**Disco 2** (cada item depende do Mike ou de autorização):

1. revisão editorial: 43 da V4 (regularizadas como ST rev1 + NT em 07/12; não é aprovação), G4 14, as 18 do tipo 104, G2 665 e G3 260 (conteúdo reservado), 13 títulos do Álbum, 9 balões;
2. decisões da conferência textual (`CONFERENCIA_TEXTUAL_06DEZ/CONFERENCIA_TEXTUAL.md`): Dicas (13 mudanças de redação + 1 quebra
   manual), P08, 2 linhas de depuração (D-DEP);
3. gráficos: lote de transparências AG16/E5 (57 correções propostas, D-E5a…d), ORN120, ORN126, bd_thelp01, os 14 degraus de balões, os_icon (lettering, D-L1…D-L4), P05/P10, P11, Sim/Não do EBOOT (P04);
4. ISO de teste pós-A6 (build autorizado; espaço resolvido em 07/12) e testes no PPSSPP: ORN149, tipo 104, Dicas e as 7 telas não vistas; rotas,
   finais e Records sem sessão;
5. ISO final, só quando não restar conteúdo traduzível pendente nem problema relevante aberto (regra da entrega).

**Disco 1** (entregue; nada muda sem autorização): só registros. São eles as 119 correções do anel (AG14/D-D1), os 11 A1, os Records, P04
Sim/Não, os_icon e sg_auto_skip (AG02–AG04) e os 6 títulos longos das Dicas que podem tocar o ícone (AG06).
