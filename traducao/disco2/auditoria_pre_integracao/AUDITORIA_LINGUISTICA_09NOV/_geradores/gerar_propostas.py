#!/usr/bin/env python3
"""Parte 2 da auditoria linguística (09/11): 3_PROPOSTAS_POR_CENA.tsv e 4_DECISOES_HUMANAS.tsv.
Só lê os arquivos do projeto e os TSVs já gerados em AUDITORIA_LINGUISTICA_09NOV/. Nada é aplicado."""
import csv
import re
import sys
from pathlib import Path

ROOT = Path("/home/mike/Documentos/Oreimo")
sys.path.insert(0, str(ROOT / "ferramentas"))
import construir  # noqa: E402  (só construir.layout, função pura)
import tradfile  # noqa: E402

csv.field_size_limit(10 ** 9)
OUT = ROOT / "traducao/disco2/auditoria_pre_integracao/AUDITORIA_LINGUISTICA_09NOV"
for n in ("3_PROPOSTAS_POR_CENA.tsv", "4_DECISOES_HUMANAS.tsv"):
    if (OUT / n).exists():
        sys.exit(f"{n} já existe")


def rd(n):
    with open(OUT / n, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def caixas(pt, fala):
    try:
        b = construir.layout(pt, fala)
        return f"{len(b)} caixa(s), {sum(len(x) for x in b)} linha(s), maior linha {max(construir._LAYOUT.width_fn(l, fala) for x in b for l in x):.0f}u"
    except Exception as ex:  # noqa: BLE001
        return f"layout não calculado ({ex.__class__.__name__})"


CENAS = {p.stem: {e.idx: e for e in tradfile.parse(p)[1]} for p in sorted((ROOT / "traducao/disco2/cenas").glob("*.txt"))}
prop = []
P = prop.append
# a) 7 truncamentos -> texto completo segundo a decisão da PROPOSTA_FINAL_43
for r in rd("1b_CONFERENCIA_43_PROPOSTA_x_V4_TESTADA.tsv"):
    if "TRUNCADA" in r["situacao"]:
        e = CENAS[r["cena"]][int(r["idx"])]
        P([r["cena"], r["idx"], "fala/narração (bloco 100)", e.jp, r["pt_na_cena_e_na_ISO_V4"],
           r["pt_final_proposto_TEXTO_COMPLETO"],
           f"RESTAURAR TEXTO COMPLETO (#{r['n']}, decisão {r['decisao_proposta']}): a cena/ISO V4 tem só o trecho final; "
           "a PROPOSTA_FINAL_43 e a reavaliação guardaram um resumo com '...' e a integração copiou o resumo",
           caixas(r["pt_final_proposto_TEXTO_COMPLETO"], e.speaker_jp is not None),
           "PROPOSTA_FINAL_43 + V4 (texto completo); sem redação nova", "ALTA — perda de conteúdo exibida no jogo"])
# b) reticências encurtadas no início da fala (só pontuação)
RUN_JP = re.compile(r"[…‥]+")
RUN_PT = re.compile(r"\.{3,}")
for r in rd("1_INVENTARIO_303_E_6.tsv"):
    if "reticências encurtadas" not in r["achados_objetivos_09nov"]:
        continue
    jp, pt = r["jp"], r["pt_atual"]
    j = re.sub(r"｛\d+：|｝", "", jp)
    runs_j = [(m.start(), len(m.group())) for m in RUN_JP.finditer(j)]
    novo, desloc = pt, 0
    for i, (m, (pos, n)) in enumerate(zip(list(RUN_PT.finditer(pt)), runs_j)):
        inicio = pos == 0 or j[:pos].strip("　「『（") == ""
        if (n >= 4 or inicio) and len(m.group()) < 6:
            a, b = m.start() + desloc, m.end() + desloc
            novo = novo[:a] + "......" + novo[b:]
            desloc += 6 - len(m.group())
    extra = f" (está entre as 43: #{r['n_43']} — ajustar sobre o texto que for aprovado)" if r["n_43"] else ""
    P([r["cena"], r["idx"], "fala", jp, pt, novo,
       "SÓ PONTUAÇÃO: 「……」 no início da fala / 「…………」 → '......' (GLOSSARIO l.21; prática do Disco 1 e do Disco 2)" + extra,
       "largura +3 pontos; nenhuma palavra alterada", "regra do GLOSSARIO", "BAIXA — formatação"])
# c) balões de réplica com proposta
for r in rd("2b_BALOES_REPLICA_91.tsv"):
    if r["estado"].startswith("PROPOSTA"):
        P([r["fala_de_referencia"].split("@")[0] or "_" + r["imagem"][:-1], r["imagem"], "balão de réplica (imagem)",
           r["jp_balao"], "(imagem em japonês)", r["proposta_pt_balao"],
           f"coerente com a fala da cena: {r['nota']}",
           f"{len(r['proposta_pt_balao'])} caracteres (Disco 1: até 32); exige gerar a imagem (tukkomi.py hoje só lê o TSV do Disco 1)",
           "Claude 09/11, a partir do JP do balão e do PT já integrado da fala", "MÉDIA — texto visível em japonês"])
# d) álbum com proposta
for r in rd("2d_ALBUM_71.tsv"):
    if r["estado"].startswith("PROPOSTA"):
        n = int(r["caracteres"])
        P(["omake_cg/AlbumList.txt", r["n"], "título de CG (Álbum)", r["jp"], "(japonês)", r["proposta_pt"],
           r["nota"] or "tradução direta do JP; EN só como referência",
           f"{n} caracteres{' — acima do maior título do Disco 1 (44): conferir no Álbum' if n > 44 else ''}; acentos via album.py (cp932 remapeado)",
           "Claude 09/11 (JP; EN da ISO EN como referência)", "MÉDIA — texto visível em japonês"])
# e) títulos do envpsp sincronizáveis
for r in rd("2c_TITULOS_ENVPSP_232.tsv"):
    if r["estado"].startswith("SINCRONIZAR"):
        P(["envpsp.tsv", r["token"], "título de cena (envpsp)", r["jp"], "(vazio → japonês no fluxograma/lista)", r["pt_fonte"],
           f"copiar do bloco 700 de {r['cena@bloco700']} (é o que sincronizar_envpsp.py --disco 2 faz)",
           "mesmo texto já validado no Histórico", "PT já existente na cena", "MÉDIA — texto visível em japonês"])
with open(OUT / "3_PROPOSTAS_POR_CENA.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["cena_ou_arquivo", "indice_ou_token", "tipo", "jp", "pt_atual_exibido", "pt_proposto", "base_e_justificativa",
                "compatibilidade_tecnica", "origem_da_proposta", "prioridade"])
    w.writerows(sorted(prop, key=lambda x: (x[9][:4] != "ALTA", x[0], str(x[1]).zfill(6))))

# ---------------------------------------------------------------- decisões humanas
dec = []
D = dec.append
c43 = {(r["cena"], r["idx"]): r for r in rd("1b_CONFERENCIA_43_PROPOSTA_x_V4_TESTADA.tsv")}
D(["D01", "ロリコン万歳 / ロリコンばんざい — forma de 'lolicon'", "_KIFK_0007A@120; _LTAM_0003A@1; envpsp 6109 (título, vazio) e 2619 (resumo); balão KIFK_0006TB; 2610 _KIFK_0006T@60",
   "ISO V4 testada e cenas: 「｛150：Viva os lolicons!!!｝」 e título 「Viva os lolicons!」 (reavaliação crítica, 08/11 18:24) · "
   "PROPOSTA_FINAL_43 (08/11 15:28) e V4: 「｛150：Viva o lolicon!!!｝」 e título 「Viva o Lolicon!」 (L maiúsculo) · "
   "envpsp 2619 (já no jogo): 「…despertei para a lolicon…」「Viva a lolicon!!」 (feminino) · Disco 1: sempre pessoa no masculino ('seu lolicon', 'você é lolicon') · 2610 KIFK_0006T@60: 'despertei como um lolicon'",
   "A) 'Viva os lolicons!' (pessoas; o que está testado) · B) 'Viva o lolicon!' (conceito; o que a proposta registra) — em qualquer caso: título com minúscula, envpsp 6109 igual ao bloco 700 de _LTAM_0003A@1 e envpsp 2619 sem o feminino",
   "A reavaliação diz que 'os lolicons' é 'preferência editorial do Mike', mas não achei registro dessa preferência em GLOSSARIO, STATUS, PENDENCIAS nem nos relatórios. As duas leituras do JP são possíveis; a escolha é editorial. O feminino do envpsp 2619 não tem base em nenhuma das duas.",
   "Mike"])
for k, r in sorted(c43.items(), key=lambda x: int(x[1]["n"])):
    if "reavaliação" in r["situacao"]:
        D([f"D02-{r['n']}", f"#{r['n']} proposta × versão integrada/testada", f"{r['cena']}@{r['idx']}",
           f"PROPOSTA ({r['decisao_proposta']}): 「{r['pt_final_proposto_TEXTO_COMPLETO']}」 · CENA/ISO V4: 「{r['pt_na_cena_e_na_ISO_V4']}」 · teste: {r['status_visual_teste']}",
           "A) manter a proposta (pede reconstrução e novo teste) · B) adotar o texto da reavaliação já testado",
           "a cena contém o texto da reavaliação crítica, integrado depois da proposta; nada foi alterado aqui", "Mike"])
D(["D03", "店員: vendedor × vendedora", "_FAYA_0028A@55 (cena), @69/@74 (2610)", "PT atual: 'o vendedor'; medição de F0 indica voz feminina; EN 'she'",
   "ouvir build/audio_conferencia/FAYA_0028A_0{54,56,61,73}_tenin.wav; se feminina: as 3 juntas", "pendente desde 07/11", "Mike (ouvido)"])
D(["D04", "お姉ちゃん大好き①", "_DSAO_0019A@124 (cena)", "atual 'eu amo a minha maninha①' (diminutivo sugere irmã mais nova; é a irmã mais velha)",
   "A) mana · B) irmãzona · C) manter", "pendente desde 07/11", "Mike"])
D(["D05", "先輩 como substantivo: 'senpai' × 'veterano'", "#25 _GSEN_0003A@69 (受けの先輩として); envpsp 2745 セクハラ先輩 'Veterano do Assédio'",
   "GLOSSARIO l.77: 先輩 = veterano(a); l.94/l.176: 'senpai' como tratamento (Kuroneko, Sena). A V4 trocou o substantivo por 'senpai'",
   "A) 'senpai' também como substantivo na fala da Sena · B) 'veterano' (GLOSSARIO l.77) e registrar a exceção", "afeta a coerência com o apelido 'Veterano do Assédio'", "Mike"])
D(["D06", "Reticências 「……」 no meio/fim da fala", "Disco 2 inteiro (não só as 303)",
   "GLOSSARIO l.21 e Disco 1: '...' (meio 2.371 × 180; fim 2.744 × 117) · Disco 2: '......' (meio 1.772 × 157; fim 1.729 × 101)",
   "A) normalizar o Disco 2 para o GLOSSARIO (mudança mecânica em ~3.500 ocorrências, teste de quebra depois) · B) registrar no GLOSSARIO a exceção do Disco 2 · C) deixar como está",
   "os relatórios V4 citam 'regra: 6 pontos' para 「…………」, correto; para 「……」 no meio a regra escrita é '...'", "Mike"])
for a, b in (("_CKUR_0018A@28", "_CKUR_0018B@28"), ("_CKUR_0018A@40", "_CKUR_0018B@40"), ("_CKUR_0018A@71", "_CKUR_0018B@79"), ("_EMAN_0027A@74", "_EMAN_0027A@215")):
    D([f"D07-{a}", "variantes paralelas: mesmo JP, PT diferente", f"{a} × {b}", "ver 1_INVENTARIO (coluna achados)",
       "escolher uma redação para as duas", "conteúdo reservado: o Claude não escolhe a redação", "revisor humano"])
D(["D08", "Nome do Record 54 (ぼうぎょ)", "envpsp 2768", "PT atual 'DEFENDER' (verbo; série LUTAR / DEFENDER / GOLPE ESPECIAL, maiúsculas de menu de RPG como no Disco 1). Os testes registraram como 'em inglês'",
   "A) manter 'DEFENDER' · B) 'DEFESA' (substantivo, como ぼうぎょ; evita parecer inglês) — se B, conferir a descrição 2770", "não é texto sem tradução", "Mike"])
D(["D09", "Revisão humana das 303", "1_INVENTARIO_303_E_6.tsv", "N3 43 · N2 43 · N1 203 (uma passagem só) · N0 14 (justificativa genérica: _KIFK_0021A@56/57/64, _KIFK_0022A@39/61 e interjeições)",
   "prioridade: N0 → N1 → N2; as 43 dependem da D02", "nenhuma das 303 tem aprovação humana; a passagem do Claude 4.6 errou ao menos uma vez (_LTAM_0003A@31, revertido na V3)", "revisor humano de japonês"])
D(["D10", "438 traduções antigas de CONFERÊNCIA EXTERNA", "humana/auditoria_fidelidade.tsv", "6 conferidas pelo Claude 4.6 (FIEL, com evidência) · 432 sem nenhuma conferência",
   "conferência humana", "estão nas cenas e entram na ISO", "revisor humano"])
D(["D11", "Balões e títulos do álbum reservados", "2b_BALOES_REPLICA_91.tsv; 2d_ALBUM_71.tsv",
   "balões: 28 RESERVADOS (fala correspondente só na tradução externa) + 4 DECISÃO · álbum: 41 RESERVADOS + 5 DECISÃO (gênero/número sem base, falante incerto)",
   "traduzir junto com a aprovação das 2.610 (o balão deve casar com a fala aprovada)", "", "revisor humano / Mike"])
D(["D12", "Selo do canto superior direito da janela de Record", "textura não identificada", "visto em japonês nos testes de 09/11",
   "localizar a textura; entra na fila das imagens (revisão visual suspensa desde 04/11)", "", "Mike"])
with open(OUT / "4_DECISOES_HUMANAS.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["id", "assunto", "onde", "situacao_e_evidencia", "opcoes", "observacao", "quem_decide"])
    w.writerows(dec)
print(len(prop), "propostas;", len(dec), "decisões")
import collections
print(collections.Counter(x[2] for x in prop))
