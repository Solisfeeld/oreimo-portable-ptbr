"""Testes do programa com o provedor SIMULADO (respostas roteirizadas; nenhuma tradução real acontece aqui).

python3 -m unittest discover -s ferramentas/tradutor_contextual/testes -v
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))

from tc import codigos as cod  # noqa: E402
from tc import contexto as ctxmod  # noqa: E402
from tc import perfis, processador, prompt, validador, xlsx  # noqa: E402
from tc.planilha import ErroPlanilha, Planilha  # noqa: E402
from tc.provedores import Simulado  # noqa: E402

DADOS = AQUI / "dados"
SINT = DADOS / "sinteticos.tsv"

# respostas roteirizadas (como se fossem do provedor) para as unidades sintéticas
RESP = {
    "今日は本当に疲れた……。早く家に帰りたい。": "Hoje eu estou muito cansada... Quero ir logo pra casa.",
    "俺も疲れたよ。でも、先に宿題を終わらせないと。": "Eu também tô cansado. Mas preciso terminar a lição primeiro.",
    "二人とも、もう遅いから気をつけて帰ってね。": "Vocês dois, já está tarde, voltem com cuidado.",
    "誰かが窓を開けたままにしていた。": "Alguém tinha deixado a janela aberta.",
    "｛150：すごい｝！＿このケーキ、本当に｛120：美味しい｝ね♪": "<f150>Nossa</f150>! Este bolo está realmente <f120>delicioso</f120>♪",
    "【中央図書館】は九時に開く①": "A 【Biblioteca Central】 abre às nove①",
    "駅前の新しいパン屋に行ったんだけど、すごく混んでいて、結局三十分も並んだんだ。でも、クロワッサンが焼きたてで、待った甲斐があったよ。今度は一緒に行こう。":
        "Fui na padaria nova em frente à estação, mas estava lotada e acabei ficando trinta minutos na fila. "
        "Mas o croissant estava saindo do forno, valeu a espera. Da próxima vez, vamos juntos.",
    "雨が降りそうだ。傘を持ってきてよかった。": "Parece que vai chover. Ainda bem que trouxe o guarda-chuva.",
    "先輩、明日の練習は何時からですか？": "Senpai, que horas começa o treino amanhã?",
    "明日は七時からだ。遅刻するなよ。": "Amanhã começa às sete. Não se atrase.",
    "はい、わかりました！絶対に遅れません。": "Sim, entendido! Não vou me atrasar de jeito nenhum.",
}


def glossario():
    g = ctxmod.Glossario()
    for n in ("glossario_sintetico.tsv", "personagens_sintetico.tsv", "relacoes_sintetico.tsv"):
        g.carregar_tsv(DADOS / n)
    return g


class Base(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp(prefix="tc_teste_"))
        self.entrada = self.dir / "entrada.tsv"
        shutil.copy(SINT, self.entrada)
        self.bytes_entrada = self.entrada.read_bytes()
        self.saida = self.dir / "out" / "saida.tsv"
        self.perfil = perfis.obter(None, Planilha.ler(self.entrada).cabecalho)
        self._sono = mock.patch.object(processador.time, "sleep", lambda s: None)   # sem espera entre tentativas
        self._sono.start()

    def tearDown(self):
        self._sono.stop()
        # a entrada nunca pode mudar
        self.assertEqual(self.entrada.read_bytes(), self.bytes_entrada, "a planilha de entrada foi alterada!")
        shutil.rmtree(self.dir)

    def rodar(self, prov, **kw):
        opc = processador.Opcoes(**{"tamanho_lote": 3, **kw})
        return processador.processar(self.entrada, self.saida, self.perfil, prov, glossario(), opc)


# ---------------------------------------------------------------------------------------------- planilha
class TestPlanilha(unittest.TestCase):
    def test_ida_e_volta_byte_a_byte(self):
        for texto in ["a\tb\n1\t\"x\"\"y\"\n", "a\tb\r\n1\t2\r\n", "﻿a\tb\n1\t2", "a\tb\n1\t｛150：テスト｝①♪\n"]:
            self.assertEqual(Planilha.de_texto(texto).para_texto(), texto)

    def test_linha_malformada(self):
        with self.assertRaises(ErroPlanilha):
            Planilha.de_texto("a\tb\n1\t2\t3\n")

    def test_nao_aceita_tab_ou_quebra_no_campo(self):
        p = Planilha.de_texto("a\tb\n1\t2\n")
        with self.assertRaises(ErroPlanilha):
            p.definir(0, "b", "x\ty")
        with self.assertRaises(ErroPlanilha):
            p.definir(0, "b", "x\ny")

    def test_gravacao_atomica_e_backup(self):
        d = Path(tempfile.mkdtemp())
        try:
            p = Planilha.de_texto("a\tb\n1\t2\n")
            p.salvar(d / "x.tsv")
            p.definir(0, "b", "3")
            p.salvar(d / "x.tsv")
            self.assertEqual((d / "x.tsv").read_text(), "a\tb\n1\t3\n")
            bks = list((d / "x.tsv.backups").iterdir())
            self.assertEqual(len(bks), 1)
            self.assertEqual(bks[0].read_text(), "a\tb\n1\t2\n")
            self.assertFalse([x for x in d.iterdir() if x.name.endswith(".tmp")])
        finally:
            shutil.rmtree(d)

    def test_xlsx_ida_e_volta(self):
        d = Path(tempfile.mkdtemp())
        try:
            p = Planilha.ler(SINT)
            xlsx.gravar(d / "x.xlsx", p.cabecalho, p.linhas, destaque={0: 2, 1: 3})
            cab, linhas = xlsx.ler(d / "x.xlsx")
            self.assertEqual(cab, p.cabecalho)
            self.assertEqual(linhas, p.linhas)
            # identificadores com zeros à esquerda continuam texto
            xlsx.gravar(d / "y.xlsx", ["idx"], [["0012"], ["1e3"]])
            self.assertEqual(xlsx.ler(d / "y.xlsx")[1], [["0012"], ["1e3"]])
        finally:
            shutil.rmtree(d)


# ---------------------------------------------------------------------------------------------- códigos
class TestCodigos(unittest.TestCase):
    def test_protecao_e_restauracao(self):
        jp = "｛150：すごい｝！＿このケーキ、本当に｛120：美味しい｝ね♪"
        c = cod.analisar(jp)
        self.assertEqual(c.fonte, ["150", "120"])
        self.assertEqual(cod.para_modelo(jp), "<f150>すごい</f150>！このケーキ、本当に<f120>美味しい</f120>ね♪")
        pt, _ = cod.restaurar("<f150> Nossa! </f150> Está <f120>delicioso</f120>♪", c)
        self.assertEqual(pt, "｛150：Nossa!｝ Está ｛120：delicioso｝♪")
        self.assertEqual(cod.conferir(pt, c), [])

    def test_codigo_perdido_e_rejeitado(self):
        c = cod.analisar("｛150：すごい｝！本当に｛120：美味しい｝")
        self.assertTrue(cod.conferir("Nossa! Delicioso!", c))
        self.assertTrue(cod.conferir("｛120：Nossa!｝ ｛150：Delicioso!｝", c))      # ordem trocada
        self.assertTrue(cod.conferir("｛150：Nossa!｝ ｛150：Delicioso!｝", c))      # valor alterado
        self.assertTrue(cod.conferir("｛150：Nossa! ｛120：Delicioso!｝", c))        # desbalanceado
        self.assertTrue(cod.conferir("<f150>Nossa!</f150> ｛120：Delicioso!｝", c))  # tag não restaurada

    def test_simbolos(self):
        c = cod.analisar("【中央図書館】は九時に開く①")
        self.assertEqual(cod.conferir("A 【Biblioteca Central】 abre às nove①", c), [])
        self.assertTrue(cod.conferir("A Biblioteca Central abre às nove①", c))
        self.assertTrue(cod.conferir("A 【Biblioteca Central】 abre às nove", c))
        self.assertTrue(cod.conferir("A 【Biblioteca Central】 abre às nove①①", c))

    def test_reposicoes_deterministicas(self):
        c = cod.analisar("明日も来てね♪")
        pt, av = cod.restaurar("Venha amanhã também!", c)
        self.assertEqual(pt, "Venha amanhã também!♪")
        self.assertTrue(av)
        c = cod.analisar("明日♪　また来てね。")           # ♪ no meio: não é reposto
        pt, _ = cod.restaurar("Amanhã, venha de novo.", c)
        self.assertTrue(cod.conferir(pt, c))
        c = cod.analisar("｛150：ちょっと待って！｝")
        self.assertEqual(cod.para_modelo_unidade("｛150：ちょっと待って！｝", c), "ちょっと待って！")
        self.assertEqual(cod.restaurar("Espera aí!", c)[0], "｛150：Espera aí!｝")
        c = cod.analisar("【中央図書館】は九時に開く")
        self.assertEqual(cod.restaurar("A Biblioteca Central abre às nove.", c, {"中央図書館": "Biblioteca Central"})[0],
                         "A 【Biblioteca Central】 abre às nove.")

    def test_onda_de_blocos(self):
        jp = "".join(f"｛{n}：{ch}｝" for n, ch in zip([140, 130, 120, 110], "まって"))
        c = cod.analisar(jp)
        self.assertEqual(c.fonte, ["140", "130", "120"])
        self.assertTrue(cod.conferir("Espera", c))

    def test_rubi_e_marcadores(self):
        c = cod.analisar("《本気：マジ》かよ＿嘘だろ")
        self.assertEqual(cod.para_modelo("《本気：マジ》かよ＿嘘だろ"), "本気（マジ）かよ嘘だろ")
        self.assertTrue(cod.conferir("《Sério》?", c))
        pt, av = cod.restaurar("Sério?＿Não acredito.¶", c)
        self.assertEqual(pt, "Sério? Não acredito.")
        self.assertTrue(av)


# ---------------------------------------------------------------------------------------------- perfis e contexto
CAB_FINAL = "cena idx jp en es falante ouvinte contexto codigos pt estado observacoes".split()
CAB_HUMANA = ("cena idx tipo locutor_jp locutor_pt genero_locutor destinatario genero_destinatario evidencia_destinatario "
              "relacao personagens_cena situacao_cena forma_enunciado notas_linguisticas jp en alinhamento_en es "
              "alinhamento_es contexto_antes contexto_depois codigos pt estado observacoes").split()


class TestContexto(unittest.TestCase):
    def test_deteccao_de_perfil(self):
        self.assertEqual(perfis.detectar(CAB_FINAL).nome, "final_pendente")
        self.assertEqual(perfis.detectar(CAB_HUMANA).nome, "humana_d2")
        self.assertEqual(perfis.detectar(CAB_HUMANA[:-3] + ["pt_atual", "pt", "estado", "observacoes"]).nome, "revisao_d2")
        self.assertIsNone(perfis.detectar(["x", "y"]))
        cab_d1 = ("CENA IDX JP EN ES PT_ATUAL MOTIVO FALANTE OUVINTE CONTEXTO CLASSIFICACAO ESTADO PT_CORRIGIDO "
                  "ALINHAMENTO_EN ALINHAMENTO_ES LOTE").split()
        self.assertEqual(perfis.detectar(cab_d1).nome, "auditoria_d1")
        self.assertEqual(perfis.detectar(cab_d1).editaveis, ["PT_CORRIGIDO", "ESTADO"])

    def test_pessoas(self):
        P = perfis.pessoas
        self.assertEqual([(p.nome, p.genero) for p in P("Sena (FEMININO) — fala")[0]], [("Sena", "feminino")])
        self.assertEqual([(p.nome, p.genero) for p in P("Tarou (MASCULINO), Hanako (FEMININO)")[0]],
                         [("Tarou", "masculino"), ("Hanako", "feminino")])
        self.assertEqual(P("NÃO DETERMINADO")[0][0].genero, perfis.NAO_DETERMINADO)
        self.assertEqual(P("NÃO SE APLICA (narração/pensamento)")[0][0].genero, perfis.NAO_SE_APLICA)
        self.assertTrue(P("Kyousuke (MASCULINO) — narração/pensamento")[1])
        self.assertEqual(P("Kirino", "feminino")[0][0].genero, "feminino")
        self.assertEqual(P("", "")[0], [])

    def test_unidades_e_referencias(self):
        p = Planilha.ler(SINT)
        uns = {u.chave: u for u in ctxmod.preparar(p, perfis.detectar(p.cabecalho), glossario())}
        u = uns["TESTE_0001A|12"]
        self.assertIsNone(u.es)
        self.assertIsNotNone(u.en)
        self.assertEqual(u.ausentes, ["ES"])
        self.assertEqual(len(u.ouvintes), 2)
        self.assertEqual(uns["TESTE_0002A|22"].ausentes, ["EN", "ES"])
        self.assertEqual(uns["TESTE_0002A|24"].pt_existente, "Obrigada.")
        u = uns["TESTE_0003A|30"]
        self.assertEqual([t.jp for t in u.glossario], ["先輩"])
        self.assertIn("caloura", u.relacao)
        self.assertEqual(u.depois[0]["jp"], "明日は七時からだ。遅刻するなよ。")
        # glossário: termo mais longo cobre o subtermo
        g = ctxmod.Glossario()
        g.termos = {"図書館": ctxmod.Termo("図書館", "biblioteca"), "中央図書館": ctxmod.Termo("中央図書館", "Biblioteca Central")}
        self.assertEqual([t.jp for t in g.ocorrencias("中央図書館に行く")], ["中央図書館"])

    def test_pedido_contem_metadados(self):
        p = Planilha.ler(SINT)
        uns = {u.chave: u for u in ctxmod.preparar(p, perfis.detectar(p.cabecalho), glossario())}
        for formato in ("translategemma", "chat"):
            msgs, campos = prompt.montar(uns["TESTE_0001A|12"], formato)
            texto = "\n".join(m["content"] for m in msgs)
            self.assertIn("Sensei (female)", texto)
            self.assertIn("Tarou (male); Hanako (female)", texto)
            self.assertIn("masculine plural", texto)
            self.assertIn("Not available for this line: ES reference", texto)
            self.assertIn("二人とも、もう遅いから気をつけて帰ってね。", texto)
            self.assertIn("en", campos)
            self.assertNotIn("es", campos)
        msgs, _ = prompt.montar(uns["TESTE_0001A|13"], "chat")
        self.assertIn("NOT DETERMINED", msgs[1]["content"])
        msgs, _ = prompt.montar(uns["TESTE_0002A|20"], "chat")
        self.assertIn("<f150>すごい</f150>", msgs[1]["content"])
        self.assertIn("<fN>", msgs[0]["content"])


# ---------------------------------------------------------------------------------------------- validação da resposta
class TestValidacaoResposta(unittest.TestCase):
    def setUp(self):
        p = Planilha.ler(SINT)
        self.u = {u.chave: u for u in ctxmod.preparar(p, perfis.detectar(p.cabecalho), glossario())}

    def v(self, chave, resp):
        return validador.validar_resposta(self.u[chave], resp)

    def test_rejeicoes(self):
        k = "TESTE_0001A|10"
        self.assertTrue(self.v(k, "")[1])
        self.assertTrue(self.v(k, "今日は疲れた")[1])                                     # japonês não traduzido
        self.assertTrue(self.v(k, "I'm really tired today... I want to go home soon.")[1])  # cópia do EN
        self.assertTrue(self.v(k, "I'm sorry, but I can't translate this.")[1])           # não é tradução
        self.assertTrue(self.v(k, "Speaker: Hanako. Tradução: Estou cansada.")[1])        # eco do pedido
        self.assertTrue(self.v(k, "「Estou cansada.」 e mais")[1])

    def test_largura_total(self):
        self.assertTrue(any("largura total" in e for e in self.v("TESTE_0001A|10", "N-não... ｎａ――")[1]))

    def test_eco_entre_parenteses(self):
        self.assertTrue(any("repetição" in e for e in
                            self.v("TESTE_0001A|10", "eu não sou (não sou) subordinado (subordinado) de ninguém")[1]))
        self.assertFalse(self.v("TESTE_0001A|10", "Hoje estou cansada (muito cansada mesmo).")[1])

    def test_limpezas_minimas(self):
        pt, erros, av = self.v("TESTE_0001A|10", "\"Hoje estou cansada. Quero ir para casa.\"")
        self.assertEqual((pt, erros), ("Hoje estou cansada. Quero ir para casa.", []))
        pt, erros, _ = self.v("TESTE_0001A|10", "Tradução: Hoje estou cansada.\nQuero ir para casa.")
        self.assertEqual((pt, erros), ("Hoje estou cansada. Quero ir para casa.", []))

    def test_avisos_de_omissao(self):
        pt, erros, av = self.v("TESTE_0002A|22", "Fui na padaria.")
        self.assertFalse(erros)
        self.assertTrue(any("omissão" in a for a in av))


# ---------------------------------------------------------------------------------------------- processamento
class TestProcessamento(Base):
    def test_fluxo_completo(self):
        prov = Simulado(respostas=dict(RESP))
        r = self.rodar(prov)
        self.assertEqual((r.processadas, r.traduzidas, r.pendentes), (11, 11, 0))
        ent, sai = Planilha.ler(self.entrada), Planilha.ler(self.saida)
        self.assertEqual(sai.cabecalho, ent.cabecalho)
        self.assertEqual(len(sai.linhas), len(ent.linhas))
        for i in range(len(ent.linhas)):
            jp = ent.valor(i, "jp")
            for c in ent.cabecalho:
                if c not in ("pt", "estado", "observacoes"):
                    self.assertEqual(sai.valor(i, c), ent.valor(i, c))
            if ent.valor(i, "pt"):
                self.assertEqual(sai.linhas[i], ent.linhas[i])          # PT preexistente: linha intocada
            else:
                esperado, _ = cod.restaurar(RESP[jp], cod.analisar(jp))
                self.assertEqual(sai.valor(i, "pt"), esperado)          # PT na linha correta
                self.assertEqual(sai.valor(i, "estado"), "AGUARDANDO REVISÃO")
                self.assertIn("tradução automática (simulado/teste", sai.valor(i, "observacoes"))
        self.assertEqual(sai.valor(4, "pt"), "｛150：Nossa｝! Este bolo está realmente ｛120：delicioso｝♪")
        v = validador.comparar(ent, sai, self.perfil, processador.Checkpoint(str(self.saida) + ".checkpoint.jsonl").registros)
        self.assertEqual(v["erros"], [])
        rel = json.loads(Path(str(self.saida) + ".relatorio.json").read_text())
        self.assertEqual(rel["cobertura_das_vazias"], "11/11")

    def test_provedor_recebe_o_conteudo(self):
        prov = Simulado(respostas=dict(RESP))
        self.rodar(prov, filtro={"TESTE_0001A|10"})
        msgs, campos = prov.pedidos[0]
        self.assertIn("今日は本当に疲れた……。早く家に帰りたい。", msgs[1]["content"])
        self.assertIn("Hanako (female)", msgs[1]["content"])
        self.assertIn("I'm really tired today", msgs[1]["content"])
        self.assertIn("Hoy estoy muy cansada", msgs[1]["content"])
        self.assertTrue({"jp", "en", "es", "falante", "ouvinte"} <= set(campos))

    def test_codigo_perdido_vira_pendente_sem_inventar(self):
        jp = "｛150：すごい｝！＿このケーキ、本当に｛120：美味しい｝ね♪"
        resp = dict(RESP)
        resp[jp] = ["Nossa! Este bolo está delicioso♪", "Nossa! Este bolo está delicioso♪"]
        prov = Simulado(respostas=resp)
        r = self.rodar(prov)
        self.assertEqual((r.traduzidas, r.pendentes), (10, 1))
        sai, ent = Planilha.ler(self.saida), Planilha.ler(self.entrada)
        self.assertEqual(sai.linhas[4], ent.linhas[4])        # pendente: pt vazio, estado/observações intocados
        reg = processador.Checkpoint(str(self.saida) + ".checkpoint.jsonl").registros["TESTE_0002A|20"]
        self.assertEqual(reg["status"], "pendente")
        self.assertIn("blocos de fonte", reg["motivo"])
        # a 2ª tentativa recebeu o aviso de correção
        pedidos_20 = [m for m, _ in prov.pedidos if jp.replace("＿", "")[:3] in m[1]["content"] or "<f150>" in m[1]["content"]]
        self.assertTrue(any("previous answer was rejected" in m[0]["content"] for m in pedidos_20))

    def test_segunda_tentativa_corrige(self):
        jp = "【中央図書館】は九時に開く①"
        resp = dict(RESP)
        resp[jp] = ["A Biblioteca Central abre às 9h, viu", "A 【Biblioteca Central】 abre às nove①"]
        r = self.rodar(Simulado(respostas=resp), filtro={"TESTE_0002A|21"})
        # 1ª resposta: ① final reposto + 【】 reposto pelo glossário → já é aceita
        self.assertEqual(r.traduzidas, 1)

    def test_falha_transitoria_e_permanente(self):
        resp = dict(RESP)
        jp_falha = "誰かが窓を開けたままにしていた。"
        prov = Simulado(respostas=resp, falhar={jp_falha}, falhar_vezes=2)
        r = self.rodar(prov)
        self.assertEqual((r.traduzidas, r.pendentes), (10, 1))
        reg = processador.Checkpoint(str(self.saida) + ".checkpoint.jsonl").registros["TESTE_0001A|13"]
        self.assertEqual(reg["status"], "pendente")
        self.assertFalse(reg["transitoria"])
        self.assertEqual(Planilha.ler(self.saida).valor(3, "pt"), "")
        erros = [json.loads(x) for x in Path(str(self.saida) + ".erros.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual(sum(e["tipo"] == "provedor" for e in erros), 3)   # 2 transitórias + 1 permanente
        # nova execução não repete a pendência permanente, a menos que pedido
        prov2 = Simulado(respostas=resp)
        self.assertEqual(self.rodar(prov2).processadas, 0)
        self.assertEqual(self.rodar(prov2, repetir_pendentes=True).traduzidas, 1)

    def test_provedor_fora_do_ar_continua_pendente_transitorio(self):
        prov = Simulado(respostas={}, falhar_vezes=10 ** 6)
        r = self.rodar(prov, limite=2)
        self.assertEqual(r.pendentes, 2)
        ck = processador.Checkpoint(str(self.saida) + ".checkpoint.jsonl")
        self.assertTrue(all(x["transitoria"] for x in ck.registros.values()))
        # quando volta, as transitórias são tentadas de novo automaticamente
        self.assertEqual(self.rodar(Simulado(respostas=dict(RESP))).traduzidas, 11)

    def test_interrupcao_e_retomada(self):
        prov = Simulado(respostas=dict(RESP), interromper_apos=4)
        r = self.rodar(prov)
        self.assertTrue(r.interrompido)
        self.assertEqual(r.traduzidas, 4)
        sai = Planilha.ler(self.saida)
        self.assertEqual(sum(bool(sai.valor(i, "pt")) for i in range(len(sai.linhas))), 5)  # 4 + 1 preexistente
        prov2 = Simulado(respostas=dict(RESP))
        r2 = self.rodar(prov2)
        self.assertEqual((r2.processadas, r2.traduzidas), (7, 7))
        self.assertEqual(prov2.chamadas, 7)                     # não retraduz as 4 concluídas
        prov3 = Simulado(respostas=dict(RESP))
        self.assertEqual(self.rodar(prov3).processadas, 0)      # idempotente
        self.assertEqual(prov3.chamadas, 0)
        antes = self.saida.read_bytes()
        self.rodar(prov3)
        self.assertEqual(self.saida.read_bytes(), antes)
        self.assertEqual(self.rodar(Simulado(respostas=dict(RESP)), refazer=True).processadas, 11)

    def test_checkpoint_com_linha_truncada(self):
        self.rodar(Simulado(respostas=dict(RESP)), limite=3)
        ck = Path(str(self.saida) + ".checkpoint.jsonl")
        with open(ck, "a", encoding="utf-8") as f:
            f.write('{"chave": "TESTE_0002A|22", "status": "tradu')       # gravação interrompida
        r = self.rodar(Simulado(respostas=dict(RESP)))
        self.assertEqual(r.traduzidas, 8)
        self.assertEqual(processador.Checkpoint(ck).descartadas, 1)
        self.assertEqual(len(processador.Checkpoint(ck).registros), 11)

    def test_jp_alterado_invalida_registro(self):
        self.rodar(Simulado(respostas=dict(RESP)))
        p = Planilha.ler(self.entrada)
        p.definir(0, "jp", "今日は少し疲れた。")
        p.salvar(self.entrada, backups=0)
        self.bytes_entrada = self.entrada.read_bytes()
        resp = dict(RESP)
        resp["今日は少し疲れた。"] = "Hoje estou um pouco cansada."
        prov = Simulado(respostas=resp)
        r = self.rodar(prov)
        self.assertEqual((r.processadas, prov.chamadas), (1, 1))
        self.assertEqual(Planilha.ler(self.saida).valor(0, "pt"), "Hoje estou um pouco cansada.")

    def test_protecoes(self):
        with self.assertRaises(ValueError):
            processador.processar(self.entrada, self.entrada, self.perfil, Simulado(respostas=RESP))
        dup = self.dir / "dup.tsv"
        txt = SINT.read_text(encoding="utf-8")
        dup.write_text(txt + txt.splitlines()[1] + "\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            processador.processar(dup, self.dir / "d.tsv", self.perfil, Simulado(respostas=RESP))
        with processador.Trava(Path(str(self.saida) + ".lock")):
            with self.assertRaises(RuntimeError):
                self.rodar(Simulado(respostas=RESP))

    def test_validador_detecta_adulteracao(self):
        self.rodar(Simulado(respostas=dict(RESP)))
        ent, sai = Planilha.ler(self.entrada), Planilha.ler(self.saida)
        regs = processador.Checkpoint(str(self.saida) + ".checkpoint.jsonl").registros
        casos = []
        s1 = sai.copia(); s1.definir(0, "jp", "x"); casos.append(s1)                        # JP alterado
        s2 = sai.copia(); s2.linhas[0], s2.linhas[1] = s2.linhas[1], s2.linhas[0]; casos.append(s2)  # ordem trocada
        s3 = sai.copia(); s3.definir(8, "pt", "Valeu."); casos.append(s3)                    # PT antigo sobrescrito
        s4 = sai.copia(); s4.definir(4, "pt", "Nossa! Delicioso♪"); casos.append(s4)          # código perdido
        s5 = sai.copia(); s5.linhas.pop(); casos.append(s5)                                  # linha a menos
        s6 = sai.copia(); s6.definir(5, "en", "x"); casos.append(s6)                         # referência alterada
        s7 = sai.copia(); s7.definir(6, "pt", "Inventado."); casos.append(s7)                # PT sem checkpoint
        for s in casos:
            self.assertTrue(validador.comparar(ent, s, self.perfil, regs)["erros"])
        self.assertFalse(validador.comparar(ent, sai, self.perfil, regs)["erros"])


class TestCLIeMCP(Base):
    def test_cli_simulado_exige_permissao(self):
        cmd = [sys.executable, str(AQUI.parent / "tradutor.py"), "traduzir", str(self.entrada), "--saida",
               str(self.saida), "--provedor", "simulado"]
        p = subprocess.run(cmd, capture_output=True, text=True)
        self.assertNotEqual(p.returncode, 0)
        self.assertFalse(self.saida.exists())

    def test_mcp_protocolo(self):
        self.rodar(Simulado(respostas=dict(RESP)), limite=2)
        env = dict(os.environ, TRADUTOR_RAIZ=str(self.dir))
        msgs = [{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18"}},
                {"jsonrpc": "2.0", "method": "notifications/initialized"},
                {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
                {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "progresso",
                                                                                "arguments": {"saida": "out/saida.tsv"}}},
                {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "validar",
                                                                                "arguments": {"saida": "out/saida.tsv"}}},
                {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "progresso",
                                                                                "arguments": {"saida": "/etc/passwd"}}}]
        p = subprocess.run([sys.executable, str(AQUI.parent / "tc" / "mcp_servidor.py")], env=env, text=True,
                           input="\n".join(json.dumps(m) for m in msgs) + "\n", capture_output=True, timeout=60)
        resp = {r["id"]: r for r in map(json.loads, p.stdout.splitlines())}
        self.assertEqual(set(resp), {1, 2, 3, 4, 5})
        self.assertEqual(resp[1]["result"]["serverInfo"]["name"], "tradutor-contextual")
        nomes = {t["name"] for t in resp[2]["result"]["tools"]}
        self.assertTrue({"estado", "iniciar_lote", "progresso", "resultados", "validar", "caminhos", "parar"} <= nomes)
        self.assertIn("traduzidas pelo programa 2", resp[3]["result"]["content"][0]["text"])
        self.assertIn("erros 0", resp[4]["result"]["content"][0]["text"])
        self.assertTrue(resp[5]["result"]["isError"])


if __name__ == "__main__":
    unittest.main()


# ---------------------------------------------------------------------------------------------- fase 2
from tc import verificador  # noqa: E402


class TestFase2Dados(unittest.TestCase):
    def test_referencia_ausente_e_limpeza(self):
        self.assertIsNone(ctxmod.ref("NÃO DISPONÍVEL"))
        self.assertIsNone(ctxmod.ref("NÃO DETERMINADO"))
        self.assertEqual(ctxmod.ref_v1("NÃO DISPONÍVEL"), "NÃO DISPONÍVEL")      # v1 preserva o comportamento antigo
        self.assertEqual(prompt._limpar_ref("Kuroneko「When have you been＿quiet?」"), "When have you been quiet?")
        self.assertEqual(ctxmod.nota_limpa("NÃO DETERMINADO; título: X; resumo: cena ainda não lida (NÃO DETERMINADO)"),
                         "título: X")

    def test_vizinhos_da_coluna_sem_pt(self):
        v = ctxmod.vizinhos_coluna("@12 京介: おい → Ei ‖ @13 narracao: 雨だ → Chove")
        self.assertEqual([(x["idx"], x["falante"], x["jp"], x["pt"]) for x in v],
                         [("12", "京介", "おい", None), ("13", "(narração)", "雨だ", None)])

    def test_rubi_furigana_vs_glosa(self):
        self.assertEqual(cod.para_modelo("《稀人：まれびと》よ"), "稀人よ")                       # furigana: só a base
        self.assertEqual(cod.para_modelo("《運命の記述：デスティニー・レコード》"), "運命の記述（デスティニー・レコード）")
        self.assertEqual(cod.para_modelo("電波《に蝕ま：　むしば　》れ"), "電波に蝕まれ")              # rubi deslocado
        self.assertEqual(cod.para_modelo("《稀人：まれびと》", simplificar_rubi=False), "稀人（まれびと）")

    def test_segmentos_de_bloco(self):
        self.assertEqual(cod.segmentos("｛120：全然大丈夫じゃないって！｝＿俺は殺されかけたんだぞ！"),
                         [("120", "全然大丈夫じゃないって！"), (None, "＿俺は殺されかけたんだぞ！")])
        self.assertEqual(cod.segmentos("だ、大丈夫だって！　｛70：……たぶん｝"),
                         [(None, "だ、大丈夫だって！　"), ("70", "……たぶん")])
        self.assertIsNone(cod.segmentos("あーあ、｛125：期間限定｝とはいえ、羨ましい"))   # meio de frase: fica com tags
        self.assertIsNone(cod.segmentos("ヤバイ｛110：ヤバイ｝"))
        self.assertIsNone(cod.segmentos("｛150：最後だけ違う！！｝"))                      # fala inteira: outro caminho
        self.assertTrue(cod.so_pontuacao("　＿"))
        self.assertEqual(cod.pontuacao_pt("！？！？"), "!?!?")

    def test_receitas_controlam_o_que_e_enviado(self):
        p = Planilha.ler(SINT)
        u = {x.chave: x for x in ctxmod.preparar(p, perfis.detectar(p.cabecalho), glossario())}["TESTE_0003A|30"]
        _, c_jp = prompt.montar(u, "translategemma", receita="jp")
        self.assertEqual(c_jp, ["jp"])
        m, c = prompt.montar(u, "translategemma", receita="pers_glos")
        self.assertTrue({"falante", "ouvinte", "glossario"} <= set(c))
        self.assertNotIn("en", c)
        self.assertNotIn("Senpai, what time", m[0]["content"])
        m, c = prompt.montar(u, "translategemma", receita="completo")
        t = m[0]["content"]
        self.assertIn("en", c)
        self.assertLess(t.index("Mandatory terminology"), t.index("English: Senpai"))   # EN/ES depois do resto
        self.assertTrue(t.rstrip().endswith("先輩、明日の練習は何時からですか？"))
        with self.assertRaises(ValueError):
            prompt.montar(u, receita="inexistente")

    def test_estilo_por_apelido(self):
        g = ctxmod.Glossario()
        g.estilos = {"Kirino": "ríspida"}
        g.apelidos = {"Kiririn": "Kirino"}
        self.assertEqual(g.estilo_de("Kiririn"), "ríspida")
        self.assertIsNone(g.estilo_de("Outro"))


class TestVerificador(unittest.TestCase):
    def test_sinais(self):
        H = verificador.heuristicas
        self.assertTrue(any("pergunta" in s for s in H("あなたがいつ黙ったの？", "Você nunca ficou quieta.")))
        self.assertFalse(any("pergunta" in s for s in H("あなたがいつ黙ったの？", "Quando você ficou quieta?")))
        self.assertTrue(any("negação" in s for s in H("全然大丈夫じゃないって！", "Está tudo bem!")))
        self.assertFalse(any("negação" in s for s in H("全然大丈夫じゃないって！", "Não está nada bem!")))
        self.assertFalse(any("negação" in s for s in H("早く行かないと", "Tenho que ir logo")))       # ないと = obrigação
        self.assertFalse(any("negação" in s for s in H("可愛いじゃん", "Que fofo, né")))
        self.assertTrue(any("registro" in s for s in H("細かいこと気にすんなっつーの♪", "Não precisa se preocupar com detalhes♪")))
        self.assertFalse(any("registro" in s for s in H("細かいこと気にすんなっつーの♪", "Não liga pra detalhe, tá?♪")))


class TestFase2Processamento(Base):
    def test_blocos_segmentados_e_sinais_separados(self):
        txt = SINT.read_text(encoding="utf-8").splitlines()
        nova = ["TESTE_0004A", "40", "｛120：全然大丈夫じゃないって！｝＿俺は殺されかけたんだぞ！", "", "",
                "Tarou (MASCULINO) — fala", "Hanako (FEMININO)", "teste: bloco alinhado à frase", "｛120：", "",
                "PENDENTE DE TRADUÇÃO EXTERNA", ""]
        self.entrada.write_text("\n".join(txt + ["\t".join(nova)]) + "\n", encoding="utf-8")
        self.bytes_entrada = self.entrada.read_bytes()
        resp = dict(RESP)
        resp["全然大丈夫じゃないって！"] = "Está tudo bem!"            # negação perdida (sinal linguístico)
        resp["俺は殺されかけたんだぞ！"] = "Quase me mataram!"
        prov = Simulado(respostas=resp)
        r = self.rodar(prov, filtro={"TESTE_0004A|40"})
        self.assertEqual(r.traduzidas, 1)
        reg = processador.Checkpoint(str(self.saida) + ".checkpoint.jsonl").registros["TESTE_0004A|40"]
        self.assertEqual(reg["pt"], "｛120：Está tudo bem!｝ Quase me mataram!")
        self.assertEqual(prov.chamadas, 2)                       # um pedido por segmento
        self.assertTrue(any("only a FRAGMENT of this line" in m[1]["content"] for m, _ in prov.pedidos))
        self.assertTrue(any("Translate ONLY the fragment" in m[0]["content"] for m, _ in prov.pedidos))
        self.assertTrue(any("negação" in s for s in reg["verificacao"]))
        self.assertFalse(any("negação" in a for a in reg["avisos"]))   # estrutura e sentido em listas separadas
        obs = Planilha.ler(self.saida).valor(12, "observacoes")
        self.assertIn("VERIFICAR SENTIDO", obs)
        rel = json.loads(Path(str(self.saida) + ".relatorio.json").read_text())
        self.assertEqual(rel["com_sinal_linguistico"], 1)

    def test_segmento_que_repete_outro_vira_pendente(self):
        txt = SINT.read_text(encoding="utf-8").splitlines()
        nova = ["TESTE_0004A", "41", "だ、大丈夫だって！　｛70：……たぶん｝", "", "", "Hanako (FEMININO) — fala",
                "Tarou (MASCULINO)", "", "｛70：", "", "PENDENTE DE TRADUÇÃO EXTERNA", ""]
        self.entrada.write_text("\n".join(txt + ["\t".join(nova)]) + "\n", encoding="utf-8")
        self.bytes_entrada = self.entrada.read_bytes()
        resp = dict(RESP)
        resp["だ、大丈夫だって！　"] = "Já disse que tá tudo bem! ...Provavelmente."    # traduziu a linha inteira
        resp["……たぶん"] = "...Provavelmente."
        r = self.rodar(Simulado(respostas=resp), filtro={"TESTE_0004A|41"})
        self.assertEqual(r.pendentes, 1)
        reg = processador.Checkpoint(str(self.saida) + ".checkpoint.jsonl").registros["TESTE_0004A|41"]
        self.assertIn("repete a tradução", reg["motivo"])
        self.assertEqual(Planilha.ler(self.saida).valor(12, "pt"), "")

    def test_blocos_modo_tags(self):
        jp = "｛150：すごい｝！＿このケーキ、本当に｛120：美味しい｝ね♪"
        prov = Simulado(respostas=dict(RESP))
        r = self.rodar(prov, filtro={"TESTE_0002A|20"}, blocos="tags")
        self.assertEqual((r.traduzidas, prov.chamadas), (1, 1))
        self.assertIn("<f150>", prov.pedidos[0][0][1]["content"])
        self.assertIn(cod.para_modelo(jp), prov.pedidos[0][0][1]["content"])


class TestGlossarioNormalizado(unittest.TestCase):
    def test_anotacoes(self):
        N = ctxmod.normalizar_termo
        self.assertEqual(N("俺の妹がこんなに可愛いわけがない (título da série)", "**Não tem como** **[provisório]**"),
                         [("俺の妹がこんなに可愛いわけがない", "Não tem como", "título da série; provisório")])
        self.assertEqual(N("後輩 / 先輩", "caloura/calouro / veterano(a)"),
                         [("後輩", "caloura/calouro", ""), ("先輩", "veterano(a)", "")])
        self.assertEqual(N("兄貴 como **tratamento**", "Aniki")[0][:2], ("兄貴", "Aniki"))
        self.assertEqual(N("Ordem dos nomes", "japonesa"), [])
        self.assertEqual(N("BKIR_0125A @334 / 0160E", "x"), [])

    def test_variavel_e_segundo_sentido(self):
        g = ctxmod.Glossario()
        for jp, pt in (("俺の妹が〜わけがない", "Não tem como minha irmã…"), ("兄貴", "Aniki"), ("兄貴", "irmão")):
            for a, b, n in ctxmod.normalizar_termo(jp, pt):
                g._acrescentar(a, b, n, "", "t", "")
        self.assertEqual([t.jp for t in g.ocorrencias("俺の妹がそんなに強いわけがない")], ["俺の妹が〜わけがない"])
        self.assertEqual(g.termos["兄貴"].pt, "Aniki")
        self.assertIn("outro sentido: irmão", g.termos["兄貴"].nota)

    def test_glossario_real_somente_leitura(self):
        arq = AQUI.parents[2] / "traducao" / "disco2" / "humana" / "glossario_consolidado.tsv"
        if not arq.exists():
            self.skipTest("glossário do projeto ausente")
        antes = arq.read_bytes()
        g = ctxmod.Glossario()
        g.carregar_tsv(arq)
        self.assertGreater(len(g.termos), 250)
        self.assertEqual(arq.read_bytes(), antes)


# ---------------------------------------------------------------------------------------------- fase 3
from tc import revisao  # noqa: E402
from tc.provedores import SimuladoConversa  # noqa: E402


def _rev(pt_final, problemas=(), refazer=False):
    return json.dumps({"problemas": [dict(zip(("tipo", "trecho_jp", "trecho_pt", "correcao"), p)) for p in problemas],
                       "refazer": refazer, "pt_final": pt_final}, ensure_ascii=False)


EN_10 = "I'm really tired today... I want to go home soon."


class TestEstrategiaEnPt(Base):
    def rodar_etapas(self, trad, rev, **kw):
        opc = processador.Opcoes(**{"tamanho_lote": 3, "estrategia": "en_pt_revisao_jp", "lote_etapas": 4, **kw})
        return processador.processar(self.entrada, self.saida, self.perfil, trad, glossario(), opc, revisor=rev)

    def reg(self, chave):
        return processador.Checkpoint(str(self.saida) + ".checkpoint.jsonl").registros[chave]

    def test_revisao_corrige_erro_herdado_do_en(self):
        trad = SimuladoConversa(rascunhos={EN_10: "Hoje estou muito cansado... Quero ir pra casa logo."})
        rev = SimuladoConversa(revisoes={"今日は本当に疲れた……。早く家に帰りたい。": _rev(
            "Hoje estou muito cansada... Quero ir pra casa logo.",
            [("concordância", "疲れた", "cansado", "cansada")])})
        r = self.rodar_etapas(trad, rev, filtro={"TESTE_0001A|10"})
        self.assertEqual(r.traduzidas, 1)
        g = self.reg("TESTE_0001A|10")
        self.assertEqual(g["pt"], "Hoje estou muito cansada... Quero ir pra casa logo.")
        self.assertEqual(g["etapas"]["rascunho"], "Hoje estou muito cansado... Quero ir pra casa logo.")
        self.assertEqual(g["etapas"]["base"], "en")
        self.assertTrue(g["etapas"]["revisao"]["mudou"])
        self.assertEqual(len(g["etapas"]["revisao"]["problemas_validos"]), 1)
        # o rascunho recebeu o EN e o gênero; a revisão recebeu JP, rascunho, EN, ES e o gênero
        a = trad.conversas[0][0][0]["content"]
        self.assertIn("English (en) to Portuguese", a)
        self.assertIn("Hanako (female)", a)
        b = rev.conversas[0][0][1]["content"]
        self.assertIn("JAPANESE (authority): 今日は本当に疲れた", b)
        self.assertIn("Portuguese DRAFT: Hoje estou muito cansado", b)
        self.assertIn("Spanish version (made from the English, may be wrong): Hoy estoy", b)
        self.assertIsNotNone(rev.conversas[0][1])                      # saída estruturada (JSON)

    def test_mudanca_sem_justificativa_verificavel_e_descartada(self):
        trad = SimuladoConversa(rascunhos={EN_10: "Hoje estou cansada. Quero ir pra casa."})
        rev = SimuladoConversa(revisoes={"今日は本当に疲れた……。早く家に帰りたい。": _rev(
            "Hoje estou exausta e com fome. Quero ir pra casa.",
            [("acréscimo", "お腹すいた", "cansada", "inventado")])})       # trecho_jp não existe no JP
        self.rodar_etapas(trad, rev, filtro={"TESTE_0001A|10"})
        g = self.reg("TESTE_0001A|10")
        self.assertEqual(g["pt"], "Hoje estou cansada. Quero ir pra casa.")
        self.assertEqual(len(g["etapas"]["revisao"]["problemas_invalidos"]), 1)
        self.assertFalse(g["etapas"]["revisao"]["mudou"])                  # o texto reescrito pelo revisor é ignorado

    def test_revisao_mantem_rascunho_correto(self):
        trad = SimuladoConversa(rascunhos={EN_10: "Hoje eu tô cansada... Quero ir logo pra casa."})
        rev = SimuladoConversa(revisoes={"今日は本当に疲れた……。早く家に帰りたい。": _rev(
            "Hoje eu tô cansada... Quero ir logo pra casa.")})
        self.rodar_etapas(trad, rev, filtro={"TESTE_0001A|10"})
        g = self.reg("TESTE_0001A|10")
        self.assertFalse(g["etapas"]["revisao"]["mudou"])
        self.assertEqual(g["pt"], "Hoje eu tô cansada... Quero ir logo pra casa.")

    def test_sem_en_usa_fallback_jp_e_sem_es_e_declarado(self):
        jp = "駅前の新しいパン屋に行ったんだけど、すごく混んでいて、結局三十分も並んだんだ。でも、クロワッサンが焼きたてで、待った甲斐があったよ。今度は一緒に行こう。"
        trad = SimuladoConversa(respostas={jp: RESP[jp]})
        rev = SimuladoConversa(revisoes={jp: _rev(RESP[jp])})
        r = self.rodar_etapas(trad, rev, filtro={"TESTE_0002A|22"})
        self.assertEqual(r.traduzidas, 1)
        g = self.reg("TESTE_0002A|22")
        self.assertEqual(g["etapas"]["base"], "jp")
        self.assertEqual(trad.conversas, [])                            # não houve rascunho EN
        b = rev.conversas[0][0][1]["content"]
        self.assertIn("English version: not available", b)
        self.assertIn("Spanish version: not available", b)

    def test_en_nao_disponivel_nao_vira_referencia(self):
        p = Planilha.ler(SINT)
        p.definir(0, "en", "NÃO DISPONÍVEL")
        u = ctxmod.preparar(p, perfis.detectar(p.cabecalho), glossario())[0]
        self.assertIsNone(revisao.montar_rascunho(u))

    def test_genero_desconhecido_e_termos_no_pedido(self):
        p = Planilha.ler(SINT)
        uns = {u.chave: u for u in ctxmod.preparar(p, perfis.detectar(p.cabecalho), glossario())}
        msgs, _ = revisao.montar_revisao(uns["TESTE_0001A|13"], "Alguém deixou a janela aberta.")
        self.assertIn("NOT DETERMINED", msgs[1]["content"])
        self.assertIn('never "o(a)"', msgs[0]["content"])
        msgs, campos = revisao.montar_revisao(uns["TESTE_0003A|30"], "Senpai, que horas é o treino amanhã?")
        self.assertIn("先輩 → senpai", msgs[1]["content"])
        self.assertIn("glossario", campos)

    def test_codigos_postos_pela_revisao_e_segunda_tentativa(self):
        jp = "｛150：すごい｝！＿このケーキ、本当に｛120：美味しい｝ね♪"
        fm = cod.para_modelo(jp)
        trad = SimuladoConversa(rascunhos={"Wow! This cake is really delicious♪": "Nossa! Este bolo está delicioso♪"})
        rev = SimuladoConversa(revisoes={fm: [
            _rev("Nossa! Este bolo está delicioso♪"),                                   # sem as tags: rejeitado
            _rev("<f150>Nossa</f150>! Este bolo está <f120>delicioso</f120>♪")]})
        r = self.rodar_etapas(trad, rev, filtro={"TESTE_0002A|20"})
        self.assertEqual(r.traduzidas, 1)
        self.assertEqual(self.reg("TESTE_0002A|20")["pt"], "｛150：Nossa｝! Este bolo está ｛120：delicioso｝♪")
        self.assertIn("rejected because", rev.conversas[1][0][-1]["content"])
        self.assertIn("2 tag(s)", rev.conversas[0][0][0]["content"])

    def test_codigos_perdidos_ficam_pendentes(self):
        jp = "｛150：すごい｝！＿このケーキ、本当に｛120：美味しい｝ね♪"
        trad = SimuladoConversa(rascunhos={"Wow! This cake is really delicious♪": "Nossa! Que delícia♪"})
        rev = SimuladoConversa(revisoes={cod.para_modelo(jp): _rev("Nossa! Que delícia♪")})
        r = self.rodar_etapas(trad, rev, filtro={"TESTE_0002A|20"})
        self.assertEqual(r.pendentes, 1)
        self.assertEqual(Planilha.ler(self.saida).linhas[4], Planilha.ler(self.entrada).linhas[4])

    def test_falha_no_rascunho_e_na_revisao(self):
        trad = SimuladoConversa(rascunhos={}, falhar_conversa={EN_10})
        rev = SimuladoConversa(revisoes={})
        r = self.rodar_etapas(trad, rev, filtro={"TESTE_0001A|10", "TESTE_0001A|11"})
        self.assertEqual(r.pendentes, 2)
        self.assertIn("rascunho", self.reg("TESTE_0001A|10")["motivo"])
        trad2 = SimuladoConversa(rascunhos={"I'm tired too. But I have to finish my homework first.": "Eu também tô cansado."})
        rev2 = SimuladoConversa(revisoes={}, falhar_conversa={"俺も疲れたよ。でも、先に宿題を終わらせないと。"})
        r = self.rodar_etapas(trad2, rev2, filtro={"TESTE_0001A|11"}, repetir_pendentes=True)
        self.assertEqual(r.pendentes, 1)
        self.assertIn("revisão", self.reg("TESTE_0001A|11")["motivo"])
        self.assertEqual(Planilha.ler(self.saida).valor(1, "pt"), "")

    def test_retomada_entre_etapas_nao_refaz_rascunhos(self):
        ras = {EN_10: "Hoje tô cansada... Quero ir pra casa logo.",
               "I'm tired too. But I have to finish my homework first.": "Eu também tô cansado. Mas preciso terminar a lição primeiro."}
        revs = {"今日は本当に疲れた……。早く家に帰りたい。": _rev(ras[EN_10]),
                "俺も疲れたよ。でも、先に宿題を終わらせないと。": _rev(ras["I'm tired too. But I have to finish my homework first."])}
        trad = SimuladoConversa(rascunhos=dict(ras))
        rev = SimuladoConversa(revisoes=dict(revs), interromper_apos=1)   # cai na 2ª revisão
        f = {"TESTE_0001A|10", "TESTE_0001A|11"}
        r = self.rodar_etapas(trad, rev, filtro=f)
        self.assertTrue(r.interrompido)
        self.assertEqual(len(trad.conversas), 2)                           # os 2 rascunhos foram feitos
        trad2 = SimuladoConversa(rascunhos=dict(ras))
        r2 = self.rodar_etapas(trad2, SimuladoConversa(revisoes=dict(revs)), filtro=f)
        self.assertEqual(trad2.conversas, [])                              # retomou sem refazer rascunhos
        self.assertEqual(r2.traduzidas, 1)
        sai, ent = Planilha.ler(self.saida), Planilha.ler(self.entrada)
        self.assertEqual(validador.comparar(ent, sai, self.perfil,
                                            processador.Checkpoint(str(self.saida) + ".checkpoint.jsonl").registros)["erros"], [])

    def test_resultado_semanticamente_suspeito_e_sinalizado(self):
        jp = "全然大丈夫じゃないって！"
        txt = SINT.read_text(encoding="utf-8").splitlines()
        nova = ["TESTE_0005A", "50", jp, "It's not okay at all!", "", "Tarou (MASCULINO) — fala", "Hanako (FEMININO)",
                "", "", "", "PENDENTE DE TRADUÇÃO EXTERNA", ""]
        self.entrada.write_text("\n".join(txt + ["\t".join(nova)]) + "\n", encoding="utf-8")
        self.bytes_entrada = self.entrada.read_bytes()
        trad = SimuladoConversa(rascunhos={"It's not okay at all!": "Está tudo bem!"})
        rev = SimuladoConversa(revisoes={jp: _rev("Está tudo bem!")})
        self.rodar_etapas(trad, rev, filtro={"TESTE_0005A|50"})
        self.assertTrue(any("negação" in s for s in self.reg("TESTE_0005A|50")["verificacao"]))

    def test_modo_condicional_pula_revisao_sem_sinal(self):
        trad = SimuladoConversa(rascunhos={EN_10: "Hoje tô cansada... Quero ir pra casa logo."})
        rev = SimuladoConversa(revisoes={})
        r = self.rodar_etapas(trad, rev, filtro={"TESTE_0001A|10"}, revisao="condicional")
        self.assertEqual(r.traduzidas, 1)
        self.assertEqual(rev.conversas, [])
        self.assertIn("NÃO REVISADO", " ".join(self.reg("TESTE_0001A|10")["verificacao"]))

    def test_exige_revisor(self):
        with self.assertRaises(ValueError):
            self.rodar_etapas(SimuladoConversa(), None)

    def test_interpretar(self):
        p = Planilha.ler(SINT)
        u = ctxmod.preparar(p, perfis.detectar(p.cabecalho), glossario())[0]
        it = revisao.interpretar(u, "Hoje estou cansado.", _rev("Hoje estou cansada.", [("x", "疲れた", "cansado", "cansada")]))
        self.assertTrue(it["aceita_mudanca"])
        self.assertEqual(it["pt_final"], "Hoje estou cansada.")
        # reescrita inteira: a correção longa é recusada e fica o rascunho
        it = revisao.interpretar(u, "Hoje estou cansado.", _rev("Pessoas, hoje há cansaço em mim.", [
            ("estilo", "疲れた", "Hoje estou cansado.", "Pessoas, hoje há um cansaço enorme dentro de mim, sabe, de verdade.")]))
        self.assertFalse(it["aceita_mudanca"])
        self.assertIn("longa", it["problemas_invalidos"][0]["falha"])
        # troca de gênero de 3ª pessoa é recusada e vira sinal
        it = revisao.interpretar(u, "Ela é uma garota difícil.", _rev("Ele é um cara difícil.", [("gênero", "疲れた", "Ela é uma garota", "Ele é um cara")]))
        self.assertFalse(it["aceita_mudanca"])
        self.assertTrue(it["sinais"])
        self.assertEqual(revisao._troca_genero("ela", "ele"), (True, True))
        self.assertEqual(revisao._troca_genero("cansado", "cansada"), (True, False))
        # o trecho só casa como palavra inteira ('ele' não troca dentro de 'dele')
        it = revisao.interpretar(u, "Ele foi ao quarto dele.", _rev("", [("pronome", "疲れた", "ele", "você")]))
        self.assertFalse(it["aceita_mudanca"])
        it = revisao.interpretar(u, "Ela foi ao quarto dele.", _rev("", [("pronome", "疲れた", "Ela", "Você")]))
        self.assertEqual(it["pt_final"], "Você foi ao quarto dele.")
        # honorífico removido e "registro" que não deixa mais coloquial são recusados
        it = revisao.interpretar(u, "Oi, Hanako-shi!", _rev("Oi, Hanako-san!", [("termo", "疲れた", "Hanako-shi", "Hanako-san")]))
        self.assertFalse(it["aceita_mudanca"])
        it = revisao.interpretar(u, "Hoje estou cansada.", _rev("Hoje eu estou cansada.", [("registro", "疲れた", "Hoje estou", "Hoje eu estou")]))
        self.assertFalse(it["aceita_mudanca"])
        it = revisao.interpretar(u, "Hoje estou cansado.", _rev(""))
        self.assertEqual(it["pt_final"], "Hoje estou cansado.")
        with self.assertRaises(ValueError):
            revisao.interpretar(u, "x", "não é json")
        # citação com pontuação/aspas diferentes (『』 × “”) ainda é verificável
        u2 = ctxmod.preparar(Planilha.de_texto("cena\tidx\tjp\ten\tes\tfalante\touvinte\tcontexto\tcodigos\tpt\testado\tobservacoes\n"
                                               "X\t1\t我が“《運命の記述：デスティニー・レコード》”の世界へ。\t\t\t\t\t\t\t\t\t\n"),
                             perfis.EMBUTIDOS["final_pendente"])[0]
        it = revisao.interpretar(u2, "ao nosso mundo", _rev("ao meu mundo", [("possessivo", "我が『運命の記述（デスティニー・レコード）』", "nosso", "meu")]))
        self.assertTrue(it["aceita_mudanca"])
