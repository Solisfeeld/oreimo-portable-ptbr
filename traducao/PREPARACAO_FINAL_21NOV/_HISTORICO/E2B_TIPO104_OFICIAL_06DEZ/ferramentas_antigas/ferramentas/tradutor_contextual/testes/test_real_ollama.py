"""Teste REAL de ponta a ponta com o Ollama local (mecanismo de tradução de verdade, dados sintéticos).

Pulado — com aviso explícito, nunca dado como aprovado — se o servidor ou o modelo não estiverem disponíveis.
  ferramentas/tradutor_contextual/ollama_local.sh iniciar
  TC_MODELO=translategemma:12b python3 -m unittest ferramentas/tradutor_contextual/testes/test_real_ollama.py -v
"""
from __future__ import annotations

import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))

from tc import perfis, processador, validador  # noqa: E402
from tc.planilha import Planilha  # noqa: E402
from tc.provedores import Ollama  # noqa: E402
from test_tradutor import SINT, glossario  # noqa: E402

MODELO = os.environ.get("TC_MODELO", "translategemma:12b")
PROV = Ollama(MODELO)
OK, MSG = PROV.disponivel()


@unittest.skipUnless(OK, f"PROVEDOR REAL INDISPONÍVEL — teste NÃO executado: {MSG}")
class TestOllamaReal(unittest.TestCase):
    def test_ponta_a_ponta(self):
        d = Path(tempfile.mkdtemp(prefix="tc_real_"))
        try:
            ent = d / "e.tsv"
            shutil.copy(SINT, ent)
            antes = ent.read_bytes()
            perf = perfis.obter(None, Planilha.ler(ent).cabecalho)
            chaves = {"TESTE_0001A|10", "TESTE_0001A|11", "TESTE_0002A|20", "TESTE_0002A|21", "TESTE_0002A|24"}
            r = processador.processar(ent, d / "s.tsv", perf, PROV, glossario(), processador.Opcoes(filtro=chaves))
            self.assertEqual(ent.read_bytes(), antes)
            self.assertEqual(r.processadas, 4)                 # |24 já tem PT: nem é enviado
            e, s = Planilha.ler(ent), Planilha.ler(d / "s.tsv")
            regs = processador.Checkpoint(d / "s.tsv.checkpoint.jsonl").registros
            self.assertEqual(validador.comparar(e, s, perf, regs)["erros"], [])
            print(f"\n[REAL {MODELO}]")
            for k in sorted(chaves - {"TESTE_0002A|24"}):
                x = regs[k]
                print(f"  {k} {x['status']}: {x.get('pt') or x.get('motivo')} ({(x.get('meta') or {}).get('segundos')}s)")
                if x["status"] == "traduzida":
                    self.assertTrue(x["pt"].strip())
                    self.assertFalse(validador.RX_JA.search(x["pt"]))
                    self.assertIn("jp", x["campos_enviados"])
                    self.assertIn("falante", x["campos_enviados"])
            # as duas falas simples têm de sair traduzidas (as com códigos podem ficar pendentes, nunca erradas)
            self.assertEqual(regs["TESTE_0001A|10"]["status"], "traduzida")
            self.assertEqual(regs["TESTE_0001A|11"]["status"], "traduzida")
            self.assertEqual(s.linhas[8], e.linhas[8])
        finally:
            shutil.rmtree(d)


REV = Ollama("qwen3:8b", think=False, max_tokens=900)
OK_REV, MSG_REV = (REV.disponivel() if OK else (False, MSG))


@unittest.skipUnless(OK and OK_REV, f"PROVEDOR/REVISOR REAL INDISPONÍVEL — teste NÃO executado: {MSG_REV}")
class TestEnPtRevisaoReal(unittest.TestCase):
    """Estratégia en_pt_revisao_jp com os modelos reais: confere o funcionamento das etapas (não a qualidade)."""

    def test_etapas_reais(self):
        d = Path(tempfile.mkdtemp(prefix="tc_real_enpt_"))
        try:
            ent = d / "e.tsv"
            shutil.copy(SINT, ent)
            perf = perfis.obter(None, Planilha.ler(ent).cabecalho)
            chaves = {"TESTE_0001A|10", "TESTE_0002A|21", "TESTE_0002A|22"}   # EN, códigos, sem EN (fallback)
            opc = processador.Opcoes(filtro=chaves, estrategia="en_pt_revisao_jp")
            r = processador.processar(ent, d / "s.tsv", perf, PROV, glossario(), opc, revisor=REV)
            self.assertEqual(r.processadas, 3)
            regs = processador.Checkpoint(d / "s.tsv.checkpoint.jsonl").registros
            e, s = Planilha.ler(ent), Planilha.ler(d / "s.tsv")
            self.assertEqual(validador.comparar(e, s, perf, regs)["erros"], [])
            print("\n[REAL en_pt_revisao_jp]")
            for k in sorted(chaves):
                x = regs[k]
                et = x.get("etapas") or {}
                print(f"  {k} {x['status']} base={et.get('base')} rascunho={et.get('rascunho')!r} final={x.get('pt')!r} "
                      f"mudou={(et.get('revisao') or {}).get('mudou')}")
                if x["status"] == "traduzida":
                    self.assertFalse(validador.RX_JA.search(x["pt"]))
            self.assertEqual((regs["TESTE_0002A|22"].get("etapas") or {}).get("base"), "jp")
        finally:
            shutil.rmtree(d)


if __name__ == "__main__":
    unittest.main()
