# Prompt de retomada (01/12/2026) — copie o bloco abaixo e cole num chat novo, aberto na pasta do projeto


> **Atualização 03/12:** o estado descrito no bloco abaixo (manifesto 22NOV_aa, glifo Á etc.) está DESATUALIZADO. Vale o estado de
> `CLAUDE.md` ("Estado vigente") e do topo de `traducao/PREPARACAO_FINAL_21NOV/INDICE_PENDENCIAS_01DEZ.md`: manifesto vigente **22NOV_ao**
> (sha256 fbe8a97b…), A3 `PADRAO = "22NOV_ao"`; ORN149 PODRE aprovado e formalizado; PPSSPP do ORN149 não realizado.

```
OREIMO — RETOMADA (sessão de 01/12/2026 encerrada; continuar SEM depender de histórico)

Você está no projeto de tradução PT-BR de "Ore no Imouto ga Konna ni Kawaii Wake ga Nai Portable ga Tsuzuku Wake ga Nai" (PSP, 2 discos),
em /home/mike/Documentos/Oreimo. Responda em português do Brasil, com relatórios curtos e objetivos.

1. Antes de qualquer ação, leia, nesta ordem:
   - CLAUDE.md (regras permanentes; prevalecem sobre tudo);
   - traducao/PREPARACAO_FINAL_21NOV/REPASSE_IA_01DEZ.md (estado e fluxo de trabalho);
   - traducao/PREPARACAO_FINAL_21NOV/INDICE_PENDENCIAS_01DEZ.md (pendências classificadas);
   - o topo de traducao/PREPARACAO_FINAL_21NOV/HANDOFF_COMPLETO_22NOV.md e as últimas linhas de traducao/PREPARACAO_FINAL_21NOV/DECISOES_MIKE_22NOV.tsv.
   Confira que o manifesto vigente é traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_aa.tsv
   (sha256 2ae654e2ad35d5c825106b71cfe4bfc57f62e67d72ec70aabe9140d5437e8a1b) e que a A3 está com PADRAO = "22NOV_aa".

2. Estado:
   - progresso gráfico D1 99,4 % feito / 99,7 % pronto; D2 91,2 % / 98,4 %; total 96,0 % / 99,2 %;
   - nenhuma ISO alterada;
   - encerrados (NÃO reabrir): letreiros de missão (D1 V3b, D2 V2), bd_tbg D2, fl_info, fl_info2, tt_cesa, KIFK_0028TD e contorno dos
     balões D2 aprovados, Records 123/124/146/155, CG201C, Pegou!, SIM/NÃO, PIC1, selos, Extras, CUIDADO!, ícones, CGs.

3. Comece EXCLUSIVAMENTE pela avaliação do glifo Á da FONTE.PGF (D1 e D2). Nada foi aprovado.
   Apresente ao Mike o material EXISTENTE (detalhes no INDICE_PENDENCIAS_01DEZ.md, §2.1.A):
   - original: build/fonte/fonte_aprovada.pgf (md5 22527146…);
   - candidata com o agudo deslocado 2 px: EG/RECURSOS_CORRIGIDOS/fonte/FONTE_A_agudo_v1_desl2.pgf (md5 fabd7365…; provisória no manifesto);
   - alternativa com o agudo deslocado 3 px: FONTE_A_agudo_v1_desl3.pgf (md5 6a8871be…; ainda SEM folha comparativa e SEM captura no jogo);
   - matriz comparativa com À e Ó e capturas do PPSSPP: EG/PREVIAS_PARA_AVALIACAO/LOTE_01/01a..01d_G01_*.png.
   (EG = traducao/ETAPA_GRAFICA_CONJUNTA_13NOV.)
   Não escolha nenhuma variante. Não gere candidata nova nem folha nova antes da avaliação do Mike. Aguarde a decisão dele.

4. Depois que o Mike decidir:
   - siga o fluxo do REPASSE_IA_01DEZ.md §2: novo manifesto 22NOV_ab, sincronizar a A3, testes 32/32, simulações, registros e percentuais;
   - só então apresente a próxima pendência, uma por vez, na ordem do índice: 9 balões reservados D2 → 8 derivados dos Records →
     ORN126 → bd_thelp01.

5. Restrições:
   - não alterar ISOs nem gravar em entrega/; não executar builds;
   - não apagar arquivos nem versões; backup antes de editar registros;
   - não reabrir recursos encerrados; não aprovar por conta própria; nada público;
   - não integrar as 119 correções de contorno do D1 (sem autorização);
   - cuidado com ferramentas/tukkomi.py: um build do D1 exigiria OREIMO_ANEL_LEGADO=1.

Primeira resposta esperada: confirmar em poucas linhas que leu os registros (manifesto, A3, progresso) e apresentar o material existente do glifo Á.
```

**Repasse em ZIP:** `traducao/PREPARACAO_FINAL_21NOV/OREIMO_REPASSE_01DEZ.zip`. Tem a documentação essencial, o manifesto vigente, o índice
de pendências, o ZIP das pendências, as referências e as folhas restantes. Serve para levar o contexto a outra conta; os arquivos do
projeto continuam sendo a fonte.
