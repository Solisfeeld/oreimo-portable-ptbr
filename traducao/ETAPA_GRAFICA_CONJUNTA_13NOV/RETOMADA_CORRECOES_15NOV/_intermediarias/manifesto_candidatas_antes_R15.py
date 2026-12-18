#!/usr/bin/env python3
"""Etapa gráfica (consolidação): MANIFESTO_CANDIDATAS.tsv — uma linha por recurso com a candidata ATUAL desta etapa
(cópia isolada), o grupo, o tratamento, as alternativas guardadas e o que foi visto no PPSSPP. Só lista arquivos
que existem; não copia nem integra nada.
"""
import csv
import glob
from pathlib import Path

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
R = "RECURSOS_CORRIGIDOS/imagens"
AG = "CANDIDATA PROVISÓRIA — aguarda a avaliação geral do Mike"
L = []


def add(disco, recurso, grupo, arq, trat, alt="", pps="não testado", obs=""):
    assert (E / arq).exists(), arq
    L.append([disco, recurso, grupo, arq, trat, alt, pps, obs, AG])


# G01 fonte (v1 = agudo deslocado 2 px; a de 3 px fica como alternativa)
add("1 e 2", "FONTE.PGF (glifo Á)", "A. fonte", "RECURSOS_CORRIGIDOS/fonte/FONTE_A_agudo_v1_desl2.pgf", "acento agudo do Á deslocado 2 px (só esse glifo)",
    alt="FONTE_A_agudo_v1_desl3.pgf (3 px)", pps="visto (F2/F3: cabeçalho Álbum nos dois discos; diálogo no Disco 2)")
# avisos e balão página
add("1", "CG200A.gim", "B. aviso de ficção", f"{R}/d1_CG200A_v1.png", "marca-d'água do logotipo restaurada", pps="não exibido nos percursos (inconclusivo)")
add("2", "CG300A.gim", "B. aviso de ficção", f"{R}/d2_CG300A_v1.png", "marca-d'água do logotipo restaurada", pps="não exibido nos percursos (inconclusivo)")
for d in ("1", "2"):
    add(d, "sg_page.gim / sg_page.gim.gz", "C. interface", f"{R}/d1d2_sg_page_v1.png", "balão 'página' corrigido", pps="não exibido nos percursos (inconclusivo)")
# carimbos
for k in range(1, 8):
    for d in ("1", "2"):
        add(d, f"s2_t00{k}.gim", "D. carimbos dourados", f"{R}/d1d2_s2_t00{k}_v11M_p3.png",
            "v11: ponta P3, M+ Rounded Medium, frases 31 / 'Kyousuke' 26, contorno e sombra como o JP",
            alt="v11B (Bold); v10 P1/P2 (pontas anteriores)", pps="uso no jogo não localizado")
# balões
for d in ("1", "2"):
    for f in sorted(glob.glob(str(E / f"{R}/baloes_degrade/d{d}/*_v1.png"))):
        n = Path(f).name[:-7]
        arq, trat, alt = str(Path(f).relative_to(E)), "miolo com o degradê contínuo do JP" + ("; anel externo na cor da borda (laranja)" if d == "2" and (E / f"{R}/baloes_d2_anel/{n}_v1.png").exists() else ""), ""
        if n == "DSAO_0003TB":
            arq, trat, alt = f"{R}/baloes_texto_proposto/DSAO_0003TB_como_v1.png", trat + "; texto 'Era só vir como Bajeena' (a fala @100 da cena acompanha: PROPOSTAS_TEXTO/)", "texto anterior (baloes_degrade/d2/DSAO_0003TB_v1.png)"
        add(d, f"{n}.gim", "E. balões de réplica", arq, trat, alt,
            pps="amostra vista (L2/L4: 9 balões do Disco 2 e 4 do Disco 1); este arquivo conferido só em imagem" )
# interface / minijogo
add("2", "sg_auto_skip.gim", "C. interface", f"{R}/d2_sg_auto_skip_v1.png", "abas pular/auto refeitas sobre a arte JP do Disco 2", pps="visto (L5: três estados) — validação automatizada")
add("1", "bd_smenu.gim", "F. minijogo", f"{R}/d1_bd_smenu_v3_P1_mincho18.png", "nomes em Mincho (maiúsculas 18 px), '???' do JP pixel a pixel, 4 px de Ayase", alt="v3_P2 (17 px); v2 (só '???'); v1 (só 4 px)", pps="não testável (minijogo do Disco 1 sem acesso)")
add("2", "bd_smenu.gim", "F. minijogo", f"{R}/d2_bd_smenu_v3B.png", "nomes corpo 21, cores dominantes do JP, resíduos removidos, ornamentos JP", alt="v1A (corpo 19); v1B; v2B", pps="VISTO (L8c: os 7 nomes na seleção de personagem)")
for d in ("1", "2"):
    add(d, "os_icon.gim", "C. interface", f"{R}/d{d}_os_icon_v2.png", "ESCOLHA (7 linhas, O/H/A de 4 px) e USAR? em letras de pixel; USOU!! = edição do Mike (25/10)", alt="v1 (ESCOLHA 6 linhas)",
        pps="VISTO (L6b: Disco 2, captura = textura)" if d == "2" else "não testado no PPSSPP (mesmo desenho do Disco 2, cores do JP do Disco 1)")
    add(d, "bd_tmenu.gim", "F. minijogo", f"{R}/d{d}_bd_tmenu_v1.png", "Iniciar/Ajuda/Sair: cores exatas do JP do disco; Barlow Condensed ExtraBold (haste 4 px como o inglês do JP)", alt="candidata anterior (Black)",
        pps="VISTO (L8c: três botões selecionados)" if d == "2" else "não testável (minijogo do Disco 1 sem acesso)")
    add(d, "bd_pmenu.gim", "F. minijogo", f"{R}/d{d}_bd_pmenu_v1.png", "Continuar/Personagens/Título/Próximo/Repetir: cores exatas do JP do disco (tipografia de 31/10 mantida)",
        pps="VISTO em parte (L8c: Continuar/Personagens/Título na pausa; Repetir no menu de derrota; Próximo não alcançado)" if d == "2" else "não testável (minijogo do Disco 1 sem acesso)")
for n, t, p in (("bd_mstart", "Missão Iniciada!", "VISTO (L8e: v5 no jogo)"), ("bd_mclear", "Missão Cumprida!", "não alcançado (exige vencer a fase)"),
                ("bd_mlost", "Missão Fracassada!", "VISTO (L8e: v5 no jogo)"), ("bd_mcomp", "Missão Completa!", "não alcançado")):
    add("2", f"{n}.gim", "F. minijogo", f"{R}/d2_{n}_v5.png", f"'{t}' na tipografia de 'Start!/Success!/Failure!/Complete!' do JP (Bowlby One); v5 (correção de orientação do Mike, 15/11): "
        "composição da v3 — 'Missão' grande (42 px de tinta) e igual nos 4 —, palavras de baixo menores e todas no MESMO corpo (30,6, o que acomoda 'Fracassada!'), "
        "tinta das duas linhas começando em x 11 (margem do JP) nos 4, pontas direitas livres; conjunto 70–74 px (JP 70–75); brilho do JP de cada faixa",
        alt="v3 (palavras de baixo com corpos diferentes, conjunto centrado); v4 (linhas da mesma altura — interpretação errada, descartada pelo Mike); v2", pps=p)
for n, tx in (("bd_mstart", "Missão / Iniciada!"), ("bd_mclear", "Missão / Cumprida!"), ("bd_mlost", "Missão / Fracassada!"), ("bd_mcomp", "Missão / Completa!")):
    add("1", f"{n}.gim", "F. minijogo", f"{R}/d1_{n}_v1.png", f"'{tx}': SÓ a formatação (pedido do Mike, 15/11) — estilo do Disco 1 intacto (Anton, branco, brilho do JP, mesmas funções do gerador aprovado); "
        "'Missão' maior (corpo 44) e igual nos 4, palavra de baixo menor (corpo 33) e igual nas 4, tinta das duas linhas começando em x 11",
        alt="PT atual da entrega (duas linhas no corpo 38, centradas)", pps="não testável (minijogo do Disco 1 sem acesso pelo jogo); simulação em N3")
for n in ("bd_gbg", "bd_sbg"):
    add("2", f"{n}.gim", "F. minijogo", f"{R}/d2_{n}_v2.png", "HUD: 'block' → 'bloco' (singular, rótulo de contador); 「残」 → 'vidas' girado 90° à esquerda do número",
        alt=f"v2_alt_horario (lê de cima para baixo); v1 ('blocos' + 'vidas' horizontal)", pps="VISTO (L8e: v2 no jogo, ao lado dos números reais)" if n == "bd_gbg" else "mesma arte do bd_gbg (tela de seleção vista em L8e)")
for n in ("et_icon", "et_icon2"):
    add("2", f"{n}.gim.gz", "G. Extras", f"{R}/d2_{n}_v1.png", "rótulos PT no estilo do Disco 1; ícones JP pixel a pixel",
        pps="VISTO (L8b/L8c: menu Extras com a seleção em cada rótulo)" if n == "et_icon" else "não visto (versão com o 7º ícone exige os Cenários extras liberados)")
# Pegou
for d, pasta in (("1", "d1"), ("2", "d2")):
    for f in sorted(glob.glob(str(E / f"{R}/pegou_v2/{pasta}/*.png"))):
        n = Path(f).stem
        add(d, f"{n}.gim", "H. cut-ins 'Pegou!'", str(Path(f).relative_to(E)), "'Pegou!' com o 'g' compacto; letras na altura do 'Get!'; efeitos do 'Get!' de cada ícone",
            alt="candidata anterior (g com descendente longa)",
            pps="VISTO (L8)" if n in ("CUT_ORN01", "CUT_ORN153", "CUT_ORN154") else "conferido em imagem (mesmo gerador dos vistos no L8)")
# CGs e cartões
add("2", "CG312A.gim", "I. CGs com texto", f"{R}/d2_CG312A_v1.png", "título 'De Kousaka Daisuke, na porrada: / SALA DE CONSELHOS DE VIDA' (EN também traduziu); papel reconstruído", alt="v1_alt_sedgwick (outra fonte de pincel); manter o JP", pps="não alcançado")
add("2", "CG226B.gim", "I. CGs com texto", f"{R}/d2_CG226B_v3_love_en.png",
    "'Love' da versão inglesa nas duas inscrições (decisão do Mike, 15/11: neste recurso fica 'Love', não 'Te amo'); CG226B JP inteira + só as regiões das inscrições vindas do EN, sem nova renderização; alfa e resto da imagem idênticos ao JP",
    alt="'Te amo!' numa linha (_superadas/, só comparação); manter o JP", pps="não alcançado (_CKUR_0010A)")
for k, nome in enumerate(("Kirino", "Kuroneko", "Saori", "Manami", "Ayase", "Kanako", "Sena"), 1):
    add("2", f"os0{k}.gim.gz", "J. cartões dos Cenários extras", f"{R}/os_cartoes_d2_en/d2_os0{k}_v2_en.png", f"nome '{nome}' da versão inglesa (decisão do Mike, 15/11) sobre o cartão JP; fora da coluna do nome = JP idêntico", alt="manter o JP", pps="não alcançado (Cenários extras bloqueados no save descartável)")
with open(E / "MANIFESTO_CANDIDATAS.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["disco", "recurso", "grupo", "candidata", "tratamento", "alternativas_guardadas", "ppsspp", "obs", "estado"])
    w.writerows(L)
from collections import Counter
print(len(L), sorted(Counter(l[2] for l in L).items()))
