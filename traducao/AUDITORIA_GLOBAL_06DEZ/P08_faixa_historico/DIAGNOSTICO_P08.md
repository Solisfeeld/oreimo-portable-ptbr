# P08 — comandos do Histórico saindo da faixa (D2) — DIAGNÓSTICO (06/12/2026, etapa D)

Estado: **CONFIRMADO NO JOGO (D2)**; **causa comprovada** (o D2 não recebeu a correção textual aprovada no D1 em 16/10);
**proposta textual preparada, NÃO aplicada** (envpsp vigente do D2 intocado).

## 1. No jogo
ISO `build/iso_teste/Oreimo_D2_teste_ORN149_22NOV_ap.iso` (md5 0bd94f1d…), PPSSPP isolado, software 1×, sessão
`testes/visuais/etapaD_06dez/s12_d2_22NOV_ap_sw1x_percurso_ORN149` (△ = Histórico durante `_GSEN_0011A`).
* Fala com voz (4 comandos: □ Voltar à fala · △ Alternar exibição · ○ Ouvir · ✕ Voltar): o ícone □ fica em **x≈145–154**, à esquerda
  da borda inclinada da faixa (a faixa laranja-escura começa em x≈183–189 nas linhas 252–260) — o □ e o começo de "Voltar à fala"
  ficam sobre a área clara, fora da faixa. Evidência: `evidencias_jogo/hist_4comandos_D2_22NOV_ap.png`,
  `evidencias_jogo/ZOOM_hist_4comandos_x100-300_y228-268_4x.png`.
* Fala sem voz (3 comandos, sem ○ Ouvir): □ em x≈198, dentro da faixa (`evidencias_jogo/hist_3comandos_D2_22NOV_ap.png`).

## 2. Causa
* O rodapé é alinhado à direita pelo jogo e soma as larguras dos rótulos; o envpsp não tem posições x (STATUS.md, bloco do D1
  de 16/10, linhas ~372–385).
* **D1 (aprovado, 16/10):** 表示切替 "Alternar exibição" → **"Trocar exibição"** nos 4 tokens do Histórico (D1 4154, 4176, 4205,
  4220); □ passou de x≈144 para x≈154, inteiro dentro da faixa (GLOSSARIO linha 236).
* **D2:** os 4 tokens equivalentes do Histórico continuam "Alternar exibição" (`traducao/disco2/sistema/envpsp.tsv`, linhas
  2603/2606/2610/2612), com a nota "Disco 1 token 3526 (mesmo contexto)" — mas o token 3526 do D1 é o 表示切替 de **outra tela** (a
  lista com ○ Confirmar · ✕ Voltar · □ Ordenar), que no D1 também continua "Alternar exibição". O D2 copiou a referência errada.
* Mapeamento pelo contexto (vizinhos no envpsp):

| D1 token | D2 token | vizinhos | D1 | D2 |
|---|---|---|---|---|
| 4154 | 4205 | バックジャンプ / 再生 | Trocar exibição | Alternar exibição |
| 4176 | 4227 | 再生 / 戻る | Trocar exibição | Alternar exibição |
| 4205 | 4256 | バックジャンプ / 戻る | Trocar exibição | Alternar exibição |
| 4220 | 4271 | 戻る / 変更を保存しますか？ | Trocar exibição | Alternar exibição |
| 3526 | 3566 | 並び替え / 決定 (outra tela) | Alternar exibição | Alternar exibição (coerente) |
| 3551 | 3591 | 決定 / 戻る (outra tela) | Alternar exibição | Alternar exibição (coerente) |

## 3. Proposta (NÃO aplicada) — `PROPOSTA_P08_envpsp_D2.tsv`
"Trocar exibição" nos tokens D2 **4205, 4227, 4256, 4271** (a mesma solução aprovada no D1; coerência D1×D2 e GLOSSARIO). Esperado:
□ ≈10 px mais à direita (como no D1: 144 → 154), dentro da faixa. **Só vale depois do teste no jogo** (nova ISO de teste,
não autorizada nesta etapa). Os tokens 3566/3591 ficam como estão (outra tela, igual ao D1; rodapé começa em x≥260).

## 4. Pendente
Autorização do Mike para aplicar a proposta no envpsp do D2 e conferir no PPSSPP (Histórico numa fala com voz).
