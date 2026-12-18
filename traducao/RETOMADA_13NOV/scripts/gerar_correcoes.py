#!/usr/bin/env python3
"""Retomada 13/11: gera CORRECOES_DISCO1.tsv (11 textos + 4 campos de Record) a partir dos registros; a coluna de teste
vem de _trabalho/testes_por_correcao.tsv (preenchida depois dos testes no PPSSPP), se existir."""
import csv
from pathlib import Path
A = Path(__file__).resolve().parents[1]
F = A.parent / "disco1/auditoria_final_integridade"
csv.field_size_limit(10 ** 8)
rd = lambda f: list(csv.DictReader(open(f, encoding="utf-8"), delimiter="\t"))
inv = {(r["cena"], r["idx_jp"]): r for r in rd(A / "INVENTARIO_DISCO1.tsv")}
testes = {(r["cena"], r["idx"]): r for r in rd(A / "_trabalho/testes_por_correcao.tsv")} if (A / "_trabalho/testes_por_correcao.tsv").exists() else {}
ORIG = {("AKYO_0038T", "140"): "CONFIRMADA 06/11 → CORRECAO 10/11", ("BKIR_0107A", "328"): "CONFIRMADA 06/11 → CORRECAO 10/11",
        ("FAYA_0035A", "288"): "SUSPEITA 06/11 → CORRECAO 10/11", ("CKUR_0085G", "12"): "nova 10/11 (fila geral, lote 6)",
        ("AKYO_0160A", "35"): "alerta de triagem 06/11 → CORRECAO 10/11 (releitura ROMANCE)",
        ("DSAO_0026T", "431"): "nova 10/11 (releitura ROMANCE)", ("AKYO_0145A", "750"): "nova 13/11 (fila ROMANCE restante, lote 1)"}
out = []
for r in rd(F / "CANDIDATA_DISCO1/correcoes_aplicadas.tsv") + rd(A / "candidata/correcoes_aplicadas_retomada.tsv"):
    u = inv[(r["cena"], r["idx"])]
    t = testes.get((r["cena"], r["idx"]), {})
    out.append({"tipo": "texto", "cena": r["cena"], "idx_jp": r["idx"], "bloco_emitido": u["bloco_candidata"], "locutor_jp": u["locutor_jp"] or "narração",
                "jp": u["jp"], "atual_na_entrega": r["pt_antigo"], "corrigido_na_candidata": r["pt_novo"], "justificativa": r["fundamento"],
                "origem": ORIG.get((r["cena"], r["idx"]), "CONFIRMADA 06/11 (interface) → CORRECAO 10/11"),
                "impacto_tecnico": f"caixas {u['caixas']}→{u['caixas']} (iguais); nenhum índice de 702/1400/1301 muda; códigos iguais",
                "aplicacao": r["estado"] + " (troca condicionada na cópia isolada)", "necessidade_de_teste": "exibição no jogo (texto novo)",
                "teste": t.get("resultado", "pendente")})
REC = [("BKIR_0107A", "217", "opção 2 destino", "465", "465", "466", "1 continuação entre o 1301 e o destino; o construtor oficial só remapeia a opção 1",
        "com o Record 28 na 2ª opção, a entrega salta para o bloco 703 (troca de cena) anterior ao destino certo; a candidata vai à fala 466 (JP 465)"),
       ("CKUR_0178A", "33", "opção 1 contagem", "3", "4", "3", "regra antiga conta a partir do destino (47); a continuação de @48 cai nessa faixa",
        "na entrega o Record 30 é aceito numa 4ª fala (@38, depois do salto 37→38); na candidata, só nas 3 falas da JP"),
       ("EMAN_0015A", "161", "opção 1 contagem", "5", "5", "6", "@165 tem 2 caixas dentro da janela; a regra antiga não conta a continuação",
        "na entrega a janela fecha uma fala antes: o Record 50 deixa de ser aceito na última fala da JP (@166 'Hmm, o que eu faço...')"),
       ("EMAN_0041A", "94", "opção 1 contagem", "6", "6", "7", "@96 tem 2 caixas dentro da janela",
        "na entrega a janela fecha uma fala antes: o Record 53 deixa de ser aceito na última fala da JP (@100 'Isso... sumiu.')")]
for c, i, campo, jp, ent, cand, causa, efeito in REC:
    t = testes.get((c, "1301@" + i), {})
    out.append({"tipo": "Record (1301)", "cena": c, "idx_jp": i, "bloco_emitido": i, "locutor_jp": "", "jp": f"{campo} JP = {jp}",
                "atual_na_entrega": ent, "corrigido_na_candidata": cand, "justificativa": f"contagem = nº de falas da janela, incluindo continuações (Fase 8, confirmado na ISO JP do Disco 2); causa: {causa}",
                "origem": "Fases 8–10 (Disco 2) e 10/11; conferido de novo nesta sessão (estrutura_d1.py)",
                "impacto_tecnico": efeito, "aplicacao": "construtor com o patch experimental da Fase 9 (só na raiz isolada)",
                "necessidade_de_teste": "jogo: obter o Record e usá-lo na última fala da janela", "teste": t.get("resultado", "pendente")})
with open(A / "CORRECOES_DISCO1.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(out)
print(len(out))
