# E6 — P01 ("pressione start") e P06 ("Ir"): busca de uma solução segura (07/12/2026)

Pedido do Mike (item 7 de `AG/PROMPT_MIKE_06DEZ_CONTINUIDADE_POS_AUDITORIA.txt`): eliminar o traço, inclusive o herdado do JP, sem
alterar lettering, ícones, dimensões, posicionamento, animações, composição nem o funcionamento da interface; conferir o efeito da
diferença entre as 40 linhas efetivas e as 64 declaradas. **Nada aplicado; nenhuma ISO; nenhuma sessão nova do PPSSPP nesta etapa.**

## 1. Achado novo: de onde vêm os bytes da "linha 40"
- A etapa D mostrou que o motor declara a textura como 128×64 e só preenche 128×40. Os 3.072 bytes seguintes (linhas 40–63) eram "lixo
  do heap", iguais em duas execuções (dumps `testes/visuais/etapaD_06dez/s10_…/dumps/apos_px_sgstart_antes.bin` e `s11_…/antes_s11.bin`).
- Hoje: os primeiros 960 bytes desse lixo são, byte a byte, o trecho do **`image_title/image_title/al_bg.gim.gz` comprimido**
  (deslocamento 2.096 dentro do arquivo; RES.DAT da 22NOV_ap, posição absoluta 56.549.424). Outros trechos vêm do mesmo arquivo
  (deslocamento 1.072). Ou seja, é o buffer de leitura de um recurso carregado antes, liberado e reaproveitado.
- Consequência: o conteúdo é **determinístico para um dado RES.DAT e uma dada ordem de carregamento**, mas pode mudar se a tela de
  título for aberta por outro caminho (por exemplo, ao voltar do jogo) ou se o al_bg for recomprimido. No JP o al_bg comprimido é outro.
  Por isso o traço do JP é contínuo e o do PT, tracejado.

## 2. Efeito das 40 linhas efetivas × 64 declaradas
- Só a **linha 40** influencia o que aparece na tela. A filtragem bilinear lê apenas o texel vizinho imediato. Na resolução 2×, a
  última linha de tela desenhada amostra v = 39,25, ou seja, 75 % da linha 39 e 25 % da linha 40. Em 3× ou mais é a mesma linha 40,
  com peso menor. As linhas 41–63 nunca são amostradas, porque o retângulo desenhado tem 40 linhas.
- Na camada P8 com swizzle (blocos de 16 bytes × 8 linhas), a linha 40 corresponde aos 16 primeiros bytes de cada um dos 8 blocos
  da fileira 5: 128 bytes de heap, com 84 valores distintos. Hoje 91 desses 128 bytes caem em entradas visíveis da paleta do PT
  (alfa médio 90).

## 3. Opções avaliadas
| opção | muda o quê | resultado esperado | segura? |
|---|---|---|---|
| A. GIM com 64 linhas (40–63 transparentes) | dimensões declaradas | elimina o traço se o motor desenhar só 40 linhas; mas o motor tira a área útil do cabeçalho do GIM. Com 64 linhas, o retângulo cresce e o texto pode se deslocar | **não** (viola "dimensões/posicionamento") |
| B. GIM com h = 40 e bloco de pixels com 64 linhas | bloco de pixels maior que o cabeçalho | o motor **copia** os pixels para um buffer próprio (a paleta e os pixels ficam em regiões separadas da RAM; depois dos pixels vem lixo, não o bloco de paleta). Se copiar pelo tamanho do bloco para um buffer do tamanho do cabeçalho, transborda o heap | **não** (risco de corromper memória; só testável com ISO) |
| C. **Reordenar índices da paleta** (candidata deste E6) | só a numeração dos índices; RGBA de cada texel idêntico (verificado) | os 84 valores da linha 40 passam a apontar, quanto possível, para entradas transparentes. São 228 entradas visíveis para só 172 índices livres, então 56 entradas visíveis precisam usar valores da linha 40; ficam as de menor alfa (1–60), nos valores menos frequentes. Alfa médio da linha 40: **90 → 13** (máx. 253 → 60) | **parcial e frágil**: depende do conteúdo do heap; não elimina o traço; não piora o caso médio |
| D. Alterar o motor (zerar o buffer ou alocar 64 linhas) | EBOOT | eliminaria em todos os casos | fora do escopo; exige autorização específica |

## 4. Candidata C (experimental, NÃO aplicada)
- `sg_start_CANDIDATA_E6_remap_paleta.gim`: entrada md5 dfee3427… (sg_start.gim.gz decomprimido da 22NOV_ap), saída md5 aff99d30….
  Decodificação idêntica à do PT atual (128×40, RGBA texel a texel). Relatório: `RELATORIO_remap.json`. Script:
  `AG/scripts/e6_remap_paleta_sg_start_07dez.py`.
- **Integração:** a A3 codifica a partir de PNG (encode_to_gim monta a própria ordem da paleta). Por isso a ordem dos índices desta
  candidata não sobrevive à A3. Para entrar no build, precisa de injeção direta do GIM, o que é uma mudança na A3 e exige autorização.
- **Validação proposta (antes de qualquer ISO):** um experimento na RAM igual ao s10/s11. Na tela de título em OpenGL 2×, gravar os
  5.120 bytes de índices e os 1.024 de paleta da candidata nos endereços medidos (pixels 0x096ad740, paleta 0x08cd08c0, a reconfirmar
  por findbytes), filmar, medir a linha 425 como na etapa D e restaurar. Repetir depois de voltar ao título a partir do jogo, para
  medir a fragilidade.
- **P06 ("Ir", `sg_go`, 64×40):** mesmo mecanismo. Ainda não há dump do heap depois dos pixels do sg_go (o experimento da etapa D foi
  só no sg_start). Sem esse dump não é possível montar a remap.

## 5. Recomendação
Nenhuma das opções cumpre ao mesmo tempo "elimina o traço" e "não altera dimensões, funcionamento nem depende do estado do heap". O
traço existe no JP (P01/P06: característica do motor + filtragem do PPSSPP em resolução > 1×; ausente em software 1×). A C reduz a
intensidade no estado medido sem mudar nenhum pixel. **Decisão do Mike:** (1) manter como no original; (2) autorizar o experimento C
na RAM (sem ISO) e, se der certo, a injeção direta do GIM na A3; ou (3) estudar a opção D no EBOOT.
