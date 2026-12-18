# ORN149 PODRE — APROVAÇÃO DEFINITIVA DA A27m4 (Mike, 04/12/2026)

## 1. Decisão do Mike (04/12)

- **A27m4 aprovada definitivamente** nos três formatos: ícone (ornament 128×128), pequeno (main 64×48) e cut-in (CUT 128×128).
- **Cut-in escolhido: variante A.** A variante B fica exclusivamente como alternativa experimental documentada; não entra no manifesto.
- **Trabalho gráfico do ORN149 ENCERRADO.** Nenhuma nova intervenção gráfica no ORN149 está autorizada: não propor nem fazer alteração
  de px, posição, cor, contorno, fumaça, vórtice, caveira, pequeno ou cut-in.
- A A27m4 é a **versão definitiva artística e técnica** do ORN149.

Arquivos aprovados (nesta pasta, 0444; conferidos por sha256 e md5 em 04/12):

| formato | arquivo | sha256 | md5 | linha do manifesto |
|---|---|---|---|---|
| ícone | `ORN149_ornament.png` | 4ea60f653f76b31c542976b70b540f8c46457d66a11ff7eb023d452d8c0d25a6 | cf1c4e668e03bc4a5ce8369c4915a6d1 | 550 (`image_ornament/ORN149.gim`) |
| pequeno | `ORN149_main.png` | 9a4d6f6756f7f441b8b6368cb78dd744ebe8e02136a6fa1ad7e1b9982d8edda3 | eaed456c47452b35974f5909804d2f78 | 551 (`image_main/ORN149.gim`) |
| cut-in A | `CUT_ORN149.png` | cdf09385d945aa3767557d158a3f22ea74e57389fe0ee7af1a7f7a8d74155e9d | 6673d48b1ed5edb743ca553751499d0f | 482 (`CUT_ORN149.gim`) |

## 2. O que a A27m4 é (registro explícito)

- **Deriva da composição tipográfica da J** (desenho das letras da J, família condensada), não da família K. A J é a versão
  **atualmente formalizada** no manifesto 22NOV_ao e **será substituída** pela A27m4 no 22NOV_ap.
- **K3.2:** aprovada pelo Mike em 03/12 e **superada** em 04/12, quando o Mike decidiu voltar ao desenho da J; nunca formalizada.
- **Deslocamentos em relação à J** (medidos na captura pintada pelo Mike, anexo 27, e arredondados para px inteiros):
  - lettering **+3 px para baixo, +1 px para a direita**;
  - caveira **+1 px para baixo, −1 px para a esquerda** (movida dentro da cena do compositor, não colada).
- **Todos os retoques do Mike no Paint foram preservados** (anexo 27 = posição; A27m = 19 px do P literais; A27m2 = 4 px do topo do D e
  da base do O), mais o pé do P pelo R do ROTTEN, o O da A27r, a fumaça recomposta sobre o fundo limpo, o piso de vermelho junto ao P e
  a borda da cabeça com o brilho do EN.
- **6 px de canal corrigidos** em relação à A27m2 (aprovada artisticamente): 5 na A27m3 — (38,98), (37,98), (25,72), (28,69), (32,84) —
  e 1 na A27m4 — **(39,98) = RGBA (239,0,0,246)**, média ponderada dos 6 vizinhos de contorno (α 245,2) na cor existente mais próxima
  (erro 2,6, nenhuma cor nova). Detalhe em `RELATORIO_TECNICO.md` §2.1 e §2.2.
- **Os dois px isolados naturais herdados da J — (52,108) e (59,105) — foram mantidos de propósito**: pela régua do ROTTEN são transição
  de contorno, não defeito.
- **Auditoria:** 20/20 verificações (as mesmas da A27m2/A27m3) + 9/9 da correção; 0 defeitos de canal; 255 cores; ciclo GIM formato 5
  sem divergência; reprodutível (`conferencia_tecnica.json`, `scripts/conferir_ORN149_definitivos_A27m4_04dez.py`).
- **A escolhida sobre B** no cut-in: A = camada limpa do "Pegou!" recomposta (o mesmo método aprovado na J, opção A); B fica em
  `alternativa_B/CUT_ORN149.png` (sha256 1e4f1582…, md5 9e59e6dc…) só como alternativa experimental documentada.

## 3. Estado de cada versão do ORN149

| versão | pasta (em `candidatas/d2/records/`) | estado |
|---|---|---|
| PT de 18/11 ("primeira proposta") | `ORN149_ornament.png`, `ORN149_main.png` (raiz) | aprovada em 18/11; superada; esteve no manifesto até o 22NOV_an |
| rodadas de 02/12 (borda pelo ROTTEN, fundo definitivo do Mike, fundo reconstruído, vórtice/acabamento, híbridas) | `podre_borda_en_02dez`, `podre_fundo_definitivo_02dez`, `podre_hibrida_*`, `podre_vortice_*` etc. | intermediárias; superadas (métodos reaproveitados) |
| matriz de 02/12 | `ORN149_definitivos_03dez/` | aprovada visualmente em 03/12; superada; não formalizada |
| anexo 24 | `ORN149_definitivos_anexo24_03dez/` | ícone aprovado em 03/12; superado; não formalizado |
| F1 | `ORN149_definitivos_F1_03dez/` | ícone aprovado em 03/12; superado; não formalizado |
| **J** | `ORN149_definitivos_J_03dez/` | **aprovada definitivamente e formalizada no 22NOV_ao (03/12); a ser substituída pela A27m4 no 22NOV_ap** |
| K1, K2, K3, K3.1 | `podre_lettering_K*` | candidatas; superadas |
| **K3.2** | `ORN149_definitivos_K3.2_03dez/` | **aprovada (03/12) e superada (04/12)**; nunca formalizada |
| J_d2/J_d3/J_d4 | `podre_lettering_J_desce_04dez/` | candidatas; descartadas (P encostava na cabeça) |
| R1/R2/R3 | `podre_lettering_J_refino_04dez/` | candidatas; superadas pela posição do anexo 27 |
| A27, A27b | `podre_lettering_J_anexo27_04dez/` | A27 = base das seguintes; A27b descartada |
| A27_peP | `podre_lettering_J_A27_peP_04dez/` | intermediária (pé do P aproveitado) |
| A27r | `podre_lettering_J_A27r_04dez/` | parcial: só o O foi aproveitado; pé alternativo e "touca" descartados |
| A27m | `podre_lettering_J_A27m_04dez/` | intermediária |
| **A27m2** | `podre_lettering_J_A27m2_04dez/`, `ORN149_definitivos_A27m2_04dez/` | **aprovada artisticamente (04/12)**; base da A27m3 |
| A27m3 | `podre_lettering_J_A27m3_04dez/`, `ORN149_definitivos_A27m3_04dez/` | candidata; superada pela A27m4 |
| **A27m4** | `podre_lettering_J_A27m4_04dez/`, **esta pasta** | **APROVADA DEFINITIVAMENTE (04/12) — versão final** |
| cut-in B da A27m4 | `alternativa_B/` desta pasta (e `podre_derivados_A27m4_04dez/`) | experimental documentada; fora do manifesto |

Nenhuma versão foi apagada. Rascunhos (`_RASCUNHO_*`) também ficam.

## 4. O que esta aprovação não cobre

- **Formalização:** autorizada pelo Mike em 04/12 (manifesto 22NOV_ap, só as linhas 482/550/551). Andamento em
  `traducao/PREPARACAO_FINAL_21NOV/CHECKPOINT_04DEZ.md`; resultado em `FORMALIZACAO_22NOV_ap.md` (nesta pasta, quando concluída).
- **ISO de teste e PPSSPP:** não realizados; cada um aguarda autorização. Procedimento em `PROCEDIMENTO_PPSSPP_ORN149.md`.
- Conhecimento consolidado do ORN149 (métodos reutilizáveis × específicos): `traducao/PREPARACAO_FINAL_21NOV/CONHECIMENTO_ORN149_04DEZ.md`.
