# P01 — risco horizontal abaixo de "pressione start" — DIAGNÓSTICO (06/12/2026)

Estado: **CAUSA COMPROVADA no jogo** (PPSSPP isolado, gravação de vídeo, experimento reversível na RAM).
**Não é defeito da arte PT**: o mesmo traço aparece no **JP original** nas mesmas condições. Nenhuma candidata gráfica é
necessária para a arte; há uma opção técnica (§6) que depende de decisão do Mike.

## 1. Recurso
- `image_title/image_title/sg_start.gim.gz` (RES.DAT), 128×40, GIM formato 5 (P8, swizzled), paleta RGBA8888 de 256 cores.
- JP = EN (md5 do PNG 1991b7aa…); PT D2 = PT D1 entregue (c06bf30b…) — **o D1 entregue tem a mesma textura**.

## 2. Textura (PNG / GIM)
- Linhas e colunas de borda: JP e PT idênticas nas linhas 38–39 (só o quadrado preto); coluna 127 vazia; nenhum px transparente com
  RGB ≠ 0. **Não há risco na textura.** Resíduos quase invisíveis no PT (alfa 1–5) em (94,0), (92–93,1), (17–18,38): não formam
  linha e não são o traço relatado.
- Ciclo PNG → GIM → ISO: a textura da ISO de teste é a mesma do D1 entregue (md5 do PNG decodificado c06bf30b…).

## 3. Mecanismo (lido na RAM do jogo, tela de título)
- Objeto de textura do motor (0x08ccef20): dimensões declaradas **128×64** (potência de 2), área útil 128×40, formato 5,
  paleta em 0x08cd08c0. Pixels em 0x096ad740 (5.120 bytes).
- Os 3.072 bytes seguintes (linhas 40–63 da textura declarada) são **dados arbitrários do heap** (2.755 bytes ≠ 0), iguais em duas
  execuções (endereço e conteúdo determinísticos após a inicialização).
- Com filtragem bilinear, a última linha do retângulo desenhado mistura a linha 39 com a linha 40 (lixo). O retângulo é
  alinhado aos eixos (a inclinação está desenhada na textura), por isso o traço é **horizontal** e atravessa **toda a largura** da
  textura, além do texto — exatamente como na captura do Mike.

## 4. No jogo (PPSSPP 1.20.4 isolado, OpenGL, resolução 2×, filtragem Auto, anisotropia 4× = config do Mike; gravação 961×544)
| caso | linha 425 (borda do retângulo): luminância média / px < 230 |
|---|---|
| JP original | 236,2 / 2 — traço **contínuo e claro** |
| PT 22NOV_ap | 233,4 / 92 — traço **tracejado**, com trechos mais escuros |
| PT, 24 linhas zeradas na RAM | 254,4 / 2 — **traço some** |
| PT, bytes restaurados | 233,4 / 92 — traço volta |

- Renderização por **software 1×** (config isolada padrão): **sem traço** (a amostragem não alcança a linha 40).
- A diferença JP × PT (contínuo × tracejado) vem da paleta: os mesmos bytes do heap viram cores/alfas diferentes em cada paleta.
- Folha: `evidencias/FOLHA_P01_JP_PT_experimento_RAM.png`; quadros em `evidencias/`; sessões `testes/visuais/etapaD_06dez/s08…`
  (JP), `s09…`, `s10…`, `s11…` (PT; experimento) e vídeos `build/ppsspp/config/ppsspp/PSP/VIDEO/NPJH50569_2026-12-06_13-4*.avi`.

## 5. Conclusão
Efeito do próprio motor (textura de altura 40 declarada como 64, sem preenchimento) somado à filtragem do PPSSPP em resolução
interna > 1×. Existe no original. A arte "pressione start" está correta; nada a corrigir nela.

## 6. Opção técnica (só se o Mike quiser eliminar o traço, inclusive o que o original tem) — NÃO preparada como definitiva
- Gravar o GIM como **128×64** (arte nas linhas 0–39, linhas 40–63 transparentes): a GPU passaria a ler linhas transparentes do
  próprio arquivo. **Risco:** o motor usa a área útil (+0x10 do objeto) para o tamanho do retângulo; com 64 linhas o retângulo cresce
  e, se o motor centraliza o sprite, o texto pode se deslocar. Também foge da regra "manter dimensões do JP". Teste possível só na RAM
  (alterar a área útil e zerar as linhas) antes de qualquer arquivo — não executado.
- Alternativa frágil (não recomendada): reordenar a paleta para que os bytes do heap caiam em entradas transparentes — depende do
  conteúdo do heap, que muda se o título for aberto de novo a partir do jogo.
