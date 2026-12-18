# G-9 — bd_thelp01 APROVADO (17/12/2026)

Aprovação do Mike: `AG/PROMPT_MIKE_17DEZ_G9_APROVACAO_BD_THELP01.md`. **PT corrigida de 20/11 para os dois discos.** Ficam aprovados
visualmente a tipografia, o tamanho das letras, o alinhamento, os acentos e a fidelidade ao estilo original.
Preservar exatamente esta versão, sem redesenhar. Pasta somente leitura.

| Arquivo | Origem | md5 | sha256 |
|---|---|---|---|
| `D1_bd_thelp01_APROVADO_G9.png` | `traducao/IMAGENS_FINAIS_AUDITORIA_17NOV/candidatas/d1/bd_thelp01.gim.png` (20/11) | 2349a899ea0a006c35fc60d96f0b05e8 | b5cfc726719e33f9… |
| `D2_bd_thelp01_APROVADO_G9.png` | `…/candidatas/d2/bd_thelp01.gim.png` (idêntica) | 2349a899ea0a006c35fc60d96f0b05e8 | b5cfc726719e33f9… |

* As duas são a mesma imagem: 512×272, 256 cores (P8). Muda só a área do texto (x 101–448, y 15–256); o resto é igual ao JP pixel
  a pixel. Os arquivos de origem também ficaram somente leitura.
* Destino: `RES.DAT image_block/title/bd_thelp01.gim`, nos dois discos.

## Verificação do botão START (pedida antes do encerramento) — FEITA
* Feita na ISO EXP do D2 que já existia (0f8c3adc), em software 1×, sessão `testes/visuais/G9_17dez/s02_D2EXP_start_bola_em_voo_sw1x`.
  Rota: Extras → Troca-roupa/Quebra-blocos → Iniciar → Kirino → fase 1 → lançar a bola → START com a bola no ar.
  * A s01 foi descartada: a bola caiu antes do START e não dava para medir nada.
* Resultado (folha `FOLHA_START_pausa_minijogo_D2_s02.png`):
  * Com START, a partida para: a bola fica parada no ar e as capturas de 1,5 s e de 5,5 s depois do START são idênticas (0 px).
  * Aparece o menu Continuar / Personagens / Título, igual ao do JP (つづける / キャラ選択 / タイトル, s50 de 07/12).
  * Com Continuar, a partida retoma do mesmo ponto, com os mesmos contadores (bloco 135, vidas 2), e a bola segue a trajetória.
* **Conclusão:** START suspende a partida sem perder o estado, e ゲームの中断 = "Pausar o jogo" está funcionalmente correto.
* O cartão continuou igual ao checkpoint `T8_CARTAO_ANTES_TESTE_MEMORIA_16dez`; nenhuma ISO foi construída.

## Integração (22NOV_aq) e verificação pendente
* Reserva: 2 linhas G-9 em `AG/DECISOES_MIKE_13DEZ/RESERVA_22NOV_aq.tsv` (D1 e D2).
* O recurso NÃO está no manifesto 22NOV_ap. Hoje o build usa a imagem desenhada pelo construtor (`ferramentas/imagens_texto.py` ›
  `ajuda_bloco`, md5 165653e2). No 22NOV_aq a aprovada tem de entrar no lugar dela, por linha nova no manifesto. Depois do build,
  conferir que o `bd_thelp01.gim` da ISO decodifica igual a esta PNG.
* **D1:** entra só num novo build autorizado. O minijogo não está nos Extras do D1, igual ao JP; não desbloquear (ordem do Mike).
* **PENDENTE, na ISO de teste consolidada do D2:** conferência visual da tela Ajuda em software 1× e em OpenGL 2×. Rota: título →
  Extras → Troca-roupa/Quebra-blocos → Ajuda.
