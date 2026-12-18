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
N = "RETOMADA_CORRECOES_15NOV/recursos"          # retomada 15/11: candidatas que substituem as anteriores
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
    add(d, "os_icon.gim", "C. interface", f"{N}/d{d}_os_icon_v3.png", "ESCOLHA (7 linhas, O/H/A de 4 px; o SELECT do JP tem 6) e USAR? (7 linhas, como SET?) em letras de pixel; v3 (15/11): sombra na cor da sombra real do JP de cada disco e cantos da plaquinha suavizados; USOU!! = edição do Mike (25/10)", alt="v2; v1 (ESCOLHA 6 linhas)",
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
add("1", "et_icon.gim.gz", "G. Extras", f"{N}/d1_et_icon_v4.png", "v4 (15/11, mesmo padrão do Disco 2): ícones JP deslocados por inteiro para o centro do seletor (+2/0/0/+1/+1); regra de 44 px — FLUXOGRAMA 47 → 44 px (espaçamento −0,36); ÁLBUM, MÚSICAS, CENAS e LISTA O.R.E. já atendiam; cores do Disco 1",
    alt="PT da entrega (aprovado em 31/10)", pps="VISTO (R15d: seletor nas 5 opções)")
add("1", "bd_gbg.gim", "F. minijogo", f"{N}/d1_bd_gbg_v3.png", "HUD do Disco 1 no padrão do Disco 2: 'bloco' no singular; 「残」 → 'vidas' na horizontal à ESQUERDA do número, dentro do círculo menor do Disco 1 (M+ Rounded Bold 6,8: 16 px livres)",
    alt="v3_alt_vertical ('vidas' a 90°, corpo 10)", pps="não testável (minijogo do Disco 1 sem acesso); simulação com os dígitos reais do jogo (2c)")
add("1", "bd_zano.gim", "F. minijogo", f"{N}/d1_bd_zano_v1.png", "dígitos das vidas +1 px na célula (textura idêntica à do Disco 2)", pps="não testável no Disco 1; visto no Disco 2 (R15/R15c)")
for n in ("bd_gbg", "bd_sbg"):
    add("2", f"{n}.gim", "F. minijogo", f"{N}/d2_{n}_v3.png", "HUD v3 (15/11): 'bloco' no singular; 「残」 = vidas restantes ('left' do EN) → 'vidas' pequeno (M+ Rounded Bold 7,6), na horizontal, à ESQUERDA do número e dentro do círculo, 2 px antes do dígito mais largo",
        alt="v2 ('vidas' a 90°); v1 ('blocos' + 'vidas' abaixo do número)", pps="VISTO (R15c: versão final com 3, 2, 1 e 0 vidas)" if n == "bd_gbg" else "mesma arte do bd_gbg")
add("2", "bd_zano.gim", "F. minijogo", f"{N}/d2_bd_zano_v1.png", "dígitos das vidas deslocados 1 px para a direita dentro da célula (sem reamostragem), para abrir espaço a 'vidas'", pps="visto (R15)")
for n in ("et_icon", "et_icon2"):
    add("2", f"{n}.gim.gz", "G. Extras", f"{N}/d2_{n}_v4.png", "v4 (15/11, compactação adicional): ícones e rótulos centrados no seletor amarelo medido no PPSSPP; corpo 7,25 dos rótulos do Disco 1; regra única: nenhum rótulo passa de 44 px — TROCA-ROUPA / QUEBRA-BLOCOS com −0,6 px de espaçamento e letras a 86 % (49 → 44 px, 9 px de folga de cada lado do bloco), FLUXOGRAMA com −0,36 px; rótulos curtos sem mudança",
        alt="v4_alt_B_corpo6_9 (corpo 6,9, menos condensado); v3 (44 → 49 px); v3_alt_tres_linhas; v1",
        pps="VISTO (R15b: v4 com o seletor em cada uma das 6 opções, ida e volta; rótulos dentro do bloco)" if n == "et_icon" else "não visto (versão com o 7º ícone exige os Cenários extras liberados)")
# Pegou
for d, pasta in (("1", "d1"), ("2", "d2")):
    for f in sorted(glob.glob(str(E / f"{N}/pegou_v4/{pasta}/*.png"))):
        n = Path(f).stem
        add(d, f"{n}.gim", "H. cut-ins 'Pegou!'", str(Path(f).relative_to(E)), "'Pegou!' v4 (15/11, preferência do Mike pela v2): composição da v2 ('g' compacto, caixa e efeitos do 'Get!' de cada ícone) com a Nunito Black — a fonte livre de desenho mais próximo do 'Get!' (sobreposição 0,74 × 0,53 da M+ Rounded): 'e', terminais e '!' da mesma família",
            alt="v2 (M+ Rounded, RECURSOS_CORRIGIDOS/imagens/pegou_v2); v3 (M+, horizontais afinados, RETOMADA…/pegou_v3)",
            pps="VISTO (R15d: v4 no jogo)" if n in ("CUT_ORN01", "CUT_ORN153", "CUT_ORN154") else "conferido em imagem (mesmo gerador dos vistos no jogo)")
# CGs e cartões
add("2", "CG312A.gim", "I. CGs com texto", f"{N}/d2_CG312A_v4.png", "v4 (15/11): 'Kousaka / Daisuke' = os pixels do letreiro inglês (mesma posição e duas linhas); 'CONSELHOS DE VIDA / NA BASE DA PORRADA' (redação do Mike) em pincel engrossado até o peso do inglês; papel reconstruído",
    alt="v3 (nome em outra fonte, traço fino), v3_alt_Daisuke_Kousaka, v1; manter o JP", pps="não alcançado")
add("2", "CG226B.gim", "I. CGs com texto", f"{R}/d2_CG226B_v3_love_en.png",
    "'Love' da versão inglesa nas duas inscrições (decisão do Mike, 15/11: neste recurso fica 'Love', não 'Te amo'); CG226B JP inteira + só as regiões das inscrições vindas do EN, sem nova renderização; alfa e resto da imagem idênticos ao JP",
    alt="'Te amo!' numa linha (_superadas/, só comparação); manter o JP", pps="não alcançado (_CKUR_0010A)")
for k, nome in enumerate(("Kirino", "Kuroneko", "Saori", "Manami", "Ayase", "Kanako", "Sena"), 1):
    add("2", f"os0{k}.gim.gz", "J. cartões dos Cenários extras", f"{R}/os_cartoes_d2_en/d2_os0{k}_v2_en.png", f"nome '{nome}' da versão inglesa (decisão do Mike, 15/11) sobre o cartão JP; fora da coluna do nome = JP idêntico", alt="manter o JP", pps="não alcançado (Cenários extras bloqueados no save descartável)")
# emblema de comando dos Records 153/154 (pedido do Mike, 15/11) — só estas texturas; ORN155 e os demais ícones intactos
for k, t in ((153, "LUTAR"), (154, "DEFENDER")):
    add("2", f"image_ornament/ORN{k}.gim", "L. emblema LUTAR / DEFENDER", f"{N}/emblema/d2_ORN{k}_ornament_v2.png", f"たたかう/ぼうぎょ → '{t}' (nomes destes Records no texto do jogo); letras de pixel de 16 px; moldura, sombra e transparência do JP",
        alt="ATACAR (153)" if k == 153 else "", pps="VISTO (R15c: v2, letras de 16 px, nos dois cut-ins)")
    add("2", f"image_main/ORN{k}.gim", "L. emblema LUTAR / DEFENDER", f"{N}/emblema/d2_ORN{k}_main_v2.png", f"ícone pequeno derivado do grande ('{t}')", pps="VISTO (R15d: na janela de escolha)")
    add("2", f"CUT_ORN{k}.gim", "L. emblema LUTAR / DEFENDER", f"{N}/emblema/d2_CUT_ORN{k}_v2.png", f"cut-in: emblema '{t}' + 'Pegou!' v4 (o cut-in substitui o da série H)", pps="VISTO (R15c: emblema v2; R15d: com o 'Pegou!' v4)")
L = [l for l in L if not (l[2].startswith("H.") and l[1] in ("CUT_ORN153.gim", "CUT_ORN154.gim"))]
with open(E / "MANIFESTO_CANDIDATAS.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["disco", "recurso", "grupo", "candidata", "tratamento", "alternativas_guardadas", "ppsspp", "obs", "estado"])
    w.writerows(L)
from collections import Counter
print(len(L), sorted(Counter(l[2] for l in L).items()))
