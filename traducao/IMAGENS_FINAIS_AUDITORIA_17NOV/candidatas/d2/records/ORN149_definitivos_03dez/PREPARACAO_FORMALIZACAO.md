# ORN149 — preparação da formalização e do teste no PPSSPP (NÃO EXECUTADO)

Aguarda autorização específica do Mike. Nada abaixo foi feito. Manifesto vigente: 22NOV_an (sha256 6767f39f…); A3 `PADRAO = "22NOV_an"`.

## 1. Registros a atualizar

### 1.1 Manifesto novo `MANIFESTO_IMAGENS_FINAIS_22NOV_ao.tsv`
Script novo no padrão de `scripts/manifesto_records_102_103_22nov_an.py`. Ele confere o sha256 do an, não sobrescreve, grava 0444 e
mantém as demais linhas byte a byte. As 3 linhas do D2 a atualizar:

| linha (an) | recurso | caminho novo (coluna 5/6) | md5 | sha256 |
|---|---|---|---|---|
| 550 | `image_ornament/ORN149.gim` | `.../records/ORN149_definitivos_03dez/ORN149_ornament.png` | ae2d726b18eab6ad85da5d0a5d756275 | 7bb141d7…037d85d |
| 551 | `image_main/ORN149.gim` | `.../records/ORN149_definitivos_03dez/ORN149_main.png` | f7a63f744eeb3a1d12743fa9fc3b1b6f | 6a9c9398…010bbc |
| 482 | `CUT_ORN149.gim` | `.../records/ORN149_definitivos_03dez/CUT_ORN149.png` | 3937e033f7ef50cdd56917914b40db4c | 43fcc70b…de6035 |

- **Coluna `aprovacao_visual`:** só o texto de aprovação, que começa com "APROVADO DEFINITIVO (Mike, 03/12): …".
  - **Não pode conter** `CANDIDATA`, `aguarda`, `conferir`, `pendente` nem `derivado` (`TEXTO_PENDENTE` da A3).
  - Hoje as linhas 551 e 482 contêm "derivado". Erro igual ao do 22NOV_am: o texto antigo vai para a observação.
- **Coluna `observacao`:** acrescentar `22NOV_ao: versão definitiva 03/12; anterior <caminho> md5 <md5 anterior>`. As versões anteriores
  são: 550 md5 7ec0669a…; 551 md5 2e7e3e0d…; 482 md5 f1cc52eb….
- **Coluna `ppsspp`:** fica "não testado no jogo (só textura)" até o teste do Mike.
- **Coluna `destino_integracao`:** sem mudança. As entradas do RES.DAT são `image_ornament/ORN149.gim`, `image_main/ORN149.gim`,
  `image_cutin/CUT_ORN149.gim` e `script/_GSEN_0011A/000/002image_cutin/CUT_ORN149.gim`: 3 chaves, 4 entradas.

### 1.2 A3 (`traducao/PREPARACAO_FINAL_21NOV/ferramenta_a3/`)
- `sobrepor_manifesto.py`: backup automático em `execucoes/sobrepor_manifesto_ANTES_22NOV_ao.py.txt`.
  - `MANIFESTOS["22NOV_ao"] = (caminho, sha256)`.
  - `PADRAO = "22NOV_ao"`.
  - `PENDENTES_LISTA -= {('2', 'image_main/ORN149.gim')}`. É o único item do ORN149 na lista; o ornament e o CUT já não estavam nela.
- `testes_a3.py`: deve dar 32/32. Também as 5 regressões em `testes/`: anel_continuo, faixa_branca, fundo_bordas, residuo_verde e
  acabamento_contorno.
- Simulação D2 sobre a F14 (`build/fase14/raiz/build/iso_teste/F14_candidata_recursos.iso`), só leitura:
  `--disco 2 --recursos '^(image_ornament/ORN149\.gim|image_main/ORN149\.gim|CUT_ORN149\.gim)$'`. Esperado: 3 linhas entram, 0 fora
  por estado, 4 entradas RES.DAT, ciclo 0 px.
- Simulação do D2 completo com `--hud`. Antes entravam 230; agora devem entrar 233, porque as 3 linhas do ORN149 passam a entrar.
- `LEIA-ME.md` da A3: nova seção "03/12 — manifesto 22NOV_ao (ORN149 PODRE)".

### 1.3 Documentos de estado
- `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/DECISOES_IMAGENS.tsv`: linha 03/12 "ORN149 PODRE — APROVADO DEFINITIVO".
- `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/VALIDACAO_TECNICA.tsv`: 3 linhas ORN149 com os hashes novos.
- `traducao/PREPARACAO_FINAL_21NOV/INDICE_PENDENCIAS_01DEZ.md`: atualização no topo e progresso.
  - "Derivados que só faltam formalizar" passa de 4 para 2 (fica só o ORN120).
- `traducao/PREPARACAO_FINAL_21NOV/REPASSE_IA_01DEZ.md` e `PROMPT_RETOMADA_01DEZ.md`: manifesto vigente e próximo item.
- `CLAUDE.md`, seção "Estado vigente": manifesto 22NOV_ao com sha256; próximo manifesto 22NOV_ap; próximo item pequeno + cut-in do
  ORN120, ORN126, bd_thelp01 e as 14 candidatas de degraus.
- `STATUS.md`: entrada de 03/12.

### 1.4 O que NÃO muda
O D1 (ISO entregue md5 53eab298…), o ORN120, as outras linhas do manifesto, os builds e as ISOs existentes não mudam.
`traducao/disco2/sistema/imagens_qa.tsv` não tem linha do ORN149; os Records são registrados no manifesto.

## 2. ISO de teste (depois da formalização, com autorização)

1. Espaço livre: ~12 GB. Cada ISO tem 1,4 GB.
2. Pela A3, sobrepor sobre a F14, com `--disco 2 --aplicar --saida build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ao.iso`, usando o mesmo
   filtro do item 1.2 ou o D2 completo com `--hud`. Depois, `relatorio` + `testes/verificar_recursos_finais.py <iso>`.
3. Apagar ISOs de teste antigas que forem substituídas (regra 6), só depois de conferir que não servem mais.

## 3. Procedimento de teste no PPSSPP (Mike)

ISO: `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ao.iso` (só existe depois do passo 2).

1. **Cut-in "Pegou!" (CUT_ORN149)**
   - Onde: cena `_GSEN_0011A` ("O mar de fujoshis de Akiba × a minha sanidade", rota da Sena em Akiba). É a cena que tem a cópia
     `script/_GSEN_0011A/.../CUT_ORN149.gim`.
   - O ponto exato do cut-in ainda não foi localizado no jogo. O mais provável é perto do bloco @140 ("Afinal, ela é fujoshi até o
     osso"; JP 腐ってる).
   - Para chegar à cena sem jogar a rota, posso gerar uma gravação com `ferramentas/iso_gravacao_jp.py _GSEN_0011A` +
     `gravar_cena.py`, ou uma ISO de inspeção da cena.
   - Conferir:
     - o "Pegou!" inteiro, com o contorno branco limpo e a sombra cinza à direita e embaixo;
     - nenhum ponto rosado ou vermelho em volta das letras;
     - a fenda do "u" e o olho do "e" em cinza neutro;
     - o PODRE, a caveira, o vórtice e o brilho como na matriz;
     - a animação de entrada e saída como no JP.
2. **Ícone 128×128 (image_ornament/ORN149)**
   - Onde: na tela de Records/O.R.E. do D2, na entrada 腐 (PODRE), depois de obtida, ou com um save que a tenha.
   - Conferir: a legibilidade do PODRE, a transparência nas bordas (sem halo), o vórtice e a fumaça.
3. **Pequeno 64×48 (image_main/ORN149)**
   - Onde: na mesma tela, a miniatura da lista. Se o jogo mostrar o pequeno em outro lugar (escolha de Record na conversa), conferir
     ali também (`ferramentas/ppsspp/cenarios/escolher_record.py`).
   - Conferir: o P, O, D, R e E legíveis, o O e o D abertos, a borda vermelha contínua e o enquadramento igual ao EN.
4. Registrar o resultado na coluna `ppsspp` do manifesto, no próximo manifesto, com o que foi visto e onde.
