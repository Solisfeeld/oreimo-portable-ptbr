"""Máscara da palavra (camada das letras, 1×, antes de contorno/sombra/degradê) de uma proposta do pegou_v5 — diagnóstico."""
import sys
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/RETOMADA_CORRECOES_15NOV/scripts")
sys.path.insert(0, "/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV/scripts")
sys.path.insert(0, "/home/mike/Documentos/Oreimo/ferramentas")
import pegou_v5 as pv  # noqa: E402
import refazer_pegou as rp  # noqa: E402


def preparar_combinada():
    pv.GLIFOS_JP.clear(); pv.GLIFOS_JP.update(pv._jp_glifos())
    rp.glifo = pv.glifo_misto
    base = rp.ABRE_ORIG if hasattr(rp, "ABRE_ORIG") else rp.abre_fonte
    rp.ABRE_ORIG = base
    def abre(tam):
        f = base(tam)
        for c in pv.GLIFOS_JP: pv.glifo_misto(c, f)
        return pv.FonteMista(f)
    rp.abre_fonte = abre
    rp.FONTE_SEL = "nunito"


def mascara(k=5, disco=1, desce=2.0):
    import ornamentos as o
    est = o.estilo_get(k, None)
    cl, cf, info = rp.camada(est, 1.0, 24, 0.85, desce)
    return cl, est, info
