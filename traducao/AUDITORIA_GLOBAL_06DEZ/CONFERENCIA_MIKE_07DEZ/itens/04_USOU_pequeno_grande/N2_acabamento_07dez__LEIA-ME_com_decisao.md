# USOU!! — coerência de acabamento entre o pequeno e o grande (07/12/2026, item 4)

**Conclusão: mantida a versão atual (sua edição), com só a correção de transparência B. Nenhuma candidata de acabamento.**

## 1. Comprovação da diferença
Medida na textura, célula 4 = pequeno, célula 5 = grande (`../MEDIDAS_E7.tsv`):

| | JP SET!! | PT USOU!! |
|---|---|---|
| pequeno | 134 brancos / 24–29 meios-tons (≈ 19 %) | 192 / 2–3 (≈ 1 %) |
| grande | 319 / 60–64 (≈ 19 %) | 323 / 116–118 (≈ 36 %) |

A diferença existe. A causa é estrutural:
- **no JP**, os meios-tons vêm das hastes desenhadas em posição fracionária: uma coluna "+" à esquerda de cada haste do S, E, T e
  dos "!!";
- **no PT**, as 6 letras ocupam o espaço das 5 do SET!!, com hastes de 2 px e só 1 px de placa entre as letras (por exemplo, o U =
  `##r##`);
- no pequeno, não há coluna livre para o meio-tom sem engrossar a letra (encostando na vizinha) nem afinar a haste (trocando um dos
  2 px por meio-tom).

## 2. Tentativa (REJEITADA)
Arredondamento só dos cantos externos convexos do branco, misturado à cor da placa: `REJEITADA_tentativa_cantos_56px_d2_os_icon.png`.
- Para chegar perto da proporção do JP, 56 px mudam, incluindo o topo de quase todas as hastes (U, !!). Isso muda o peso e o desenho.
- A textura passou de 256 cores: o codificador da A3 teria de quantizar.
- Por isso não é melhoria concreta, e pela sua regra ("se não conseguir melhorar sem descaracterizar, preserve a versão atual") foi
  descartada.

## 3. Comparação em movimento
- `PULSACAO_250ms_JP_PT_tentativa_sim2x.gif`: alternância a 250 ms, simulação 2× sobre bege, JP × PT vigente × tentativa.
- `QUADRO_pequeno.png`, `QUADRO_grande.png`: os quadros parados.
- No jogo, o PT vigente com a correção B: `../../ISO_EXP_D2_07DEZ/jogo_USOU/COMPARACAO_VIDEO_USOU_x6.png` (vídeo real OpenGL 2×).
- A pulsação de 250 ms não foi alterada; ela é do EBOOT.

## 4. Se você quiser outro acabamento
Só uma nova rodada de lettering do grande (reduzir os meios-tons das contraformas de 1 px) ou do par inteiro resolveria a diferença.
Isso mexe na sua edição, então só com pedido seu.

## 5. Decisão do Mike (07/12/2026, noite) — investigação ENCERRADA
No prompt "AUTORIZAÇÕES PÓS-CONFERÊNCIA" (item 3, `../../PROMPT_MIKE_07DEZ_AUTORIZACOES_POS_CONFERENCIA.txt`), o Mike decidiu
**manter a versão atual** do USOU!! (pequeno e grande) e encerrar a investigação do acabamento. Nenhuma variante tipográfica nova
será feita. A tentativa de cantos da §2 continua rejeitada e fica só como registro. A correção B (transparência, lote E5 do D2)
continua no lote E5, que segue sob a conferência do Mike (ela não é aprovada automaticamente por esta decisão).
