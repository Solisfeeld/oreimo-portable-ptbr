# CG301A — investigação de uso no jogo e decisão de tradução (21/11)

## Evidências (dados do Disco 2 JP, `build/extraido/disco2_jp/`)
* **Índice em `image_event`:** CG301A = 448 · CG302A = 449 · … · CG306A = 453 · CG311A = 458.
* **Blocos de cena:** as cartas são mostradas pelo bloco 213, campo u16 na posição 6 = índice em `image_event`.
  * Usos encontrados (27): CG302A 1× (`_IYAM_0000A`, bloco 8), CG303A 13×, CG304A 3×, CG305A 1×, CG307A 1×, CG308A 1×, CG309A 1×, CG310A 5×, CG311A 1×.
  * **448 (CG301A) e 453 (CG306A): 0 usos**, nem no bloco 213 nem em qualquer outro tipo de bloco (varredura do campo da posição 6 em todos os blocos dos 269 OBJ).
* **Álbum** (`omake/omake_cg/data/AlbumList.txt`): 372 índices, de 0 a 446 → **448 não aparece**.
* **Nome do arquivo:** "CG301A" só aparece no diretório do RES.DAT; 0 ocorrências em EBOOT.BIN, BOOT.BIN, first.dat, envpsp.dat e nos .pmf.
* **Cópias em pastas de cena:** nenhuma pasta `script/<cena>/000` contém CG3xxA.
* **Texto do jogo:** nenhuma fala ou menu usa "if route", "IFルート" ou "アナザーストーリー"; a expressão só existe nas imagens CG301A e CG302A.
* A Fase 14 já tinha registrado o mesmo resultado ("Não exibidas no jogo: CG301A e CG306A", `traducao/disco2/auditoria_pre_integracao/FASE14_RECURSOS_RESTANTES/RELATORIO_FINAL.md`).

## Interpretação (não comprovada)
"if route" = rótulo de gênero (rota hipotética, "e se"); "Another Story" e "if route" têm o mesmo peso e corpo no design (dois rótulos, sem hierarquia).

## Decisão do Mike (21/11)
* **Opção A: "⚠ História alternativa"**, coerente com a CG302A (exibida, já aprovada). Sem "Rota IF", sem a opção C.
* Texto começando em x 89; sem preencher o espaço à direita.
* A CG301A será finalizada mesmo sem uso detectado (cobertura dos recursos); a CG302A não é reaberta.
* Método dos glifos aprovado (pena elíptica calibrada na letra original); desenhos de "a" e "s" ainda NÃO aprovados (refino pedido).
