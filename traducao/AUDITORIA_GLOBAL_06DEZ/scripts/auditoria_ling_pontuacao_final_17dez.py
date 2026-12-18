#!/usr/bin/env python3
"""Classificação, fala a fala, das 310 falas sem pontuação final (SEM_PONTUACAO_FINAL.tsv).
Somente leitura dos arquivos de cena. Categorias automáticas de padrão óbvio + decisões manuais (DECISAO)
para tudo que não é óbvio. Nada é aplicado."""
import csv, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]
A = R/'traducao/AUDITORIA_GLOBAL_06DEZ/AUDITORIA_LINGUISTICA_17DEZ'
rows = list(csv.DictReader(open(A/'SEM_PONTUACAO_FINAL.tsv', encoding='utf-8'), delimiter='\t'))

# decisões manuais: (disco,cena,idx) -> (categoria, acao, PT_proposto, justificativa)
INT = 'FALA_INTERROMPIDA_SEM_MARCA'
CMP = 'FRASE_COMPLETA_SEM_PONTO'
SUS = 'FALA_SUSPENSA_SEM_MARCA'
D = {
 ('1','FAYA_0016A','227'): (SUS,'PROPOR','Só que...','ただ: a Ayase hesita e o Kyousuke repete "Só que?"; sem marca parece texto truncado.'),
 ('1','KIFK_0003E','298'): (INT,'PROPOR','Kana-Kana-chan, já tá na hora de entrar... ué—','……って: a Bridget se interrompe ao ver a cena; a fala seguinte é outra pessoa ("Quêêêê──!?").'),
 ('1','KIFK_0003E','173'): (INT,'PROPOR','......Q-quê—','……なっ cortado; norma proposta para exclamação cortada (ver NORMA_PONTUACAO §3).'),
 ('1','KIFK_0003E','158'): ('ONOMATOPEIA','MANTER','','～～ッ: grunhido; igual ao JP.'),
 ('1','MGIM_0000','610'): ('ONOMATOPEIA','MANTER','','…………っ: grunhido.'),
 ('2','_BKIR_0018A','348'): (INT,'PROPOR','......O quê—','……なっ cortado pela fala seguinte ("Beijinho, você...!").'),
 ('2','_BKIR_0035A','20'): (INT,'PROPOR','.........Quê—','………なっ cortado.'),
 ('2','_IYAM_0005A','66'): (INT,'PROPOR','......Que—','……こっ: o "こっ(高坂くん)" é cortado; a Hinata grita em seguida.'),
 ('2','_DSAO_0018A','191'): (INT,'PROPOR','............N—','…………そ(んなことは): corte no meio da palavra; a fala continua na caixa seguinte com minúscula ("não é nada disso").'),
 ('2','_GSEN_0000A','46'): ('ONOMATOPEIA','MANTER','','せっ: susto, interjeição; aceitável sem marca (cf. "......Ah." no resto do jogo — opcional).'),
 ('2','_IYAM_0008E','84'): (INT,'PROPOR','E esse corpo velho não passa de um recipiente vazi—','過ぎな: palavra cortada pela pancada ("Aiiiii!").'),
 ('2','_KIFK_0027A','37'): (INT,'PROPOR','O-o-o-o quê—','なななな: gagueira cortada; a Kanako fala em seguida.'),
 ('2','_EMAN_0007A','94'): (INT,'PROPOR','— Hã? F-foi mal! Não foi por querer—','そんなつもりじゃ: interrompido pela Manami. (O "— " inicial está na norma do travessão, não alterado aqui.)'),
 ('2','_EMAN_0007A','231'): (INT,'PROPOR','— Hã? F-foi mal! Não foi por querer—','Idem @94 (cena repetida).'),
 ('2','_EMAN_0008T','30'): (SUS,'PROPOR','Ah, não...... isso é que......','それはだな: hesita e é atropelado ("É impressão sua, Manami.").'),
 ('2','_EMAN_0008T','186'): (SUS,'PROPOR','Ah, não...... isso é que......','Idem @30.'),
 ('2','_EMAN_0022A','98'): (SUS,'PROPOR','Bom, é...... é que......','まぁ、その……アレだ: hesitação; resposta "O quê?".'),
 ('2','_EMAN_0022A','248'): (SUS,'PROPOR','Bom, é...... é que......','Idem @98.'),
 ('2','_CKUR_0007A','125'): (SUS,'PROPOR','......A-agora, é que......','……い、今は、その: hesita e muda de assunto.'),
 ('2','_CKUR_0011A','56'): (SUS,'PROPOR','Tá decidido. ......É, escuta......','あ、あのさ: hesita; a resposta é "Ora, o que foi?".'),
 ('2','_DSAO_0027A','172'): (SUS,'PROPOR','É...... bem...... isto aqui é......','これはね: hesitação; fala seguinte de outra pessoa.'),
 ('2','_IYAM_0005A','226'): ('CONTINUACAO','MANTER','','その → "você sabe?": continua na caixa seguinte.'),
 ('2','_IYAM_0005A','260'): ('CONTINUACAO','MANTER','','ね → "se eu conseguir…": continua.'),
 ('2','_GSEN_0007A','100'): (SUS,'PROPOR','..................É, é que...... hã......','あの、えっと: hesitação; fala seguinte é um pedido de desculpa.'),
 ('2','_GSEN_0014G','17'): (SUS,'PROPOR','......Senpai. É que......','あの: hesita; resposta "Hm? Que foi…".'),
 ('2','_GSEN_0013T','70'): ('FRASE_COMPLETA_SEM_PONTO','PROPOR','......Escuta, aproveitando o estudo de BL, vou perguntar uma coisa.','聞くけどよ: frase sem fecho e sem objeto ("vou perguntar"); resposta "O quê?". Alternativa mínima: só o ponto.'),
 ('2','_KIFK_0029A','92'): (SUS,'PROPOR','Então......','だったら: o Kyousuke começa e é cortado ("Besta.").'),
 ('2','_KIFK_0029A','109'): ('CONTINUACAO_OUTRO','MANTER','','けど → "?" (o outro só reage); fala suspensa no "mas", como o JP.'),
 ('2','_KIFK_0036A','44'): (SUS,'PROPOR','Aliás, a cor do seu cabelo......','髪の色: deixa a frase no ar; a resposta comenta isso.'),
 ('2','_KIFK_0032A','54'): (SUS,'PROPOR','......Mestra, sabe......','師匠はさ: resposta "Hm?".'),
 ('2','_KIFK_0005A','150'): ('CONTINUACAO','MANTER','','この人はぁ → "o meu mestre~♪" (continua).'),
 ('2','_KIFK_0005A','208'): (SUS,'PROPOR','A senhora é...... por acaso......','もしかして: pergunta no ar; a caixa seguinte é narração.'),
 ('2','_KIFK_0017A','229'): (SUS,'PROPOR','Hm, isso aí é......','それはね → "——nem a sua irmã sabe♪" (pausa marcada pelo travessão seguinte).'),
 ('2','_KIFK_0012A','405'): (SUS,'PROPOR','E aí......','すると (narração) → fala do Saori; suspense.'),
 ('2','_KIFK_0032A','168'): (SUS,'PROPOR','O nome que aparecia era......','名前は (narração) → "Ah, é a Ayase."'),
 ('2','_KIFK_0019T','24'): ('FRASE_COMPLETA_SEM_PONTO','PROPOR','Encontrar você num lugar destes......','なんて: exclamação suspensa; a fala seguinte completa ("Que coincidência…").'),
 ('2','_KIFK_0038E','22'): ('CONTINUACAO','MANTER','','わたしの → "Kyou-chan." (continua na caixa seguinte).'),
 ('2','_KIFK_0038E','58'): ('NARRACAO_PARA_FALA','MANTER','','Narração que desemboca na fala seguinte, como no JP.'),
 ('2','_KIFK_0010A','23'): ('CONTINUACAO','MANTER','','→ "que ele não aceita…" (minúscula).'),
 ('2','_BKIR_0010A','338'): ('NARRACAO_PARA_FALA','MANTER','','Narração que desemboca na fala da Kirino, como no JP (桐乃が).'),
 ('2','_IYAM_0002A','165'): ('NARRACAO_PARA_FALA','MANTER','','Idem (指差し → fala da Fate).'),
 ('2','_KIFK_0009A','153'): ('NARRACAO_PARA_FALA','MANTER','','Idem (加奈子は → fala da Kanako).'),
 ('2','_KIFK_0009A','169'): ('NARRACAO_PARA_FALA','MANTER','','Idem (お袋が…が → fala do Kyousuke).'),
 ('2','_KIFK_0018A','49'): ('NARRACAO_PARA_FALA','MANTER','','Idem.'),
 ('2','_KIFK_0015A','99'): ('NARRACAO_PARA_FALA','MANTER','','Idem (…のだが → grito da Kanako).'),
 ('2','_KIFK_0020A','20'): ('CONTINUACAO','MANTER','','→ "quem diria…" (minúscula). Obs.: o JP termina em 。, mas o PT segue na caixa seguinte; aceitável.'),
 ('2','_BKIR_0032A','23'): ('CONTINUACAO','MANTER','','→ "— e virei universitária." (continuação com travessão).'),
 ('2','_EMAN_0030E','176'): (SUS,'PROPOR','......Mas......','……でも → narração; a Kirino deixa a frase no ar.'),
 ('2','_EMAN_0030E','489'): (SUS,'PROPOR','......Mas......','Idem @176.'),
 ('2','_FAYA_0033E','45'): ('ONOMATOPEIA','MANTER','','Respiração ofegante.'),
 ('2','_KIFK_0026A','*'): ('MENSAGEM_CELULAR','MANTER','','Troca de mensagens no celular (cena "Mensagem?"): sem ponto, como em mensagem real e no JP.'),
 ('2','_KIFK_0017A','154'): (CMP,'PROPOR','O Kyousuke-kun é demais!','カッケー (era ｛125｝): exclamação; sem a escala do T-5 perde a ênfase sem pontuação.'),
 ('2','_KIFK_0031A','86'): (CMP,'PROPOR','Você tem irmã, pô!','(era ｛125｝) bronca; a fala seguinte também é exclamativa.'),
 ('2','_KIFK_0035A','60'): (CMP,'PROPOR','Eu te odeio.','(era ｛80｝) frase completa.'),
 ('2','_KIFK_0009A','37'): (CMP,'PROPOR','......Pff... até parece.','(era ｛75｝) frase completa.'),
 ('2','_BKIR_0027A','103'): (SUS,'PROPOR','......Que amizade mais pesada......','(era ｛75｝) ……んだケド: resmungo suspenso.'),
 ('2','_CKUR_0004A','98'): (CMP,'PROPOR','......A mesa digitalizadora.','(era ｛75｝) resposta completa.'),
 ('2','_CKUR_0014A','309'): (CMP,'PROPOR','Não fique olhando muito...... uma roupa tão sem graça.','(era ｛80｝) frase completa.'),
 ('2','_EMAN_0003A','132'): (CMP,'PROPOR','P...... pode.','(era ｛85｝) どーぞ completo.'),
 ('2','_EMAN_0004A','162'): (SUS,'PROPOR','......E, desta vez, só eu e o Kyou-chan......','(era ｛85｝) しかも…だし: frase suspensa.'),
 ('2','_EMAN_0015T','43'): (CMP,'PROPOR','......eu é que tinha que agradecer muito mais.','(era ｛75｝) frase completa (continua caixa anterior).'),
 ('2','_EMAN_0015T','224'): (CMP,'PROPOR','......eu é que tinha que agradecer muito mais.','Idem @43.'),
 ('2','_EMAN_0016A','73'): (CMP,'PROPOR','......Boa noite, Kyou-chan.','(era ｛75｝) frase completa.'),
 ('2','_EMAN_0016A','264'): (CMP,'PROPOR','......Boa noite, Kyou-chan.','Idem @73.'),
 ('2','_FAYA_0009T','84'): (SUS,'PROPOR','......E normalmente você vem logo com assédio......','(era ｛75｝) くせに: resmungo suspenso; resposta "Hm? Disse alguma coisa?".'),
 ('2','_GSEN_0003A','98'): (CMP,'PROPOR','É por isso que não quero!','(era ｛200｝) as duas gritam juntas.'),
 ('2','_GSEN_0004A','112'): (CMP,'PROPOR','O meu irmão é nojento.','(era ｛125｝) frase completa.'),
 ('2','_GSEN_0008A','52'): (CMP,'PROPOR','Mas era um jogo ruim.','(era ｛125｝) frase completa; par com @53.'),
 ('2','_GSEN_0008A','53'): (CMP,'PROPOR','Sim, era um jogo ruim.','(era ｛150｝) par com @52.'),
 ('2','_GSEN_0008A','71'): (CMP,'PROPOR','Dispensamos.','(era ｛150｝) as duas recusam juntas.'),
 ('2','_GSEN_0016A','37'): (CMP,'PROPOR','S...... sou o Makabe.','(era ｛80｝) frase completa.'),
 ('2','_GSEN_0018A','16'): (CMP,'PROPOR','Aquele livro de ilustrações de galge que você queria, eu te empresto qualquer dia.','(era ｛75｝) frase completa.'),
 ('2','_GSEN_0013T','44'): (SUS,'PROPOR','D-desculpa...... não queria falar tão forte......','つもりはなかったんだが: suspensa; resposta "N-não......".'),
 ('2','_GSEN_0023A','51'): ('CONTINUACAO_SEM_MINUSCULA','MANTER','','→ "de quando eu ficava…" (continua; o verbo "me lembra" pede o complemento da caixa seguinte).'),
 ('2','_GSEN_0004A','129'): (INT,'PROPOR','...três horas, pode ser, né, tudo bem, bom, primeiro, antes de a Sena-chan nascer—','O Akagi é cortado (a fala seguinte é "......Nojento, sem dúvida." — reação de outra pessoa). [texto completo no TSV]'),
 ('2','_DSAO_0016A','133'): ('MARCA_AFETIVA','MANTER','','①'),
 ('2','_KIFK_0019T','*'): None,
 ('2','_KIFK_0008A','148'): ('MARCA_AFETIVA','MANTER','','① (fim de cena)'),
 ('2','_LTAM_0002A','292'): ('ONOMATOPEIA','MANTER','','Canto "Meeeru…" (refrão).'),
 ('2','_LTAM_0002A','293'): ('ONOMATOPEIA','MANTER','','Idem.'),
 ('2','_LTAM_0002A','309'): ('ONOMATOPEIA','MANTER','','Idem.'),
 ('2','_KIFK_0026A','64'): None,
 ('2','_BKIR_0025A','43'): ('ONOMATOPEIA','MANTER','','えーっ: interjeição de protesto; aceitável sem marca (opcional "Quêêê!").'),
 ('2','_KIFK_0013A','*'): None,
 ('2','_JDAI_0003A','191'): ('CONTINUACAO_SEM_MINUSCULA','MANTER','','→ "e, ainda por cima…" (continua).'),
 ('2','_JDAI_0003A','465'): ('CONTINUACAO_SEM_MINUSCULA','MANTER','','Idem @191.'),
 ('2','_JDAI_0003A','165'): ('CONTINUACAO_OUTRO','MANTER','','"…juntas. Mas" → "......pra quem ouve isso…": continua após pausa (reticências iniciais).'),
 ('2','_JDAI_0003A','439'): ('CONTINUACAO_OUTRO','MANTER','','Idem @165.'),
 ('2','_JDAI_0007A','206'): ('CONTINUACAO_OUTRO','PROPOR','Acho que é uma atitude admirável, mas......','が: o Daisuke deixa o "mas" no ar e a Kanako o interrompe ("Né? É que…"); sem marca parece truncado.'),
 ('2','_DSAO_0005A','23'): (SUS,'PROPOR','É...... aqui é......','ここって: pergunta suspensa; resposta "Como você pode ver, a minha casa."'),
 ('2','_DSAO_0005A','103'): ('CONTINUACAO_OUTRO','PROPOR','e, pra isso, o melhor é mesmo......','やっぱり: a fala fica no ar (resposta "E-entendi."); o complemento não vem.'),
 ('2','_DSAO_0002A','47'): ('CONTINUACAO','MANTER','','→ "no seu caso…".'),
 ('2','_DSAO_0006A','76'): ('CONTINUACAO_OUTRO','PROPOR','...e eu queria sair em muitos encontros, se possível, mas......','が: suspensa; a resposta é "......Ah." [texto completo no TSV]'),
 ('2','_KIFK_0016A','65'): ('CONTINUACAO_OUTRO','MANTER','','けどぉ: "Pode, mas" → narração; suspensão do JP; opcional "Pode, mas......".'),
 ('2','_KIFK_0029A','109'): ('CONTINUACAO_OUTRO','MANTER','','Idem.'),
 ('2','_KIFK_0030T','45'): ('CONTINUACAO_OUTRO','MANTER','','けどぉ → "Que é isto?" (mostra algo; o "mas" leva ao objeto mostrado).'),
 ('2','_DSAO_0007A','111'): ('CONTINUACAO_OUTRO','MANTER','','→ "......vai ficar tudo bem mesmo?" (continua depois de pausa).'),
 ('2','_DSAO_0007A','57'): ('CONTINUACAO_OUTRO','MANTER','','→ "......sinceramente…" (continua).'),
 ('2','_DSAO_0009A','40'): ('CONTINUACAO_OUTRO','PROPOR','Não tanto quanto a minha irmã, mas......','けれど: aqui a caixa seguinte é do Kyousuke ("A irmã dela não é uma sereia, não?"); a fala fica no ar. (Em _DSAO_0008A@212 o mesmo texto continua com minúscula: manter.)'),
 ('2','_DSAO_0016A','153'): ('CONTINUACAO_OUTRO','MANTER','','→ "a Saori com aquela roupa…" (continua).'),
 ('2','_DSAO_0016A','185'): ('CONTINUACAO_OUTRO','MANTER','','→ "ela ter tirado os óculos…" (continua).'),
 ('2','_DSAO_0018A','86'): ('CONTINUACAO','MANTER','',''),
 ('2','_DSAO_0018A','88'): ('CONTINUACAO','MANTER','',''),
 ('2','_GSEN_0004A','52'): ('CONTINUACAO','MANTER','',''),
 ('2','_GSEN_0008A','65'): ('CONTINUACAO_OUTRO','MANTER','','→ "mas, desta vez…" — a caixa seguinte é do Kyousuke e retoma o "mas" (diálogo encadeado como no JP).'),
 ('2','_GSEN_0016A','77'): ('CONTINUACAO_OUTRO','MANTER','','すけど: suspensão; a Sena retoma.'),
 ('2','_GSEN_0011A','346'): ('CONTINUACAO','MANTER','',''),
 ('2','_BKIR_0029A','344'): ('CONTINUACAO','MANTER','',''),
 ('2','_BKIR_0033A','41'): ('CONTINUACAO_OUTRO','MANTER','','ほら → "Ah, é verdade." (o outro completa).'),
 ('2','_BKIR_0033A','90'): ('CONTINUACAO','MANTER','',''),
 ('2','_KIFK_0000A','40'): ('CONTINUACAO','MANTER','',''),
 ('2','_KIFK_0005A','37'): ('CONTINUACAO','MANTER','',''),
 ('2','_KIFK_0037A','51'): ('CONTINUACAO','MANTER','',''),
 ('2','_KIFK_0037A','53'): ('CONTINUACAO','MANTER','',''),
 ('2','_KIFK_0032A','88'): ('CONTINUACAO','MANTER','',''),
 ('2','_DSAO_0014A','204'): ('CONTINUACAO','MANTER','',''),
 ('2','_DSAO_0014A','307'): ('CONTINUACAO','MANTER','',''),
 ('2','_DSAO_0014A','309'): ('CONTINUACAO_OUTRO','PROPOR','e eu também pareço ter esquecido boa parte daquela época......','し: a enumeração da Kanata fica no ar e o Saori responde ("Verdade, deveras.").'),
 ('2','_DSAO_0015A','324'): ('CONTINUACAO','MANTER','',''),
 ('2','_JDAI_0002A','92'): ('CONTINUACAO','MANTER','',''),
 ('2','_JDAI_0007A','167'): ('CONTINUACAO','MANTER','',''),
 ('2','_JDAI_0007A','175'): ('CONTINUACAO','MANTER','',''),
 ('2','_EMAN_0028A','78'): ('CONTINUACAO','MANTER','',''),
 ('2','_EMAN_0028A','296'): ('CONTINUACAO','MANTER','',''),
 ('2','_EMAN_0025A','213'): ('CONTINUACAO','MANTER','',''),
 ('2','_EMAN_0025A','520'): ('CONTINUACAO','MANTER','',''),
 ('2','_GSEN_0024A','150'): ('ENUMERACAO_INTERROMPIDA','MANTER','','O Akagi enumera e é cortado pelo letreiro "ATAQUE DE AKAGI!" (efeito); o JP também termina sem marca. Opcional: "—".'),
 ('2','_IYAM_0000A','109'): ('CONTINUACAO','MANTER','',''),
 ('2','_BKIR_0012A','61'): ('CONTINUACAO','MANTER','',''),
 ('2','_BKIR_0029A','205'): ('CONTINUACAO','MANTER','',''),
 ('2','_BKIR_0029A','495'): ('CONTINUACAO','MANTER','',''),
 ('2','_BKIR_0029A','573'): ('CONTINUACAO_OUTRO','MANTER','','くやしいけど → "Se a gente não tiver…" (a mesma pessoa continua).'),
 ('2','_BKIR_0030T','23'): ('CONTINUACAO','MANTER','',''),
 ('2','_BKIR_0033A','108'): ('CONTINUACAO','MANTER','',''),
 ('2','_CKUR_0025E','103'): ('CONTINUACAO_OUTRO','MANTER','','が → "......" (pausa); fiel ao JP.'),
 ('2','_DSAO_0000A','65'): ('CONTINUACAO','MANTER','',''),
 ('2','_DSAO_0003T','51'): ('CONTINUACAO','MANTER','',''),
 ('2','_DSAO_0005A','102'): ('CONTINUACAO','MANTER','',''),
 ('2','_DSAO_0006A','30'): ('CONTINUACAO','MANTER','',''),
 ('2','_DSAO_0008A','212'): ('CONTINUACAO','MANTER','',''),
 ('2','_DSAO_0017A','98'): ('CONTINUACAO','MANTER','',''),
 ('2','_DSAO_0027A','272'): ('CONTINUACAO_OUTRO','MANTER','','けどさ → "Ei." (a Kirino chama e continua).'),
 ('2','_DSAO_0027A','290'): ('CONTINUACAO','MANTER','',''),
 ('2','_DSAO_0031A','303'): ('CONTINUACAO','MANTER','',''),
 ('2','_KIFK_0036A','44'): (SUS,'PROPOR','Aliás, a cor do seu cabelo......','髪の色: deixa a frase no ar; a resposta comenta isso.'),
 ('2','_KIFK_0027A','123'): ('CONTINUACAO','MANTER','',''),
 ('1','AKYO_0143T','33'): ('ONOMATOPEIA','MANTER','','Bocejo no fim da fala ("fuaaaaah"), como no JP.'),
 ('1','EMAN_0045A','164'): ('CONTINUACAO_OUTRO','MANTER','','"... mas" → "—\"Ferrou\"." (o pensamento continua na caixa seguinte).'),
 ('2','_EMAN_0016A','170'): ('ONOMATOPEIA','MANTER','','Fala dormindo terminando em "zzz" (すう), como no JP.'),
 ('2','_EMAN_0016A','361'): ('ONOMATOPEIA','MANTER','','Idem @170.'),
 ('2','_GSEN_0011A','279'): ('ONOMATOPEIA','MANTER','','Risada prolongada no fim ("uhihihi…"), como no JP.'),
}
def auto(x):
    pt, nx, jp = x['PT'].rstrip('　 '), x['PT_seguinte'], x['JP']
    n = re.sub(r'^[\s.…—─"“\'「]+', '', nx)
    if n[:1].islower(): return ('CONTINUACAO','MANTER','','A caixa seguinte continua a frase (começa com minúscula).')
    if re.search(r'[①♪]$', pt): return ('MARCA_AFETIVA','MANTER','','Termina em ① ou ♪, que funcionam como pontuação final (como no JP).')
    if re.search(r'(k+|ω.*|Д.*ﾉ|\)[^ ]*)$', pt) and re.search(r'[ｗω]|Д', jp): return ('RISO_EMOTICON','MANTER','','Risada de internet (k/kk/kkk) ou emoticon como fecho, como no JP (regra de 19/10).')
    if pt.startswith('DE: ') or pt == 'BAD END' or (pt.startswith('—') and re.match(r'^――[^\s]+$', jp)) or pt.startswith('—Do curso') or 'professora Kuroneko' in pt:
        return ('ROTULO_CITACAO','MANTER','','Cabeçalho, rótulo ou autoria de citação.')
    w = re.sub(r'[.…\-~～]', ' ', pt).split()
    if len(w) <= 3 and re.search(r'(.)\1\1|^(z+|ha+|hi+|fu|pf+|ua+|gu|ugh|ngh|hia|ah|uia|ga|ki|ky)', pt.lower().lstrip('.— ')):
        return ('ONOMATOPEIA','MANTER','','Onomatopeia/interjeição, igual ao JP.')
    return None
sys.path.insert(0, str(R/'ferramentas')); import tradfile
fora = {(x['CENA'], x['IDX']) for x in csv.DictReader(open(R/'traducao/disco1/auditoria_fidelidade/ocorrencias.tsv', encoding='utf-8'), delimiter='\t') if 'FORA' in x['ESTADO']}
_nt = {}
def reserva(d, c, i):
    if d == '1': return 'D1 FORA DO ESCOPO (conferência externa)' if (c, i) in fora else ''
    if c not in _nt: _nt[c] = {str(e.idx): e.nt or '' for e in tradfile.parse(R/f'traducao/disco2/cenas/{c}.txt')[1]}
    m = re.search(r'grupo: (G[23])', _nt[c].get(i, ''))
    return f'D2 A6 {m.group(1)}' if m else ''
out = []
for x in rows:
    k = (x['disco'], x['cena'], x['idx'])
    dec = D.get(k) or D.get((x['disco'], x['cena'], '*')) or auto(x)
    if dec is None: dec = ('NAO_CLASSIFICADO','REVISAR','','')
    cat, ac, prop, js = dec
    if prop.startswith('...') and len(prop) < len(x['PT']) and '[texto completo no TSV]' in js:
        # proposta = PT atual + marca
        prop = x['PT'].rstrip() + ('—' if cat == INT else '......')
        js = js.replace(' [texto completo no TSV]', '')
    out.append([x['disco'], x['cena'], x['idx'], x['locutor'], x['JP'], x['PT'], x['PT_seguinte'], cat, ac, prop, js, reserva(x['disco'], x['cena'], x['idx'])])
with open(A/'etapa2/PONTUACAO_FINAL_CLASSIFICADA.tsv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', quoting=csv.QUOTE_MINIMAL)
    w.writerow(['disco','cena','idx','locutor','JP','PT_atual','PT_caixa_seguinte','categoria','acao','PT_proposto','justificativa','reserva_revisao'])
    w.writerows(out)
import collections
c = collections.Counter((r[7], r[8]) for r in out)
for k, v in sorted(c.items()): print(k, v)
print('total', len(out), 'PROPOR', sum(1 for r in out if r[8]=='PROPOR'), 'REVISAR', sum(1 for r in out if r[8]=='REVISAR'))
for r in out:
    if r[8]=='REVISAR': print('  ', r[0], r[1], r[2], r[5][-70:], '»', r[6][:40])
