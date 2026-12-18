#!/usr/bin/env python3
"""Etapa gráfica (13/11): grava PROBLEMAS_VISUAIS.tsv e marca a categoria 2 nos inventários para os problemas confirmados.
Rodar depois de classificar_inventario.py (que regenera os inventários)."""
import csv
from pathlib import Path

E = Path("/home/mike/Documentos/Oreimo/traducao/ETAPA_GRAFICA_CONJUNTA_13NOV")
PROB = [
    # id, discos, recurso, arquivo, problema, evidência, causa, proposta, estado
    ("G01", "1 e 2", "FONTE.PGF (FTT-NewRodin Pro DB, md5 22527146…), glifo Á U+00C1", "/PSP_GAME/INSDIR/FONTE.PGF",
     "o 'Á' parece 'À' (cabeçalho 'Álbum' e falas com Á: 'Álbum', 'ÁREA', 'ÁGUA')",
     "capturas PPSSPP F2/F3 (cabeçalho D1 e D2, diálogo D2); matriz do glifo",
     "no glifo, o agudo termina à esquerda do vértice do A e encosta nele; reduzido (cabeçalho) vira 1 px acima/à esquerda do vértice e forma um '\\' com ele",
     "v1: deslocar as 4 linhas do agudo 2 px à direita (só esse glifo; 9.885 glifos conferidos idênticos; mesmo tamanho de arquivo). Impacto: 2 falas do D1, 6 do D2 e 7 textos de interface com Á",
     "PRONTO PARA AVALIAÇÃO (lote 1)"),
    ("G02", "2", "_GSEN_0024A/_0025A: falas de dano com ｛N：número｝", "cenas do Disco 2",
     "'100' parece desalinhado (desce 2 px)", "captura 00286.9_b0259; teste JP × PT no PPSSPP",
     "comando de escala do motor amplia a partir do topo; idêntico no JP (１００ a 120 % também desce 2 px); os algarismos são da mesma FONTE.PGF",
     "DECISÃO DO MIKE (13/11): manter a versão anterior, sem alteração visual; alternativas guardadas em COMPARACOES/G02_numero_100",
     "ENCERRADO — decisão final do Mike (14/11): manter a renderização anterior do número 100; nenhuma correção adicional autorizada"),
    ("G03", "1", "CG200A.gim (aviso de ficção, 35 cópias)", "image_event/CG200A.gim",
     "marca-d'água do logotipo apagada no fundo", "mapa de diferenças JP × PT (diff_CG200A_d1.png)",
     "o PT foi gravado sem preservar a paleta JP; a requantização levou o cinza-claro da marca a branco",
     "v1: recomposto sobre o JP (inpaint só no texto JP, tinta PT aprovada por cima, paleta JP); 0 pixels alterados fora da máscara",
     "PRONTO PARA AVALIAÇÃO (lote 1)"),
    ("G04", "2", "CG300A.gim (aviso de ficção do Disco 2)", "image_event/CG300A.gim",
     "marca-d'água do logotipo apagada no fundo (111.530 px com diferença pequena)", "diff_CG300A_d2.png",
     "idem G03", "v1: idem G03 (cor do texto 251,172,0)", "PRONTO PARA AVALIAÇÃO (lote 1)"),
    ("G05", "1 e 2", "sg_page.gim / sg_page.gim.gz (balão 'página')", "image_main/sg_page.gim, image_title/sg_page.gim.gz",
     "faixas horizontais no degradê do círculo (requantização fora do texto)", "diff_sg_page.png",
     "imagem regravada inteira em 256 cores sem a paleta JP",
     "v1: recomposto sobre o JP (só os pixels do texto mudam)", "PRONTO PARA AVALIAÇÃO (lote 1)"),
    ("G06", "1 e 2", "s2_t001.gim (carimbo 'Kyousuke / Nem pensar!!')", "image_main/s2_t001.gim",
     "restos marrons do contorno do texto JP no miolo claro (apontado pelo Mike em 13/11)", "residuos_s2t001.png; cmp_s2_t001.png",
     "restos do contorno de 嫌 que o apagamento não cobriu",
     "v3: 3 restos (52 px) preenchidos pelo miolo vizinho, na paleta da própria imagem; borda e arte intactas; v4 = v3 + G12", "SUPERADO pela v9 (lote 2): o texto JP é removido de novo a partir do JP, sem restos"),
    ("G07", "1 e 2", "s2_t005.gim (carimbo 'Eu!?')", "image_main/s2_t005.gim", "resto do texto JP sob 'Eu!?'", "cmp_s2_t005.png",
     "idem G06", "v3: 1 resto (17 px)", "SUPERADO pela v9 (lote 2): o texto JP é removido de novo a partir do JP, sem restos"),
    ("G08", "1 e 2", "s2_t006.gim (carimbo 'Idiota!!')", "image_main/s2_t006.gim", "restos do texto JP sob 'Idiota!!'", "cmp_s2_t006.png",
     "idem G06", "v3: 2 restos (15 px)", "SUPERADO pela v9 (lote 2): o texto JP é removido de novo a partir do JP, sem restos"),
    ("G09", "1 e 2", "s2_t007.gim (carimbo 'É verdade!')", "image_main/s2_t007.gim", "resto do texto JP à esquerda de 'É verdade!'", "cmp_s2_t007.png",
     "idem G06", "v3: 1 resto (11 px)", "SUPERADO pela v9 (lote 2): o texto JP é removido de novo a partir do JP, sem restos"),
    ("G12", "1 e 2", "s2_t001/002/005/006 (carimbos de explosão)", "image_main/s2_t00x.gim",
     "ponta superior esquerda da explosão, parcialmente encoberta por 京介 no JP (linha vermelha do Mike, 13/11), ausente no balão PT",
     "medição no JP (alfa em subpixel): ápice (38,7; 20,0), borda esquerda vertical, borda de cima até o vale (70,6; 22,5); _trabalho/rev/ponta/",
     "a reconstrução de 27/10 (imagens_texto.carimbos_kyousuke, _topo) ligava o bico esquerdo direto a um vale em (65,9; 32,5) — cerca de 400 px do balão, atrás do nome, ficaram de fora; com o nome por cima não se via. A minha v4/v7 (rampa reta) era pior: subia 2–4 px acima da borda JP e apagava o vale — DESCARTADA",
     "v9: balão limpo refeito a partir do JP com a ponta na geometria medida; duas opções para o nome: P1 (mesma posição: ponta atrás das letras) e P2 (4 px abaixo: ápice e borda aparecem)",
     "P3 ESCOLHIDA PELO MIKE (14/11) como candidata principal; aplicada na v11 (lote 4); aguarda avaliação visual"),
    ("G10", "1 e 2", "s2_t001–007 (carimbos)", "image_main/s2_t00x.gim",
     "preenchimento: o degradê do JP (amarelo forte junto da borda e das pontas) virou faixas pálidas em degraus",
     "auditoria_silhuetas.tsv (preenchimento 11–21 % da arte fora do texto); ponta_inferior_s2t005.png (apontado pelo Mike)",
     "fundo reconstruído na edição original com 256 cores, sem o degradê do JP; na v7 o critério de 'tinta' pegava também o amarelo saturado das pontas, que por isso não ficava igual ao JP",
     "v9: fora da tinta do texto JP os pixels são os do JP (pontas douradas idênticas); sob o texto JP, degradê por distância + resíduo difundido (sem emendas); paleta JP; codificação P8 sem perda conferida",
     "PRONTO PARA AVALIAÇÃO (lote 4, v11)"),
    ("G15", "1 e 2", "s2_t001–007 (carimbos)", "image_main/s2_t00x.gim",
     "tamanho de fonte diferente entre as 7 frases (31/48/42/47/48/47/38); o nome 'Kyousuke' já era igual (26) em todos",
     "tamanhos lidos do gerador oficial em execução (_trabalho/v8/parametros_oficiais_carimbos.pkl)",
     "em 27/10 cada frase recebeu o maior tamanho que cabia na caixa (pedido do Mike de 13/11: uniformizar)",
     "v9, mesmo centro de tinta de antes: opção A = todas em 31 (o maior tamanho em que 'Nem pensar!!' cabe); opção B = todas em 38, com 'Nem pensar!!' em 31 (limite de largura)",
     "DECIDIDO PELO MIKE: todas as frases em 31, nome 26, sem exceções — aplicado na v11"),
    ("G14", "2", "balões de réplica *_T[ABC] do Disco 2 (61 de 81)", "image_tukkomi/*",
     "contorno externo das letras que saem do balão VERDE em balão de borda LARANJA (apontado pelo Mike, 13/11)",
     "auditoria dos 323 balões: D1 242/242 verde×verde; D2 JP 81/81 laranja×laranja, PT 61 com anel verde (os outros 20 não saem do balão)",
     "tukkomi.anel_verde usa a cor fixa do Disco 1 (90,213,0)",
     "v1: só a camada de cor — cada tom de verde vira o laranja correspondente, tirado da própria arte JP (molde do D1 × molde do D2: (90,213,0)→(215,153,2) etc.); alfa, letras, tamanho e posição iguais; 3 pixels esverdeados do ícone □ são arte JP e ficam",
     "MANTIDO (Mike, 14/11); 6 dos 61 vistos no PPSSPP, 55 só nos arquivos; aguarda avaliação"),
    ("G13", "1 e 2", "balões de réplica: TK* (242, Disco 1, APROVADOS DEFINITIVAMENTE em 30/10) e *_T[ABC] (82, Disco 2)", "image_tukkomi/*",
     "silhueta, contorno e ponta idênticos ao JP; mas a transição branco→translúcido da metade de baixo, suave no JP, virou uma linha horizontal dura",
     "auditoria_silhuetas.tsv (silhueta ≤ 5 px; preenchimento mediana ~18 %); 13_DECISAO_baloes_TK_degrade_exemplo.png",
     "método dos balões (tukkomi.limpar)", "NÃO ALTERADO: os balões do Disco 1 foram congelados pelo Mike em 30/10; decidir se reabre (os do Disco 2 seguem o mesmo método)",
     "CORRIGIR NOS DOIS DISCOS (Mike, 14/11), em cópia isolada: 323 balões preparados; vistos no PPSSPP 5 do Disco 2 e 4 do Disco 1 (lote 4, B1–B2)"),
    ("G16", "1 e 2", "s2_t001–007 (carimbos): letras e contorno", "image_main/s2_t00x.gim",
     "letras grossas demais e contorno diferente do JP na cor e no acabamento (apontado pelo Mike, 13/11)",
     "medição: JP frase = haste 6–7 px em 49 px de altura (13 %), nome = haste 3–4 px em 30 px; contorno JP = marrom (129,95,2) com 1 px cheio + franja suave (opacidade 0,97/0,75/0,30/0,07 a 1–4 px da letra) e sombra ~1,5 px (frase) / ~0,5 px (nome); PT anterior = haste 5 px em ~24 px (20 %), contorno duro (0,93/1,00/0,45/0,02)",
     "fonte ExtraBold com contorno duro de 2 px + sombra (1,1), escolhidos em 27/10 para igualar a versão entregue",
     "v10: mesma família (M+ Rounded 1c) em peso Bold (alternativa: Medium), contorno suave com o perfil medido no JP (v10: 0,88/0,67/0,30/0,06) e sombra fracionária; borda interna letra × contorno mais seca. Diferença que resta: a borda da sombra é mais suave que a do JP (0,84/0,50/0,15 contra 1,00/0,35/0,01 a 3–5 px)",
     "Medium PRIORIZADO PELO MIKE (14/11); v11 com a sombra refinada (lote 4, A1–A3); aguarda avaliação visual"),
    ("G17", "2", "sg_auto_skip.gim ('modo pular', 'modo auto', 'pular e auto')", "image_main/sg_auto_skip.gim",
     "traço escuro no alto de cada aba e linha branca superior 'interrompida' (apontados pelo Mike, 14/11); degradê da aba em 3 faixas",
     "leitura pixel a pixel JP × PT (F1 do lote 4)",
     "na faixa do texto, a 2ª linha de cada aba ficou com alfa 0 (vê-se o jogo) e a linha branca foi repetida uma linha abaixo; aba regravada com 3 tons",
     "v1: base = JP do Disco 2; só as letras mudam (cobertura das letras PT medida no próprio PT); 0 px ≠ JP fora das letras; nada copiado do Disco 1",
     "VISTO NO PPSSPP (lote 5): antes × depois em cena normal e em Conversa a Dois; aguarda avaliação"),
    ("G18", "1 e 2", "bd_tmenu / bd_pmenu (botões Iniciar, Ajuda, Sair, Continuar…)", "image_block/*",
     "Mike suspeita de cores do Disco 1 no Disco 2 e de letras grossas",
     "medido: selecionado D1 PT (108,202,24)/(103,216,20) × JP (90,213,0); D2 PT (240,157,193) × JP (241,158,194); branco PT 252–254 e pincel com alfa 253–254 × JP 255; haste do bd_tmenu PT 5 px (D1) × inglês do JP 4 px",
     "constantes de cor do gerador (VERDE, VERDE_EN) diferentes do JP + quantização final; fonte Black um peso acima",
     "v1 (dois discos): geradores aprovados com as cores exatas do JP de cada disco; bd_tmenu em Barlow Condensed ExtraBold no mesmo corpo (hastes de 4 px); bd_pmenu com a tipografia pedida em 31/10; P8 sem perda. EN = JP (não mexeu)",
     "PRONTO PARA AVALIAÇÃO (lote 8, B1); Disco 2 VISTO no PPSSPP (L8c: 3 botões do título, pausa e menu de derrota); Disco 1 não testável"),
    ("G19", "2", "bd_smenu.gim (nomes das personagens)", "image_block/select/bd_smenu.gim",
     "a candidata do Disco 2 ainda tem a arte JP (kanji); o rascunho em texto simples perdia os arabescos",
     "md5 do PT da candidata = md5 do JP (70c147b9); medições do lote 5 (cor de cada nome, contorno branco, brilho rosa por distância)",
     "recurso não traduzido na F14",
     "v1A (corpo 19) e v1B (corpo 21), a partir SÓ do JP do Disco 2: cada faixa mantém os próprios pixels JP fora do nome (arabescos e asas idênticos); nome na cor JP, contorno branco + brilho rosa com o perfil medido; '???' idêntico ao JP; paleta JP, P8 sem perda. Limite: o miolo atrás dos nomes de 2 kanji não é visível no JP e fica transparente (os nomes PT o cobrem na largura)",
     "B PREFERIDA PELO MIKE; v3B (lote 7): cor dominante do JP em cada nome (Ayase 245,51,60 em vez de 246,103,111; desvio menor em Kirino, Kuroneko, Saori, Manami e Sena) e restos fracos do brilho dos kanji removidos; os pontos magenta do lote 6 eram da simulação, não da textura; não testado no PPSSPP"),
    ("G22", "1", "bd_smenu.gim do Disco 1", "image_block/select/bd_smenu.gim",
     "(a) 4 pixels do 'y' de Ayase na faixa de Kanako; (b) '???' redesenhado maior, mais espaçado e de outro desenho; (c) nomes em serifada genérica (P052), mais baixos (16 px × 22–24 px dos kanji) e mais leves (2.850 × 3.600 px de tinta) que o JP (apontados pelo Mike, 14/11)",
     "medições do lote 6: hastes JP 3 px; altura JP 22–24 px; área de tinta por faixa",
     "geração de 31/10 (P052 Bold, corpo único) e '???' redesenhado em vez de copiado",
     "v2: PT atual + '???' do JP (pixel a pixel) + 4 pixels removidos; v3 P1/P2: nomes em Noto Serif CJK JP Bold (letras latinas da própria família Mincho), maiúsculas 18 / 17 px, mesma cor por faixa, nada cruza a divisa das faixas, '???' do JP",
     "PROPOSTA 1 ESCOLHIDA PELO MIKE como candidata principal (lote 7, A4); cores conferidas idênticas às do JP; não testado no PPSSPP"),
    ("G20", "1 e 2", "os_icon.gim (ESCOLHA / USAR? / USOU!!)", "image_main/os_icon.gim",
     "rótulos com aspecto de etiqueta retangular (apontado pelo Mike, 14/11)",
     "zoom pixel a pixel (lote 6): no JP as letras de SELECT/SET? são de pixel — 6/7 linhas, traço de 1 px, 3 px de largura, contorno colorido de 1 px por letra e sombra de 1 px; no PT, fonte vetorial condensada e suavizada, ilegível",
     "geração antiga: fonte vetorial espremida no espaço do JP",
     "v1 (dois discos, cada um a partir do seu JP): ESCOLHA e USAR? em glifos de pixel 3×6 / 3×7 no traçado do JP, brancos, contorno de 1 px na cor da plaquinha JP linha a linha e sombra; USOU!! (4ª edição do Mike, 25/10) intacto. Traduções conferidas (registro de 25/10 e GLOSSARIO): mantidas",
     "ESCOLHA v2 (lote 7): 7 linhas, O/H/A com 4 px; a captura do PPSSPP é idêntica à textura (o jogo NÃO suaviza o ícone — o borrão do lote 6 era da ampliação 1,5× da prévia); USAR? v1 e USOU!! (edição do Mike) mantidos"),
    ("G21", "2", "bd_mstart / bd_mclear / bd_mlost / bd_mcomp (letreiros de missão)", "image_block/game_sharing/*",
     "o PT do Disco 2 usava a fonte condensada do Disco 1; a v2 (linhas iguais) deixava o conjunto mais baixo que o JP; a v3 acertou a altura, mas com corpos diferentes embaixo e cada letreiro centrado por conta própria",
     "medido no JP: tinta começa em x 10–12 nos 4; linha de cima 41–43 px de altura; palavra inglesa 27 px (32 em 'Complete!'); conjunto 70–75 px; brilho 88–93 px",
     "v2: mesmo corpo nas duas linhas; v4: leitura errada de uma orientação (linha de baixo ≥ 'Missão'), descartada pelo Mike",
     "v5 (regra definitiva do Mike, 15/11): 'Missão' grande e idêntica nos 4 (corpo 47,6; 213×42 px de tinta); palavras de baixo menores e todas no mesmo corpo (30,6: 'Fracassada!' vai de x 11 a 243), mesmo espaçamento natural, sem escala horizontal; tinta das duas linhas começando em x 11 nos 4; pontas direitas livres; conjunto 70–74 px; brilho dentro da textura (x 2–252); Bowlby One; P8 sem perda. Guardadas: v3, v4, v2",
     "PRONTO PARA AVALIAÇÃO (lote 8, M1–M3); ver TESTES (L8c/L8d/L8e)"),
    ("G23", "1 e 2", "CUT_ORN (cut-ins 'Pegou!': 64 no Disco 1, 56 no Disco 2)", "image_cutin/CUT_ORN*.gim",
     "a descendente do 'g' atrapalha a composição (Mike, 14/11)",
     "medido na M+ Rounded Black: descendente = 91 das 388 unidades da palavra; como a palavra inteira era encaixada na altura do 'Get!', P/e/o/u ficavam com 76 % da altura do 'Get!'",
     "encaixe pela caixa total (com a descendente)",
     "v2: 'g' compacto (haste entre a barriga e o gancho −24 unidades; gancho ×0,85) → descendente 58 unidades; letras na altura do 'Get!'; espaçamento mínimo sem as massas se tocarem; contorno/sombra/degradê = gerador aprovado. 63 + 56 arquivos (CUT_ORN47 do Disco 1 preservado: edição pixel a pixel do Mike). Tradução mantida: 'Pegou!' (decisão de 25/10; EN = JP 'Get!')",
     "PRONTO PARA AVALIAÇÃO (lote 8, P1–P3); VISTO no PPSSPP nos dois discos (L8)"),
    ("G24", "2", "et_icon / et_icon2 (rótulos dos Extras do Disco 2)", "image_title/et_icon*.gim.gz",
     "rótulos ainda em japonês (o Disco 2 tem 6/7 ícones; o gerador do Disco 1 não servia)",
     "JP × EN × PT: rótulos de menu; o EN traduziu",
     "pendência da Fase 14",
     "v1: estilo dos rótulos do Disco 1 (M+ Rounded Medium 7,25, maiúsculas, marrom do JP), centrados nos rótulos JP; TROCA-ROUPA / QUEBRA-BLOCOS e CENÁRIOS / EXTRAS em duas linhas como o JP; ícones pixel a pixel; paleta: 5–7 níveis de alfa nas cores livres",
     "PRONTO PARA AVALIAÇÃO (lote 8, X1); et_icon VISTO no PPSSPP (L8b/L8c); et_icon2 não visto (exige Cenários extras liberados)"),
    ("G25", "2", "bd_gbg / bd_sbg (HUD do quebra-blocos)", "image_block/game_sharing/bd_gbg.gim; select/bd_sbg.gim",
     "'block' e 「残」 ainda no original",
     "JP × EN × PT: contadores do jogo; EN manteve 'block' e pôs 'left'; posição dos números medida no PPSSPP (blocos x 406–429 y 165–175; vidas x 454–465 y 177–195)",
     "pendência da Fase 14",
     "v2 (pedidos do Mike, 15/11): 'bloco' no singular (o original é 'block', rótulo de contador, não plural) e 'vidas' girado 90° à esquerda do número, no lugar de 「残」; alternativa no sentido horário guardada; v1 ('blocos' + 'vidas' horizontal abaixo do número) superada. Disco 1: sem proposta (minijogo sem acesso; círculo menor)",
     "PRONTO PARA AVALIAÇÃO (lote 8, H1–H2); ver TESTES (L8d)"),
    ("G26", "2", "CG312A (título da rota do Daisuke)", "image_event/CG312A.gim",
     "letreiro a pincel 「高坂大介のぼっこぼこ人生相談室」 ainda em japonês",
     "JP × EN × PT: letreiro que dá nome ao quadro; o EN traduziu ('Kousaka Daisuke's BASHING / LIFE CONSULTATION HOUSE')",
     "pendência da Fase 14 (reconstrução de papel texturizado)",
     "v1: papel refeito com a baixa frequência do inpaint + textura fina de faixas limpas da própria imagem; 'De Kousaka Daisuke, na porrada:' (gótica pesada) + 'SALA DE CONSELHOS / DE VIDA' (Permanent Marker engrossada, borda áspera). Alternativas: Sedgwick Ave; manter o JP",
     "PROVISÓRIO — PRONTO PARA AVALIAÇÃO (lote 8, C2); não alcançado no PPSSPP"),
    ("G27", "2", "CG226B (「大好き」 ×2 na foto da cabine)", "image_event/CG226B.gim",
     "rabiscos à mão em japonês; as tentativas PT ('Te amo!') passaram por três versões",
     "JP × EN × PT: na cena _CKUR_0010A o diálogo não diz o que foi escrito — a imagem é o desfecho; o EN adaptou ('LOVE' rosa em diagonal, 'Love' vermelho numa linha)",
     "—",
     "DECISÃO DO MIKE (15/11), só para este recurso: manter o 'Love' da versão inglesa. Candidata v3 = CG226B JP inteira + só as regiões das inscrições vindas do EN (letras, contorno e a arte que o EN repintou), sem nova renderização; alfa idêntico ao JP; todos os pixels alterados dentro das duas áreas; P8 sem perda. Conferido: o EN não tem resíduos; trocar a repintura dele pela arte da CG226A piorou (rejeitado). 'Te amo!' guardado só para comparação",
     "PROVISÓRIO — PRONTO PARA AVALIAÇÃO (lote 8, C1); não alcançado no PPSSPP"),
    ("G28", "2", "os01–os07 (cartões dos Cenários extras)", "image_title/os0*.gim.gz",
     "nomes em kanji sobre a ilustração; a tentativa de redesenho deixou manchas",
     "JP × EN × PT: rótulo que identifica a personagem; o EN tem os nomes girados 90° com bom acabamento",
     "não existe no disco versão do cartão sem o nome",
     "decisão do Mike (15/11): reaproveitar o EN. Candidata = cartão JP inteiro + só a coluna do nome vinda do EN, sem nova renderização (fora dela, idêntico ao JP; cores na paleta JP, erro máx. 8–13). Nomes conferidos com o GLOSSARIO. os08–14 ('???') e os_bg ('Omake Scenario' já em inglês no JP) não mudam",
     "PROVISÓRIO — PRONTO PARA AVALIAÇÃO (lote 8, O1–O2); não alcançado no PPSSPP (Cenários extras bloqueados)"),
    ("G29", "1", "bd_mstart / bd_mclear / bd_mlost / bd_mcomp do Disco 1 (letreiros de missão)", "image_block/game_sharing/*",
     "formatação: as duas linhas tinham o mesmo corpo e ficavam centradas (pedido do Mike, 15/11: 'Missão' maior, palavra de baixo menor, alinhamento à esquerda)",
     "medido no JP do Disco 1 (256×88): tinta começa em x 9–12; linha de cima 42 px; palavra inglesa 28–29 px (32 em 'Complete!'). PT atual: Anton corpo 38 nas duas linhas, centradas",
     "composição escolhida em 31/10",
     "v1: estilo do Disco 1 intacto (mesmas funções do gerador aprovado: Anton, branco, brilho e degradê do JP, paleta do JP); 'Missão' corpo 44 (125×42 px) igual nos 4; palavra de baixo corpo 33 igual nas 4; tinta começando em x 11; mesmas linhas de base (47/79); a tinta começa em y 5 e a descendente termina em y 82, como antes; P8 sem perda. Nada do Disco 2 foi usado",
     "PRONTO PARA AVALIAÇÃO (lote 8, N1–N3); não testável no PPSSPP (minijogo do Disco 1 sem acesso); a ISO de entrega do Disco 1 não foi tocada"),
    ("G11", "1 e 2", "fl_info / fl_info2 ('Informações')", "image_main e image_title", "letra PT mais leve que a do JP",
     "folha d1_ui_01", "escolha de fonte aprovada em 24/10", "só registrar; aprovada e vista no jogo", "OBSERVAÇÃO (aprovado antes)"),
]
COLS = ["id", "discos", "recurso", "arquivo", "problema", "evidencia", "causa", "proposta", "estado"]


def main():
    with open(E / "PROBLEMAS_VISUAIS.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n"); w.writerow(COLS); w.writerows(PROB)
    marcar = {"1": {"CG200A.gim": "G03", "sg_page.gim": "G05", "sg_page.gim.gz": "G05", "s2_t001.gim": "G06", "s2_t005.gim": "G07",
                    "s2_t006.gim": "G08", "s2_t007.gim": "G09", "s2_t002.gim": "G12", "s2_t003.gim": "G10", "s2_t004.gim": "G10"},
              "2": {"CG300A.gim": "G04", "sg_page.gim": "G05", "sg_page.gim.gz": "G05", "s2_t001.gim": "G06", "s2_t005.gim": "G07",
                    "s2_t006.gim": "G08", "s2_t007.gim": "G09", "s2_t002.gim": "G12", "s2_t003.gim": "G10", "s2_t004.gim": "G10"}}
    for d in ("1", "2"):
        f = E / f"INVENTARIO_DISCO{d}.tsv"
        rows = list(csv.DictReader(open(f, encoding="utf-8"), delimiter="\t"))
        anel = set()
        if d == "2" and (E / "_trabalho/correcao_anel_d2.tsv").exists():
            anel = {x["recurso"] for x in csv.DictReader(open(E / "_trabalho/correcao_anel_d2.tsv", encoding="utf-8"), delimiter="\t") if int(x["pixels_repintados"]) > 0}
        for r in rows:
            if r["recurso"] in anel:
                r["categoria"] = "2 traduzida com problema visual"
                r["revisao_nesta_etapa"] = "problema G14 (anel verde em balão laranja); correção no lote 2"
            if r["recurso"] in marcar[d]:
                r["categoria"] = "2 traduzida com problema visual"
                r["revisao_nesta_etapa"] = f"problema {marcar[d][r['recurso']]} (PROBLEMAS_VISUAIS.tsv); correção nos lotes 1–2"
        if not any(r["recurso"] == "FONTE.PGF" for r in rows):
            rows.append({**{k: "" for k in rows[0]}, "disco": d, "recurso": "FONTE.PGF", "tipo": "fonte do texto (diálogos, interface, cabeçalhos)",
                         "caminho_exemplo": "/PSP_GAME/INSDIR/FONTE.PGF", "copias": "1", "formato": "PGF 4 bpp, 9.886 glifos",
                         "categoria": "2 traduzida com problema visual", "situacao_registrada": "FTT-NewRodin Pro DB aprovada pelo Mike (01/11)",
                         "fonte_da_situacao": "STATUS 01/11", "revisao_nesta_etapa": "problema G01 (glifo Á); correção no lote 1"})
        with open(f, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(rows)
    print("ok")


if __name__ == "__main__":
    main()
