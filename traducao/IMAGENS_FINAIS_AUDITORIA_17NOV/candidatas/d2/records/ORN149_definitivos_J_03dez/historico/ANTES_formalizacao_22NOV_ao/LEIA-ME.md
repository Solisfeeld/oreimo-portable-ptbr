# ORN149 PODRE — consolidação da matriz final J (03/12) — NÃO FORMALIZADO

- **Ícone:** J, "família condensada". É a matriz final **aprovada definitivamente pelo Mike em 03/12**, em cópia byte a byte. O trabalho
  artístico está encerrado.
- **Pequeno e cut-in:** derivados CANDIDATOS, gerados da J com os métodos aprovados. Aguardam aprovação; nenhuma aprovação deles está
  registrada.
- **Consolidações anteriores intocadas:**
  - `../ORN149_definitivos_03dez/` (matriz de 02/12);
  - `../ORN149_definitivos_anexo24_03dez/` (anexo 24);
  - `../ORN149_definitivos_F1_03dez/` (F1).

  Esta pasta as substitui, mas nada foi apagado.

| Arquivo | Estado | sha256 | md5 |
|---|---|---|---|
| `ORN149_ornament.png` (128×128) | APROVADO (matriz final J) | cb832959609bc12658399c0a4728589d3b0e64f4bde45fc55cc0f3c9bbe6cb40 | 8582ff1100e9c6888ec4dfb19e163815 |
| `ORN149_main.png` (64×48) | candidato | b29dd4ae75d28205fbe68a0dbcfb4433a2e4d3c81517303a4c0652dbcad64739 | f033d37106bf91d52a93c9bdf23d1ef1 |
| `CUT_ORN149.png` (128×128, opção A) | candidato, recomendado | 9bc76ba4729568f31a99e9fe59fc4f715abf838e015f5119a9bf30da8eabb04a | ea513fb45f0d530cb6281b604c6bfa51 |
| `alternativa_B/CUT_ORN149.png` | candidato, não recomendado | 04a9d55f19582c6add661d06a7e48cb70e323bfc96e66ca738af8e7022dbb4e5 | 38188cd043e9c32945f572404bbba4c4 |

O pequeno e o cut-in A são idênticos pixel a pixel às simulações da J que o Mike viu na rodada de desenho. Hashes de tudo em `SHA256SUMS`
e `MD5SUMS`.

| Arquivo / pasta | Conteúdo |
|---|---|
| `RELATORIO_TECNICO.md` | conferência; medidas tipográficas definitivas da J; pequeno; os 6 px (A × B) sobre a J; auditoria final; evolução completa 01–03/12 (incluindo composição F1/H/I e desenho F1/I/J); comparação F1 × I × J; limitações |
| `METODO_PEGOU_LIMPO_E_PEQUENO_REFINO.md` | métodos para reuso: Pegou limpo, refino do pequeno, sequência de derivados, lettering com regiões protegidas e (novo, §4.4) composição/família pela referência e furo de alfa. Sem aplicação retroativa |
| `PREPARACAO_FORMALIZACAO.md` | **NÃO EXECUTADO**: manifesto 22NOV_ao, A3 e PADRAO, testes 32/32 + 5, simulações (3 linhas / 4 entradas; D2 `--hud` 233), PPSSPP, ponto do cut-in em `_GSEN_0011A` |
| `conferencia_tecnica.json` | saída de `scripts/conferir_ORN149_definitivos_J_03dez.py` (`resumo_ok = true`), incluindo a auditoria do lettering e a identidade com as simulações |
| `medidas.json` | matriz J (letras, proporções, vãos, P × personagem, regiões protegidas, furo tapado, paleta, defeitos), comparação F1 × I × J, pequeno, cut-in A/B, os 6 px, camada do Pegou, hashes |
| `camadas/` | ver abaixo |
| `mapas/` | diferenças: pequeno novo × anterior (F1), refino × base, cut A × anterior, B × A, ícone J × F1 |
| `parametros/` | ver abaixo |
| `scripts/` | 63 arquivos: o fecho dos imports das cadeias J, F1 e anexo 24, mais `REFERENCIA_ferramentas_disco2_imagens.py`. Os originais ficam em `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/` |
| `referencias/` | jp, en e mike, as mesmas da consolidação F1; não houve referência nova do Mike depois dela |
| `folhas/` | `J_deriv_1`–`10` e as folhas das rodadas de composição (1–7) e de desenho (1–7). As anteriores ficam em `../ORN149_definitivos_F1_03dez/folhas/` e no histórico |
| `historico/` | ver abaixo |

**`camadas/`:**
- `camada_pegou.npz` (3ea7cb81…, sem alteração);
- Pegou isolado A e B;
- `camadas_polidas_149.npz`;
- máscaras 8× da J (`J_letras_8x.npz`, `J_mascaras_letras_8x.png`), da I, da H e da F1;
- região e px alterados da J × F1;
- máscara de oclusão das regiões protegidas;
- pequeno base e linear (descartado).

**`parametros/`:**
- `parametros_composicao_J.json`: cadeia da matriz, fonte das letras, SPEC, colocação, render, furo tapado, pequeno, cut-in, B;
- medidas da matriz J, dos derivados e das rodadas de composição (F1/H/I) e de desenho (F1/I/J);
- `F1/`: os parâmetros da consolidação F1, incluindo `anexo24/`.

**`historico/`:**
- `ORN149_candidatas_J_03dez_e_consolidacao_F1.tar` traz:
  - as 3 pastas posteriores à consolidação F1: `podre_lettering_composicao_03dez`, `podre_lettering_desenho_03dez` e
    `podre_derivados_J_03dez`;
  - a consolidação F1 inteira, menos o tar dela.
- O tar da F1 (108 MB, que já contém as anteriores) fica no lugar, em `../ORN149_definitivos_F1_03dez/historico/`.
- `INDICE_HISTORICO.tsv` traz o caminho, o sha256 e a situação de cada arquivo, inclusive esse tar.
- Os originais ficam no lugar.

**Folhas desta consolidação:**

| Folha | Conteúdo |
|---|---|
| `J_deriv_1` | JP × EN × PT: ícone, pequeno e cut-in a 1× e 3× nos quatro fundos |
| `J_deriv_2` | ícone a 6× nos quatro fundos |
| `J_deriv_3` | cut-in a 6× nos quatro fundos |
| `J_deriv_4` | pequeno: anterior (F1) × base × linear (descartado) × novo; 6×, letras 12×/24×, mapas |
| `J_deriv_5` | cut aprovado × anterior (F1) × A × B; Pegou a 12×; mapas |
| `J_deriv_6a` | "Pegou!" isolado (A e B) |
| `J_deriv_6b` | os 6 px a 24× |
| `J_deriv_7` | detalhes JP × EN × PT: lettering 12×/24×, P × personagem, rosto, fumaça, pé do P, junções |
| `J_deriv_8` | F1 × J: lettering, P × personagem com contornos das máscaras, mapa |
| `J_deriv_9` | F1 × I × J: ícone 1×/3×, lettering 6×/12× nos quatro fundos, pares P–O, O–D, D–R e R–E a 24× (preto e xadrez) |
| `J_deriv_10` | pequeno F1 × I × J: 1×, 6× nos quatro fundos, letras 12×/24×, mapa F1 × J |

**Reprodução**, com `build/venv/bin/python` a partir de `IMAGENS_FINAIS_AUDITORIA_17NOV/scripts/`:
1. `podre_derivados_J_03dez.py`
2. `folha_podre_derivados_J_03dez.py`
3. `consolidar_ORN149_J_03dez.py`
4. `conferir_ORN149_definitivos_J_03dez.py`
5. `consolidar_ORN149_J_03dez.py --somas`

Nenhum deles sobrescreve pastas existentes. A matriz vem de `podre_lettering_desenho_03dez.py`, também reproduzível.
