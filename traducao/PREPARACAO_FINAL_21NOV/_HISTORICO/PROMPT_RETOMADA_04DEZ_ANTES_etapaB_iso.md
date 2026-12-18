# PROMPT DE RETOMADA — 04/12/2026 (vigente; substitui o PROMPT_RETOMADA_01DEZ.md)

Projeto: tradução PT-BR de *Ore no Imouto ga Konna ni Kawaii Wake ga Nai Portable ga Tsuzuku Wake ga Nai* (PSP, 2 discos), em
`/home/mike/Documentos/Oreimo`. Dono: Mike. Responder em português do Brasil, curto e objetivo, sem emojis.

## 1. Ler antes de agir (nesta ordem)
1. `CLAUDE.md` — regras permanentes (prevalecem sobre tudo).
2. `traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_04DEZ.md` — o que está concluído, em andamento ou não iniciado. **Retomar pelo primeiro
   passo não concluído.** Se houver checkpoint com data mais nova, ele prevalece.
3. `traducao/PREPARACAO_FINAL_21NOV/REPASSE_COMPLETO_PROJETO_04DEZ.md` — estado, estrutura, ferramentas, comandos, fluxos, regras, erros
   anteriores, pendências.
4. Topo de `traducao/PREPARACAO_FINAL_21NOV/INDICE_PENDENCIAS_01DEZ.md` e de `STATUS.md`; últimas linhas de
   `traducao/PREPARACAO_FINAL_21NOV/DECISOES_MIKE_22NOV.tsv`.

## 2. Conferir o estado real (só leitura)
```bash
cd /home/mike/Documentos/Oreimo
ls traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_a?.tsv      # o mais novo existente (22NOV_ap em 04/12)
sha256sum traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ap.tsv  # 293772fa7f5b0c5e…
sha256sum traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/MANIFESTO_IMAGENS_FINAIS_22NOV_ao.tsv  # fbe8a97bbbc967e7… (anterior, preservado)
grep -n '^PADRAO' traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/sobrepor_manifesto.py   # PADRAO = "22NOV_ap"
cd traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/records/ORN149_definitivos_A27m4_04dez && LC_ALL=C sha256sum -c --quiet SHA256SUMS
```
O manifesto vigente é o que o `PADRAO` da A3 aponta **e** que o checkpoint registra como concluído. Se divergirem, parar e relatar ao Mike.

## 3. Estado em 04/12 (detalhe no REPASSE §2, §3, §6)
- **ORN149 (PODRE):** A27m4 APROVADA DEFINITIVAMENTE pelo Mike nos 3 formatos (cut-in A; B só experimental). Trabalho gráfico do ORN149
  **encerrado** — não propor nem fazer nenhuma alteração. Arquivos em
  `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d2/records/ORN149_definitivos_A27m4_04dez/`:
  - `ORN149_ornament.png` sha256 4ea60f653f76b31c542976b70b540f8c46457d66a11ff7eb023d452d8c0d25a6, md5 cf1c4e668e03bc4a5ce8369c4915a6d1
  - `ORN149_main.png` sha256 9a4d6f6756f7f441b8b6368cb78dd744ebe8e02136a6fa1ad7e1b9982d8edda3, md5 eaed456c47452b35974f5909804d2f78
  - `CUT_ORN149.png` sha256 cdf09385d945aa3767557d158a3f22ea74e57389fe0ee7af1a7f7a8d74155e9d, md5 6673d48b1ed5edb743ca553751499d0f
- **Formalização CONCLUÍDA (04/12):** manifesto vigente **22NOV_ap** (sha256 293772fa7f5b0c5ea5807adc7341bae74446412485e8238bf443af48a6d7ac4b)
  = 22NOV_ao com só as linhas 482, 550 e 551 trocadas pela A27m4; A3 `PADRAO = "22NOV_ap"`. Testes 32/32, 5 regressões OK, ORN149 isolado
  3/0/4, D2 `--hud` 232 entram / 5 fora / 371 RES.DAT / 4 first.dat; só o ORN149 mudou em relação ao ao. Detalhe:
  `ORN149_definitivos_A27m4_04dez/FORMALIZACAO_22NOV_ap.md`. Próximo manifesto: 22NOV_aq.
- **Progresso gráfico:** D1 99,7 % / 99,7 %; D2 97,6 % / 98,4 %; total 98,8 % / 99,2 % (feito / pronto).
- **Nenhuma ISO gerada** com o manifesto vigente. **PPSSPP do ORN149 NÃO realizado.**

## 4. Próximas etapas, em ordem (cada uma com a autorização indicada)
1. (Formalização do ORN149: concluída em 04/12 — conferir no checkpoint que todos os passos estão CONCLUÍDO.)
2. ISO de teste do D2 (A3 `--aplicar --hud` sobre a F14) — **pedir autorização**.
3. Teste do ORN149 no PPSSPP — **é do Mike**; procedimento em `ORN149_definitivos_A27m4_04dez/PROCEDIMENTO_PPSSPP_ORN149.md`.
4. Depois, apresentar ao Mike (um por vez, sem decidir por ele): pequeno + cut-in do ORN120 (formalização); ORN126; bd_thelp01;
   14 candidatas de degraus pontuais nos balões do D2.

## 5. Regras que mais importam (todas estão no CLAUDE.md)
- Não modificar originais, ISOs, builds, `entrega/` nem o D1 sem autorização. Não gerar ISO sem autorização.
- Não sobrescrever nem apagar nada (manifestos, versões, rascunhos, referências, máscaras, camadas, scripts, relatórios). Backup em
  `traducao/PREPARACAO_FINAL_21NOV/_HISTORICO/` antes de editar registros.
- Não refazer trabalho aprovado; não reabrir itens encerrados; não aprovar pelo Mike; não aplicar métodos retroativamente.
- Não declarar teste não realizado como concluído; teste no jogo é do Mike.
- **Documentar cada etapa logo que terminar** (STATUS, checkpoint, repasse, índice) e manter checkpoint persistente em operações longas.
- Python: `build/venv/bin/python`; um teste do PPSSPP por vez; testes longos em segundo plano.

Primeira resposta esperada: confirmar em poucas linhas o manifesto e o `PADRAO` vigentes, o último passo concluído do checkpoint e o
próximo passo seguro — e então executá-lo se já estiver autorizado, ou pedir a autorização.
