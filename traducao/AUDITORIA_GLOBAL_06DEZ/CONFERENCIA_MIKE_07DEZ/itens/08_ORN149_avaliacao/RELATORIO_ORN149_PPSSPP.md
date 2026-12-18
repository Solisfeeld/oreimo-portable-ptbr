# ORN149 (PODRE) no PPSSPP — teste autônomo (06/12/2026, etapa D, passo D3)

Estado: **VISTO NO JOGO nos 3 formatos, em renderização por software 1× (captura exata da VRAM)**. O cut-in e o ícone 128 são
idênticos à A27m4 (diferença máxima 1 e 3 níveis, da mistura com o fundo). O pequeno aparece em escala (≈0,79×), então a comparação
é aproximada.
**Atualização 06/12 (sessão s13):** visto também em **OpenGL 2×** (a config do Mike), por gravação de vídeo: cut-in limpo e pequeno
na janela 172 (selecionado/USAR?/USOU!!) — `opengl2x_video/` (quadros do AVI; sem comparação de pixel, a filtragem e a compressão
mudam os valores). **Não substitui a conferência do Mike**: animação e áudio não foram avaliados. Nada foi alterado no ORN149 (trabalho encerrado em 04/12); nada foi formalizado.

## Ambiente
* ISO `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso` (md5 0bd94f1d…, conferido no D0), sem modificação.
* PPSSPP 1.20.4 isolado (`ferramentas/ppsspp/rodar_ppsspp.sh`), config isolada em software 1×; servidor de comandos
  `ferramentas/ppsspp/cenarios/servidor_comandos.py` e cliente `cmd.py`. Sessão `testes/visuais/etapaD_06dez/s12_d2_22NOV_ap_sw1x_percurso_ORN149`
  (log completo em `log_comandos.txt`).
* Percurso real, sem cheats nem desbloqueio forjado: Novo jogo → prólogo `_AKYO_0000A` (Record do tutorial aplicado) → escolha da Sena →
  `_GSEN_0011A`. Opções do jogo no cartão isolado: velocidade 5, Pular texto: Tudo, Pular com R: Tudo.

## Resultados
| formato | onde | evidência | comparação com a A27m4 |
|---|---|---|---|
| cut-in | `_GSEN_0011A` bloco 143 | `capturas/ORN149_cutin_bloco143_tela_inteira_sw1x.png`, `…_recorte_1x.png`; folha `FOLHA_ORN149_cutin_jogo_x_A27m4.png` | posição (176,52), 1:1; diferença máxima 1 (fundo 100,100,100) |
| pequeno | janela de Record do bloco 172 (não selecionado / selecionado com USAR?) | `capturas/ORN149_pequeno_janela172_*`; folha `FOLHA_ORN149_pequeno_jogo_x_A27m4.png` | desenhado em escala ≈0,79× (51×38) em (13,13); selecionado = ampliado e com brilho pelo motor; comparação por **SIMULAÇÃO** de escala (rotulada na folha) |
| ícone 128 | Lista O.R.E. (L) › No. 50 › ○ Dicas | `capturas/ORN149_icone128_ListaORE_Dicas_*`, `ListaORE_No50_PODRE_NOVO_sw1x.png`; folha `FOLHA_ORN149_icone128_jogo_x_A27m4.png` | posição (296,40), 1:1; diferença máxima 3 nos px opacos |

Ocorrência paralela (não é do ORN149): na tela de Dicas, a descrição PT do Record passa por cima do ícone 128 (linhas longas; o EN
também é longo; o JP tem ~17 caracteres por linha). Registrada em `OCORRENCIAS_06DEZ.tsv` (AG06) para comparação com o JP.

## Checkpoints criados (cartão isolado; `build/checkpoints/`, cada um com META.md e md5)
* `D2_22NOV_ap_slot01_AKYO0000A_p910`: prólogo, depois do Record do tutorial.
* `D2_22NOV_ap_slot02_GSEN0011A_inicio`.
* `D2_22NOV_ap_slot03_GSEN0011A_p139_antes_cutin`: logo antes do cut-in (bloco 143).
* `D2_22NOV_ap_slot04_GSEN0011A_p198_PODRE_obtido`: ramo 193 (PODRE usado na janela 172), Record 49/ORN149 obtido.
Backup do cartão anterior: `build/checkpoints/SAVEDATA_backup_antes_etapaD_06dez/`. Os saves pessoais do Mike não foram tocados.

## Para o Mike conferir (roteiro curto)
Abrir a mesma ISO na config pessoal (OpenGL 2×) e seguir `IF/candidatas/d2/records/ORN149_definitivos_A27m4_04dez/PROCEDIMENTO_PPSSPP_ORN149.md`
§2. Ou: carregar o slot 03 (cópia em `build/checkpoints/…slot03…`, copiar para o cartão de teste com a autorização dele) e avançar até o
cut-in; depois a janela 172 e Lista O.R.E. › No. 50 › Dicas.
