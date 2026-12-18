# CONHECIMENTO CONSOLIDADO DO ORN149 "PODRE" (02/12 → 04/12/2026)

Registro dos métodos desenvolvidos no ORN149 (Record do D2, ícone 128×128 + pequeno 64×48 + cut-in 128×128). Objetivo: que outro agente
reaproveite o que é geral sem redescobrir nada, e saiba o que é específico desta arte.

**Regras de uso.**
- O ORN149 está **ENCERRADO** (A27m4 aprovada definitivamente pelo Mike em 04/12; `APROVACAO_DEFINITIVA_04DEZ.md` na pasta
  `IF/candidatas/d2/records/ORN149_definitivos_A27m4_04dez/`). Nada aqui autoriza mexer nele.
- **Nada é aplicado retroativamente** a outros Records (ORN120, ORN126 etc.) nem ao D1. Um método "reutilizável" só é usado em outro
  Record com pedido ou autorização do Mike para aquele Record.
- Abreviações: IF = `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV`; REC = `IF/candidatas/d2/records`; scripts em `IF/scripts/`.
- Documento técnico detalhado dos métodos 2–6: `REC/ORN149_definitivos_A27m4_04dez/METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` (§1–§6.12).
  Evolução versão a versão: `RELATORIO_TECNICO.md` §8 da mesma pasta.

Legenda: **R** = reutilizável em outros Records (com autorização); **E** = específico do ORN149 (geometria/arte desta peça); **R/E** = o
princípio é geral, os parâmetros são do ORN149.

## 1. Fundo e arte (02/12)

| # | método | uso | fonte |
|---|---|---|---|
| 1.1 | **Fundo reconstruído em alta resolução** a partir da arte limpa do Mike (grade da arte ≈ 7,13 px por px do ícone), com **uma única redução** para 128 (média de área) e **uma única quantização** no fim | R | `podre_fundo_reconstruido_02dez.py`, `podre_fundo_definitivo_02dez.py` |
| 1.2 | **Registro da arte no ícone pela personagem** (escala + origem medidas contra o JP; erro registrado) | R | `podre_fundo_definitivo_02dez.py` |
| 1.3 | **Transparência de camada vermelha sobre branco**: α = 1 − mín(RGB)/255, com joelho de branco (o branco da arte não é 255); opacos = personagem, áreas opacas do JP/EN, crânio e furos cercados por opaco | R (para arte vermelha/colorida sobre branco) | idem |
| 1.4 | **Vórtice como espiral medida** (Arquimedes, 36 braços, centro e fase medidos na arte; perfil de braço medido nos anéis limpos) | E | `podre_fundo_reconstruido_02dez.py`, `podre_vortice_en_02dez.py` |
| 1.5 | **Dissipação progressiva pela envoltória dos próprios traços** (largura ∝ √E, intensidade ∝ E^0,6), sem terminação abrupta; onde o EN mostra o vórtice limpo, usar os px do próprio EN com transição de ~2 px | R/E | `podre_vortice_en_02dez.py` |
| 1.6 | **Brilho central com saída dos braços em "V"** (vãos afunilam em ponta com término e comprimento pseudoaleatórios fixos por vão; nada termina em linha reta comum) | E | `podre_vortice_acabamento_02dez.py` |
| 1.7 | **Fumaça das letras transplantada do EN** (plumas acima das letras do ROTTEN) e diagnóstico de fumaça somada em dobro (genérica + transplantada) acima do P | R/E | `podre_vortice_en_02dez.py`, `podre_fumaca_P_03dez.py` |
| 1.8 | **Auditoria cromática JP × EN × PT** em regiões equivalentes (pré-multiplicado e cor reta, α > 8) → tom do vermelho de fundo corrigido para (239,0,0) **com alfa igual** | R | `auditoria_cromatica_ORN149_03dez.py`, `podre_cor_vermelho_03dez.py`, `REC/podre_vermelho_03dez/LEIA-ME.md` |
| 1.9 | **Edição confinada**: fora da região editada a saída copia a base; dentro, só cores da paleta da base; nunca requantizar a imagem inteira | R (regra geral) | `podre_microacabamento_02dez.py`, `podre_experimental_02dez.py` |

## 2. Lettering (02/12 → 04/12)

| # | método | uso | fonte |
|---|---|---|---|
| 2.1 | **Decomposição branco/vermelho** do lettering (cobertura branca c = G/255 pré-multiplicada + camada vermelha Q): muda-se o contorno sem tocar no branco, no antisserrilhado e no desgaste | R | `podre_borda_en_02dez.py` |
| 2.2 | **Contorno pela referência EN (ROTTEN)**: recuo da auréola ao longo da normal; piso = perfil mediano do EN | R/E | `podre_borda_en_02dez.py` |
| 2.3 | **Regiões protegidas e oclusão** (personagem, cabeça, caveira) no compositor; letra nova fundida à antiga por campo de distância; espaçamento óptico pela referência | R | METODO §4.1–§4.4 |
| 2.4 | **Preencher vazio da composição sem perder o espaçamento da referência** (`layout_miolo`, rodada K) | R/E | METODO §5.1 |
| 2.5 | **Régua do ROTTEN e classificação dos canais vermelhos entre letras** (descontinuidade / furo / transição de contorno) antes de corrigir; correção localizada pela média ponderada dos vizinhos de contorno, na cor existente mais próxima | R | `canais_podre_03dez.py`; METODO §5.2, §6.11, §6.12 |
| 2.6 | **Reclassificar os canais depois de QUALQUER re-render** (o render da A27 criou 4 dos 5 px corrigidos na A27m3) | R (lição) | METODO §6.9 |
| 2.7 | **Mudar só a posição de um lettering aprovado** (translação com controle dy = 0 byte a byte; checagem de folga com a cabeça) | R | `podre_lettering_J_desce_04dez.py`, `_refino_04dez.py`; METODO §6.1 |
| 2.8 | **Mover objeto protegido (caveira) dentro da cena do compositor** (fundo + máscara), não colar depois | R | METODO §6.2 |
| 2.9 | **Registro de captura pintada pelo Mike (Paint)**: escala inteira (3× / 6×), alinhamento pela personagem, média do miolo 4×4 de cada bloco 6×6, px literais na cor mais próxima da paleta (erro ≤ 3); medida sub-pixel arredondada para px inteiros | R | METODO §6.3; `podre_lettering_J_anexo27_04dez`, `_A27m_`, `_A27m2_` |
| 2.10 | **Terminal de letra a partir de letra de referência** (pé do P pelo pé do R do ROTTEN, máscara 8×, razão das cinturas) | R/E | METODO §6.4 |
| 2.11 | **Contorno aproximado por elipse ajustada à própria letra** (O da A27r: mesma área, centro, eixos e ângulo) | R/E | `podre_lettering_J_A27r_04dez` |
| 2.12 | **Render aceito só na área local** (sem isso, a paleta mexia em 65 px distantes) | R | METODO §6.5 |
| 2.13 | **Retoque deslocado → recomposição sobre o fundo limpo** (fumaça que desceu com as letras) | R | METODO §6.6 |
| 2.14 | **Piso de contorno por distância à letra** (240/226/178/136 a 0,5/1/2/3 px) | R/E | METODO §6.7 |
| 2.15 | **Px isolado que não é defeito pela régua**: só se corrige com autorização explícita; px isolados naturais herdados (52,108) e (59,105) mantidos | R (regra) | METODO §6.12 |

## 3. Derivados e auditoria

| # | método | uso | fonte |
|---|---|---|---|
| 3.1 | **"Pegou!" limpo no cut-in** (camada limpa recomposta, opção A; "Pegou!" opaco byte a byte do lote aprovado) | R | `podre_pegou_limpo_02dez.py`; METODO §1 |
| 3.2 | **Refino localizado do pequeno 64×48** sobre base, paleta e enquadramento EN, em luz linear | R | `podre_pequeno_refino_02dez.py`; METODO §2 |
| 3.3 | **Métrica de vãos do pequeno**: maior brancura = vão mais FECHADO (errata de 04/12); perfil completo | R | METODO §5.3 |
| 3.4 | **Sequência de derivados de uma matriz nova**: matriz → pequeno → cut-in A → cut-in B experimental → conferência → folhas → SHA256SUMS | R | METODO §3, §5.4, §6.10 |
| 3.5 | **Auditoria por linhagem (não por re-render)** de matriz com retoques à mão: cada px diferente justificado por etapa | R | METODO §6.8 |
| 3.6 | **Auditoria-padrão de consolidação**: 20 verificações (tamanho, alfa, cores, ciclo GIM formato 5, isolados, verdes, canais, folgas etc.) + verificações específicas da correção; pré-validação para `VALIDACAO_TECNICA.tsv` | R | `conferir_ORN149_definitivos_A27m4_04dez.py`, `prevalidacao_ORN149_A27m4_04dez.py` |
| 3.7 | **Consolidação canônica**: pasta `ORN<n>_definitivos_<versão>_<data>/` com nomes canônicos, 0444, LEIA-ME, RELATORIO_TECNICO, PREPARACAO_FORMALIZACAO, PROCEDIMENTO_PPSSPP, SHA256SUMS/MD5SUMS | R | `consolidar_ORN149_A27m4_04dez.py` |
| 3.8 | **Formalização** = manifesto novo (nunca sobrescrever), só as linhas do Record trocadas, texto de aprovação sem palavras que a A3 lê como pendente, comparação de manifestos, A3 `PADRAO`, testes (32/32, regressões, simulações) | R | `manifesto_ORN149_22nov_ao.py`, `registros_aprovacao_ORN149_22nov_ao.py`; `ORN149_definitivos_J_03dez/FORMALIZACAO_22NOV_ao.md` |

## 4. Lições de processo

- Partir sempre da versão aprovada, nunca de um rascunho; registrar a base por sha256 no script.
- Toda variante nova parte do mesmo cálculo da anterior (controle de regressão: sem mudanças = byte a byte igual).
- Decisão artística é do Mike: apresentar defeitos e alternativas, não corrigir por conta própria (ex.: A27m3 e A27m4 só com autorização px a px).
- Nunca apagar versões superadas; marcar o estado (aprovada, superada, descartada, experimental) no LEIA-ME e no registro de aprovação.
