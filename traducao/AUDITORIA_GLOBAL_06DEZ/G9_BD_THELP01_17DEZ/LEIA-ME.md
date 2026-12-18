# G-9 — bd_thelp01 (tela "Ajuda" do minijogo Troca-roupa/Quebra-blocos), D1 e D2 — para decisão do Mike

> **17/12: APROVADA a PT corrigida de 20/11 nos dois discos** → `AG/G9_BD_THELP01_APROVADO_17DEZ/LEIA-ME.md` (verificação do START feita; pendente a tela Ajuda na ISO consolidada do D2).

Iniciado em 17/12, depois do encerramento do T-8 (`AG/PROMPT_MIKE_17DEZ_T8_APROVACAO_DEFINITIVA_V4.md`). Só material existente;
**nada aprovado, aplicado ou construído.**

## O que é
* Recurso: `RES.DAT image_block/title/bd_thelp01.gim` (512×272). É o mesmo GIM nos dois discos: JP D1 = JP D2 = EN D1 (o EN do D1 não
  traduziu esta tela; só o EN do D2 traduziu).
* Onde aparece:
  * **D2:** título → Extras → Troca-roupa/Quebra-blocos → **Ajuda**. A opção existe no menu do minijogo (captura
    `testes/visuais/etapaE_07dez/s49_d2EXP_sw1x_pausa/capturas/mj_titulo_a.png`).
  * **D1:** o minijogo não está nos Extras (igual ao JP); a tela só existe no pacote.
* A tela "Ajuda" **nunca foi capturada no jogo**, em nenhuma versão.

## As duas opções (o texto PT é o mesmo nas duas; só muda o desenho das letras)
| | PT ATUAL (construtor) | PT CORRIGIDA 20/11 |
|---|---|---|
| Arquivo | `build/imagens/pt_ui/bd_thelp01.gim.png` (gerado por `ferramentas/imagens_texto.py`, ajuda_bloco), md5 165653e2 | `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d{1,2}/bd_thelp01.gim.png`, md5 2349a899 (mesma nos dois discos) |
| Onde está hoje | entrega do D1 (01/11) e ISOs de teste do D2 (F14/22NOV_ap/EXP) | só candidata; fora do manifesto 22NOV_ap |
| Fonte | Noto Sans CJK Regular (arredondada; g de dois andares) | glifos do EN do D2 transplantados pixel a pixel (fonte "quadrada" do original), mais 10 caracteres sem equivalente no EN (acentos, ç etc.) desenhados no mesmo estilo |
| Medidas × EN | maiúsculas 11 px × 9 do EN; minúsculas 8 × 7; antisserrilhado mais suave; base da coluna da direita desalinhada em 2 px (auditoria tipográfica de 20/11: `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/AUDITORIA_BLOCO_KUZUSHI.tsv`) | corpo, hastes, bases e colunas do EN |
| Técnica | PNG de 486 cores (quantizado para P8 no build) | 256 cores (P8); muda só a área do texto (x 101–448, y 15–256); o resto = JP pixel a pixel |

Texto (igual nas duas): Direcionais / Mover a raquete; Botão ○ / Lançar a bola; Botão START / Pausar o jogo; Ganha uma raquete extra!;
A bola atravessa os blocos!; A raquete fica mais comprida!; A raquete fica mais rápida!?; A bola gruda na raquete!; A bola se divide!;
A bola fica mais rápida!?; Uma barreira impede a bola de cair 3 vezes!

## Folhas para a decisão (existentes)
* `traducao/AUDITORIA_GRAFICA_COMPLETA_21NOV/folhas/BD_THELP01_escolha.png`: JP, EN do D2, PT atual e PT corrigida, em 1:1 e 2×.
* `AG/CONFERENCIA_MIKE_07DEZ/itens/09_bd_thelp01/09_bd_thelp01_D{1,2}.png`: JP, EN, PT vigente e PT corrigida em fundo cinza e
  xadrez, 1:1 e ×1.

## Análise técnica (não é aprovação)
* A PT corrigida segue a regra de tipografia do projeto: fonte compatível com a do original, mesmo peso e corpo, colunas e bases do EN.
* A PT atual é legível, mas usa outra fonte, com corpo maior. A diferença aparece ao lado do "Iniciar / Ajuda / Sair" do próprio minijogo.
* O que a imagem estática não responde: como a tela aparece no jogo.
  * Essa conferência é feita no PPSSPP sobre a ISO de teste consolidada, como nos itens G-1 a G-8.
  * Ou antes, se você pedir, com uma ISO de teste do D2 só com este recurso.

## Depois da decisão
* **Corrigida:** 2 linhas no 22NOV_aq (D1 e D2, destino `image_block/title/bd_thelp01.gim`) e arquivos somente leitura. No D1 só entra
  num novo build autorizado (a tela não é acessível no D1).
* **Atual:** nada muda; registra-se a decisão.
