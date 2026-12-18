#!/usr/bin/env python3
"""Gera REVISAO_FINAL_303_07NOV/ (arquivos A–E). Só lê os arquivos oficiais; grava só na pasta nova."""
import csv, re, sys, os, json, hashlib
from pathlib import Path
from collections import Counter

ROOT = Path('/home/mike/Documentos/Oreimo')
D2 = ROOT / 'traducao/disco2'
AUD = D2 / 'auditoria_pre_integracao'
OUT = AUD / 'REVISAO_FINAL_303_07NOV'
sys.path.insert(0, str(ROOT / 'ferramentas'))
from oreimo_core.fontmap import ADVANCE  # noqa

csv.field_size_limit(10**9)
def rd(p):
    with open(p, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))

def wr(p, cab, rows):
    for r in rows:
        for c in cab:
            v = str(r.get(c, ''))
            assert '\t' not in v and '\n' not in v, (p, c, v[:60])
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write('\t'.join(cab) + '\n')
        for r in rows:
            f.write('\t'.join(str(r.get(c, '')) for c in cab) + '\n')

if OUT.exists():
    sys.exit(f'{OUT} já existe: não sobrescrever (usar sufixo novo)')

TRAB_P = D2 / 'humana/TRADUCOES_CONSOLIDADAS_DISCO2_2610_TRABALHO_07NOV.tsv'
T = rd(TRAB_P)
TK = {(r['cena'], r['idx']): r for r in T}
COB = {(r['cena'], r['idx']): r for r in rd(AUD / 'COBERTURA_AUDITORIA.tsv')}
PEND = rd(AUD / 'execucao_07nov/lotes_trabalho/revisao_pendente_revisor_humano.tsv')
K303 = [(r['cena'], r['idx'], r['origem'], r['fontes_revisao']) for r in PEND if r['conjunto'] == '2610']
K6 = [(r['cena'], r['idx'], r['fontes_revisao']) for r in PEND if r['conjunto'] != '2610']
assert len(K303) == 303 and len(set((c, i) for c, i, *_ in K303)) == 303
assert len(K6) == 6

# ---- conferência independente das 303 pelos registros de revisão (não por observacoes) ----
RF = rd(AUD / 'REVISAO_FINAL_1122.tsv'); RS = rd(AUD / 'REVISAO_SEMANTICA.tsv')
rev = {(r['cena'], r['idx']) for r in RF if r['revisada_jp_pt'] == 'SIM'}
rev |= {(r['cena'], r['idx']) for r in RS if r['conjunto'] == '2610' and r['resultado'] not in ('NÃO ANALISADA', 'FORA-ESCOPO', '')}
sem = {k for k in TK if k not in rev}
assert sem == {(c, i) for c, i, *_ in K303}, 'lista de pendentes diverge dos registros de revisão'

# ---- verificação técnica (códigos, marcadores, glifos) — não avalia conteúdo ----
COD = re.compile(r'｛(\d+)：([^｛｝]*)｝')
def tecnica(jp, pt, cob=None):
    p = []
    if not pt.strip(): p.append('PT VAZIO')
    if pt != pt.strip(): p.append('espaço nas pontas')
    if '  ' in pt: p.append('espaço duplo')
    falta = sorted({ch for ch in pt if ch not in ADVANCE and ch not in ' '})
    if falta: p.append('glifos fora da fonte: ' + ''.join(falta))
    if pt.count('｛') != pt.count('｝') or len(COD.findall(pt)) != pt.count('｛'):
        p.append('código ｛N：…｝ malformado')
    for m in ('①',):
        if jp.count(m) != pt.count(m): p.append(f'{m}: JP {jp.count(m)} × PT {pt.count(m)}')
    if bool(COD.search(jp)) != bool(COD.search(pt)): p.append('código ｛N：｝ presente só em um dos lados')
    if '"' in pt and pt.startswith('"') and pt.endswith('"') and pt.count('"') == 2: p.append('possível escape CSV')
    s = 'OK (códigos, marcadores e glifos)' if not p else 'ATENÇÃO: ' + '; '.join(p)
    if cob:
        s += f" | auditoria 07/11: estrutural={cob['validacao_estrutural']}; apresentação={cob['apresentacao']}"
    return s

# ---- motivo por cena (por que a revisão de conteúdo não foi feita pelo Claude) ----
SEN = 'Sena (kouhai do Kyousuke, 1º ano do colegial — personagens.tsv)'
DESC = {
 '_CKUR_0000A': 'comentários sobre o corpo/seios da Hinata (aluna do primário — personagens.tsv) e da Kuroneko (kouhai do colegial)',
 '_CKUR_0014A': 'olhar para o decote da Kuroneko (kouhai do colegial — personagens.tsv)',
 '_CKUR_0015A': 'afrodisíaco posto na bebida da Kuroneko (kouhai do colegial — personagens.tsv)',
 '_CKUR_0016T': 'continuação do afrodisíaco dado à Kuroneko (colegial)',
 '_CKUR_0017A': 'efeito do afrodisíaco na Kuroneko (colegial); sugestão de tirar a roupa',
 '_CKUR_0017B': 'efeito do afrodisíaco na Kuroneko (colegial), do ponto de vista dela',
 '_CKUR_0018A': 'Kuroneko (colegial) sob afrodisíaco, de toalha, seduzindo o Kyousuke',
 '_CKUR_0018B': 'Kuroneko (colegial) sob afrodisíaco, de toalha, seduzindo o Kyousuke (variante)',
 '_CKUR_0020T': 'corpo da Kuroneko (colegial) e desejo sexual, desdobramento do afrodisíaco',
 '_DSAO_0008A': 'medidas e seios da Saori (recém-entrada no colegial — _DSAO_0008A @152)',
 '_DSAO_0009A': 'corpo da Saori (colegial) exposto (pintas no peito)',
 '_DSAO_0012A': 'pintas no peito da Saori (colegial)',
 '_DSAO_0017A': 'biquíni/corpo da Saori (colegial)',
 '_DSAO_0031A': 'perguntas sobre medidas e pintas no seio da Saori (colegial)',
 '_EMAN_0027A': 'nudez da Manami (colegial; vista na infância) tratada como えっち',
 '_FAYA_0000A': 'sensualidade da Ayase (aluna do fundamental — personagens.tsv)',
 '_FAYA_0002A': 'insinuação de sexo com a namorada, Ayase (fundamental)',
 '_FAYA_0006G': 'Ayase (fundamental) em fantasia reveladora, fotografada',
 '_FAYA_0019A': 'intenção sexual com a Ayase (fundamental)',
 '_FAYA_0021B': 'insinuação de sexo com a Ayase (fundamental), incentivada pela Kanako (fundamental)',
 '_FAYA_0022A': 'insinuação de sexo com a Ayase (fundamental)',
 '_FAYA_0027A': 'passar óleo na Ayase (fundamental), gemidos e desejo do Kyousuke',
 '_FAYA_0029A': 'convite sexual da Ayase (fundamental)',
 '_FAYA_0030A': 'desejo sexual em relação à Ayase (fundamental)',
 '_FAYA_0031E': 'desejo sexual em relação à Ayase (fundamental)',
 '_FAYA_0032A': 'convite sexual da Ayase (fundamental)',
 '_JDAI_0006A': 'definição de "shota": menino como objeto de desejo de adulto',
 '_KIFK_0002A': 'intenção sexual com a Kanako (fundamental — personagens.tsv)',
 '_KIFK_0003A': 'intenção sexual com a Kanako (fundamental)',
 '_KIFK_0004A': 'referência a ato sexual com a Kanako (fundamental)',
 '_KIFK_0006T': '"lolicon" em relação à Kanako (fundamental)',
 '_KIFK_0007A': '"lolicon" em relação à Kanako (fundamental)',
 '_KIFK_0021A': 'olhar sexual / ato sexual com a Kanako (fundamental)',
 '_KIFK_0022A': 'contato sexual com a Kanako (fundamental)',
 '_KIFK_0023A': 'contato físico íntimo na cama com a Kanako (fundamental)',
 '_KIFK_0030T': 'duplo sentido sexual com a Kanako (fundamental)',
 '_KIFK_0031A': 'material erótico "loli" ligado à Kanako (fundamental)',
 '_LTAM_0000A': 'desejo da Kirino pela Hinata (primário) e Tamaki (criança pequena — personagens.tsv)',
 '_LTAM_0001A': 'desejo da Kirino pela Tamaki (criança pequena) e Hinata (primário)',
 '_LTAM_0002A': 'insinuação sexual com a Tamaki (criança pequena)',
 '_LTAM_0003A': 'insinuação sexual com a Tamaki (criança pequena); "lolicon"',
}
GSEN_BL = {'_GSEN_0002A', '_GSEN_0008A', '_GSEN_0009T', '_GSEN_0016A', '_GSEN_0022A', '_GSEN_0012A', '_GSEN_0013T'}
def motivo(cena):
    if cena in DESC: return DESC[cena]
    if cena.startswith('_GSEN_'):
        if cena in GSEN_BL:
            return 'fantasias BL sexuais da Sena (colegial) com colegas do colegial (Makabe, 2º ano; Akagi; presidente do clube)'
        if cena in ('_GSEN_0003A', '_GSEN_0011A', '_GSEN_0007A'):
            return f'seios da {SEN} e fantasias BL sexuais com colegas do colegial (inclusive violência sexual)'
        return f'seios da {SEN} ("contagem regressiva dos peitos")'
    raise KeyError(cena)

NAO_FEITA = ('Revisão JP×PT NÃO feita pelo Claude: o conteúdo sexualiza personagem menor de idade ({m}). '
             'Avaliar ou reescrever esse texto seria produzir conteúdo sexual com menor; é limite do Claude, não falta '
             'de dados. PT preservado sem nenhuma alteração; encaminhar ao revisor humano de japonês.')
SEM_CONSULTA = 'nenhuma (revisão de conteúdo não realizada); PPSSPP não aberto'

OUT.mkdir(parents=True)

# ---- A. 303 ----
A_CAB = ['cena', 'idx', 'jp', 'pt_anterior', 'pt_recomendado', 'resultado', 'justificativa', 'evidencia_contextual',
         'consulta_audio_ou_jogo', 'origem', 'registro_anterior', 'verificacao_tecnica']
A = []
for c, i, o, fr in sorted(K303, key=lambda x: (x[0], int(x[1]))):
    r = TK[(c, i)]
    A.append(dict(cena=c, idx=i, jp=r['jp'], pt_anterior=r['pt-br'], pt_recomendado=r['pt-br'],
                  resultado='REVISAO_HUMANA_NECESSARIA', justificativa=NAO_FEITA.format(m=motivo(c)),
                  evidencia_contextual=f"falante: {r['falante']}; cena lida pelo Claude só para classificar o conteúdo",
                  consulta_audio_ou_jogo=SEM_CONSULTA, origem=o, registro_anterior=fr,
                  verificacao_tecnica=tecnica(r['jp'], r['pt-br'], COB.get((c, i)))))
wr(OUT / 'RESULTADO_REVISAO_303.tsv', A_CAB, A)

# ---- B. 6 antigas (PT nas cenas oficiais; só leitura) ----
def bloco(cena, idx):
    cur = None; d = {}
    for ln in (D2 / 'cenas' / f'{cena}.txt').read_text(encoding='utf-8').split('\n'):
        m = re.match(r'^@(\d+)\s*(.*)', ln)
        if m:
            if cur == idx: break
            cur = m.group(1); d = {'hdr': m.group(2)}; continue
        if cur == idx and len(ln) > 3 and ln[2] == ':':
            d[ln[:2]] = ln[3:].strip()
    return d
M6 = {'_GSEN_0029E': f'ameaça de apalpar os seios da {SEN}',
      '_DSAO_0005A': 'insinuação sexual com a Saori (colegial — _DSAO_0008A @152)',
      '_DSAO_0006A': 'insinuação sexual com a Saori (colegial)'}
B = []
for c, i, fr in sorted(K6, key=lambda x: (x[0], int(x[1]))):
    b = bloco(c, i); loc = re.search(r'locutor=(\S+)', b['hdr']).group(1)
    B.append(dict(cena=c, idx=i, jp=b['JP'], pt_anterior=b['PT'], pt_recomendado=b['PT'],
                  resultado='REVISAO_HUMANA_NECESSARIA', justificativa=NAO_FEITA.format(m=M6[c]),
                  evidencia_contextual=f'locutor (cena): {loc}; PT e ST:{b.get("ST","")} lidos do arquivo de cena (não alterado)',
                  consulta_audio_ou_jogo=SEM_CONSULTA, origem='438 (PT já na cena)', registro_anterior=fr,
                  verificacao_tecnica=tecnica(b['JP'], b['PT'])))
wr(OUT / 'RESULTADO_REVISAO_6_ANTIGAS.tsv', A_CAB, B)

# ---- C. 18 decisões ----
DEC = rd(AUD / 'DECISOES_PENDENTES_07NOV.tsv')
AUDIO = ('áudio JP de _FAYA_0028A extraído (voice.awb da ISO JP Disco 2; msg_id = índice AWB, confirmado pelo tamanho '
         'dos .wav.vol F_WA_0000–0003 do voicepack da cena): @54 id10752, @56 id10753, @61 id10754, @73 id10755. '
         'F0 mediana 381/410/288/372 Hz (P10–P90 172–471) × Ayase 410–457 Hz e Kyousuke 203 Hz no mesmo método → voz '
         'feminina. EN: "she". WAV em build/audio_conferencia/FAYA_0028A_0{54,56,61,73}_tenin.wav')
R = {  # (cena, idx): (pt_proposto, necessidade, motivo, duvida, contexto, consulta)
 ('_BKIR_0026A', '156'): ('E você é criança mesmo.', 'RECOMENDADA',
   '実際 em fim de frase = "de fato/realmente" (reforça 子どもだろう). "na prática" = "praticamente, em termos práticos": sugere que ela só "funciona como" criança. A versão da cópia é a fiel.',
   'não', '@155 Kirino: 子ども扱いしないでよ！ → @156 Kyousuke 子どもだろう、実際 → @157 そして俺もまた、子どもだ。', 'texto (JP/EN/cena)'),
 ('_CKUR_0000A', '139'): ('......Você quer ver tanto assim?', 'OPCIONAL',
   'Mesmo sentido nas duas; "Quer tanto assim ver?" é gramatical mas pouco natural. Preferência de naturalidade, não de fidelidade. A cópia já tem a forma natural.',
   'não', '@136 わざわざ、水着になる必要はないでしょう → @139 ……そんなに見たいの？ → @142 そんなに私の水着姿がみたいの', 'texto'),
 ('_GSEN_0009T', '184'): ('Com os olhos brilhando, a Sena começou a contar em detalhes o que o protagonista (＝ Makabe-kun) ia sofrer.', 'NECESSÁRIA',
   'Técnica: "=" (U+003D) NÃO está na tabela de glifos da fonte do jogo (oreimo_core.fontmap.ADVANCE, conferido nesta sessão); "＝" (U+FF1D, avanço 18) está e é o caractere do JP. Sentido idêntico. Já aplicada na cópia. Observação: o JP não tem espaço depois de ＝ (（＝真壁くん）); o espaço do PT é inofensivo e não foi conferido visualmente; não alterado.',
   'não (aparência do espaço depois de ＝ só no PPSSPP)', 'narração depois da fala @183 da Sena', 'fonte do jogo (fontmap)'),
 ('_GSEN_0025A', '70'): ('Você, depois de ficar de chamego com a Sena-chan e se despedir, ficou aí sozinho remoendo as coisas e imaginando...', 'NECESSÁRIA',
   'Erro lexical: "meliante" = criminoso/malandro; イチャイチャ = trocar carinhos, namorico. "ficar de chamego" é fiel e natural. A conferência do Claude se limita a essa palavra (o resto da fala já estava na revisão 1122).',
   'não', '@69 Akagi vigiou o Kyousuke → @70 acusação → @71 citação', 'texto'),
 ('_FAYA_0000A', '140'): ('Não pode. Se eu não me apressar, vou ter menos tempo pra ficar com você, Onii-san.', 'NÃO RECOMENDADA (manter o PT atual)',
   'Sugestão "a gente" não procede: @133 Ayase あ、荷物持ってこなきゃ (ela é que precisa pegar as coisas) e @134 Kyousuke そんなに急ぐことないだろ (fala para ela) → o sujeito omitido de 急がないと é a Ayase. EN idem ("If I don\'t hurry"). "a gente" mudaria quem age.',
   'não', '@133 → @134 → @140 → @141 そ、そうか', 'texto'),
 ('_FAYA_0006G', '38'): ('E pelo menos metade era desejo meu mesmo...', 'NECESSÁRIA',
   'Erro de significado na versão antiga: 少なくとも半分 = "pelo menos metade" (dá a entender que podia ser mais); "a outra metade" (do EN) apaga 少なくとも e a graça em resposta a 冗談半分 (@37). A cópia já tem a forma fiel.',
   'não', '@36 Ayase さっきまであんなに着せたがってたくせに → @37 冗談半分というか → @38', 'texto'),
 ('_FAYA_0014A', '32'): ('Hum, só estou fazendo isso a contragosto porque você pediu, Onii-san, viu? Eu sou uma garota séria......', 'NECESSÁRIA',
   'Confirmado no contexto: わたしは、真面目なんですから afirma o caráter da Ayase (sou uma moça séria/direita, não faço isso à toa), e é a justificativa de 仕方なく (só porque ele pediu). "Estou levando isto a sério" (do EN) muda o sentido. Antes, @24 ela reprova o entusiasmo dele (こういう時ばっかり生き生きしてる). Já aplicada na cópia.',
   'não', '@22 お願いします → @24 → @26 (colo) → @32 → @36 suspiro resignado', 'texto'),
 ('_FAYA_0028A', '69'): ('Ao ouvir o que a vendedora disse, a Ayase de repente enganchou o braço no meu—', 'RECOMENDADA (aplicada na cópia nova)',
   '店員 não marca gênero no texto; 仲がいいねぇ / 兄妹かい？ / おや、これは失礼 indicam pessoa mais velha, não gênero. O áudio JP das 4 falas do 店員 tem voz feminina (F0 na faixa da Ayase, o dobro da do Kyousuke) e o EN diz "she". Uniformizar no feminino: @55 (na cena; proposta separada), @69, @74.',
   'baixa: medição automática de F0; confirmar de ouvido nos 4 WAV', '@54 いらっしゃい, @55 narração (cena: "o vendedor"), @56, @61 兄妹かい？, @69, @73 おや、これは失礼, @74', AUDIO),
 ('_FAYA_0028A', '74'): ('Vendo a gente assim, a expressão da vendedora passou de "que fofos" para "que melação", e ela se recolheu pro fundo da loja.', 'RECOMENDADA (aplicada na cópia nova)',
   'Mesmo caso de @69: "do vendedor… ele" → "da vendedora… ela". Resto do texto inalterado.',
   'baixa: idem @69', 'idem @69', AUDIO),
 ('_LTAM_0002A', '383'): ('Vamos dar um beijinho①', 'RECOMENDADA (manter o PT da cópia)',
   'ちゅー é a palavra infantil para beijo, na fala da Tamaki (criança pequena) numa brincadeira de casinha. "beijinho" mantém o registro infantil; "Vamos nos beijar" soa adulto e romântico. A avaliação se limita a esta escolha de registro da fala da criança, que é inocente em si; as unidades seguintes da cena que fazem insinuação (@401–@404, @439–@440) estão entre as 303 e não foram avaliadas.',
   'não', '@372 じゃあ、俺たち夫婦だな → @380 おとーさん → @381 → @383 → @387 はああ！？ → @397 さすがに、するわけにはいかんよな', 'texto'),
 ('_LTAM_0002A', '395'): ('Vamos dar um beijinho①', 'RECOMENDADA (manter o PT da cópia)',
   'Repetição de @383 (mesmo JP); mesma solução, por coerência.', 'não', '@389 い、いま……なんて？ → @395 → @396 ……えっと', 'texto'),
 ('_KIFK_0012A', '382'): ('Então o coração da Kuroneko-shi foi engolido pelas trevas por culpa do Kyousuke-shi, deveras.', 'OPCIONAL (só tirar o "......" inicial); a forma interrogativa NÃO é recomendada',
   'Sem ？ no JP, 〜だったでござるか é constatação ("então foi isso"), e o "Então" do PT a traduz bem; a interrogativa não fica mais próxima. Kyousuke responde やっぱそうかな, que combina com a constatação. O único acréscimo real é o "......" inicial (o JP não tem; o "……" está em @381). "deveras" = tique ござる da Saori (GLOSSARIO).',
   'não', '@380 Kyousuke conta a briga → @381 ……ふうむ、成程 → @382 → @383 ……やっぱそうかな → @384 ええ、間違いありませんな', 'texto'),
 ('_KIFK_0021A', '70'): ('Pensei que queria gostar mais dela.', 'OPCIONAL (as duas são fiéis)',
   'もっとあいつのことを、好きになりたいと思った: "Pensei que queria gostar mais dela" (versão original) e "Pensei: quero gostar mais dela" (cópia atual) são fiéis e corretas. A mudança da revisão 1122 foi de estilo; pela regra de não reescrever texto bom por estilo, há leve preferência pela original, mais natural na narração. "dela" tem base (あいつ = a namorada, @66–@69). Não aplicada na cópia nova.',
   'não', '@66–@67 narração sobre ela → @69 一気に関係が進展しすぎた → @70', 'texto'),
 ('_KIFK_0022A', '98'): ('Quando foi que você beijou a mãe pela primeira vez?', 'RECOMENDADA (não aplicada: está na lista de estilísticas)',
   'Melhora a fidelidade: o JP de @98 não tem vocativo; o 親父さあ está em @97, já traduzido "Pai, sabe......". O "Pai," de @98 é acréscimo e repete o vocativo na caixa seguinte. Destinatário confirmado (@108/@120: o pai responde).',
   'não', '@97 親父さあ → @98 → @101 ブッ → @108 親になにを聞いとるんだ', 'texto'),
 ('_CKUR_0000A', '330'): ('Eu queria ver a Kuroneko usando roupa normal também, como hoje,＿...... brincadeira.', 'OPCIONAL (exige alterar a cena)',
   'なんてね = recuo brincalhão/envergonhado ("brincadeira", "ou algo assim"); "só isso" = "é só isso", sem o recuo. Melhora a nuance; não é erro grave. "como hoje" deixa implícito 水着 (a roupa de banho de hoje), recuperável pelo contexto da cena de praia; aceitável.',
   'não', '@329 いや、まあ…… → @330 → @331 まあ、ゴスロリの黒猫ももちろん可愛いんだけどさ！', 'texto'),
 ('_CKUR_0003A', '197'): ('Gosto desse seu lado também, sabia?', 'RECOMENDADA (exige alterar a cena)',
   'Em あなたのそういうところも、私は好きよ, o も recai sobre "esse seu lado" (além de outros lados dele). "Eu também gosto" tende a ser lido como "eu, assim como outra pessoa". A proposta tira a ambiguidade sem acrescentar nada.',
   'não', '@195 あなたが情けないのは、今に始まったことではないし → @197 → @198 っ！？ → @204 照れてるの？', 'texto'),
 ('_CKUR_0013A', '137'): ('Afinal~, você desistiu do beijo porque não queria que a Ruri-nee deixasse de gostar de você, né~?', 'RECOMENDADA (exige alterar a cena)',
   '嫌われたくない = não querer ser malquisto, perder o afeto dela; "ficasse brava" troca isso por raiva passageira. Correção fiel, mesmo registro da Hinata (~ alongado mantido).',
   'não', '@134 ビビってるよね → @137 → @138 そ、そりゃあ…… → @144 恋する乙女よりも繊細', 'texto'),
 ('_DSAO_0019A', '124'): ('Diga com mais sinceridade, tipo "eu amo a minha mana①".', 'NECESSÁRIA (exige alterar a cena)',
   'Kaori é a irmã MAIS VELHA (お姉ちゃん). Em PT-BR, "maninha" é lida como irmã mais nova: a frase ficaria dizendo que a Saori ama a irmã caçula. "mana" segue o padrão do D2 para お姉ちゃん (_CKUR_0023A @62) e é neutra quanto à idade. Alternativa igualmente fiel: "irmãzona".',
   'escolha entre "mana" e "irmãzona" (as duas corrigem)', '@114 久しぶりに会った姉 → @122 Saori → @124 → @126 そのような気持ちは…存在しません', 'texto'),
}
C_CAB = ['conjunto', 'cena', 'idx', 'origem', 'classificacao_original', 'jp', 'contexto', 'pt_atual', 'pt_outra_versao',
         'pt_proposto', 'recomendacao_final', 'motivo', 'duvida_restante', 'consulta_audio_ou_jogo',
         'aplicada_em_REVISAO_NOVA', 'onde_aplicar', 'aprovacao_mike']
C = []
for d in DEC:
    k = (d['cena'], d['idx']); pp, nec, mot, duv, ctx, cons = R[k]
    mot = mot.replace('お姉ちangle', 'お姉ちゃん')
    na_cena = d['conjunto'] == '438'
    aplic = 'SIM' if k in (('_FAYA_0028A', '69'), ('_FAYA_0028A', '74')) else (
        'já estava na TRABALHO_07NOV' if (not na_cena and TK[k]['pt-br'] == pp) else 'NÃO')
    C.append(dict(conjunto=d['conjunto'], cena=d['cena'], idx=d['idx'], origem=d['origem'],
                  classificacao_original=d['classificacao'], jp=d['jp'], contexto=ctx, pt_atual=d['pt_atual_auditado'],
                  pt_outra_versao=d['pt_outra_versao'], pt_proposto=pp, recomendacao_final=nec, motivo=mot,
                  duvida_restante=duv, consulta_audio_ou_jogo=cons, aplicada_em_REVISAO_NOVA=aplic if not na_cena else 'NÃO (PT na cena; proposta separada)',
                  onde_aplicar=('arquivo de cena (traducao/disco2/cenas) — só com autorização' if na_cena else 'consolidado 2610'),
                  aprovacao_mike='PENDENTE'))
    if not na_cena: assert TK[k]['jp'] == d['jp'], k
assert len(C) == 18
wr(OUT / 'RESULTADO_18_DECISOES.tsv', C_CAB, C)

# ---- D. correções confirmadas (cada chave uma vez) ----
D_CAB = ['cena', 'idx', 'conjunto', 'tipo', 'jp', 'pt_anterior', 'pt_corrigido', 'justificativa', 'situacao']
DD = []
CONF = [('_GSEN_0025A', '70', 'significado'), ('_FAYA_0006G', '38', 'significado'), ('_FAYA_0014A', '32', 'significado'),
        ('_GSEN_0009T', '184', 'técnica'), ('_BKIR_0026A', '156', 'nuance'), ('_LTAM_0002A', '383', 'registro'),
        ('_LTAM_0002A', '395', 'registro'), ('_FAYA_0028A', '69', 'referente (gênero, por áudio)'),
        ('_FAYA_0028A', '74', 'referente (gênero, por áudio)'), ('_DSAO_0019A', '124', 'significado (relação familiar)'),
        ('_CKUR_0003A', '197', 'nuance'), ('_CKUR_0013A', '137', 'nuance')]
Cd = {(c['cena'], c['idx']): c for c in C}
for cena, idx, tipo in CONF:
    c = Cd[(cena, idx)]
    ant = c['pt_outra_versao'] if c['aplicada_em_REVISAO_NOVA'].startswith('já') else c['pt_atual']
    sit = {'SIM': 'aplicada em REVISAO_NOVA (nova nesta sessão)',
           'já estava na TRABALHO_07NOV': 'já presente na TRABALHO_07NOV; mantida em REVISAO_NOVA; aguarda aprovação'}.get(
        c['aplicada_em_REVISAO_NOVA'], 'proposta para a cena; não aplicada (PT na cena oficial)')
    DD.append(dict(cena=cena, idx=idx, conjunto=c['conjunto'], tipo=tipo, jp=c['jp'], pt_anterior=ant,
                   pt_corrigido=c['pt_proposto'], justificativa=c['motivo'], situacao=sit))
# @55 de _FAYA_0028A (PT já na cena): proposta ligada a @69/@74
b55 = bloco('_FAYA_0028A', '55')
DD.append(dict(cena='_FAYA_0028A', idx='55', conjunto='cena (fora das 2610)', tipo='referente (gênero, por áudio)',
               jp=b55['JP'], pt_anterior=b55['PT'], pt_corrigido=b55['PT'].replace('o vendedor', 'a vendedora'),
               justificativa='Mesmo 店員 de @54–@74; voz feminina no áudio JP (ver @69). Aplicar junto com @69/@74, para a cena não ficar com os dois gêneros.',
               situacao='proposta para a cena; não aplicada (PT na cena oficial)'))
assert DD[-1]['pt_corrigido'] != DD[-1]['pt_anterior']
wr(OUT / 'CORRECOES_CONFIRMADAS.tsv', D_CAB, DD)

# ---- E. cópia nova do consolidado: só @69/@74 de _FAYA_0028A mudam ----
MUDA = {('_FAYA_0028A', '69'): Cd[('_FAYA_0028A', '69')]['pt_proposto'],
        ('_FAYA_0028A', '74'): Cd[('_FAYA_0028A', '74')]['pt_proposto']}
raw = TRAB_P.read_bytes().decode('utf-8')
lines = raw.split('\n'); cab = lines[0].split('\t'); ipt = cab.index('pt-br')
novas = [lines[0]]; feitas = 0
for ln in lines[1:]:
    if not ln: novas.append(ln); continue
    f = ln.split('\t'); k = (f[0], f[1])
    if k in MUDA:
        assert f[ipt] == Cd[k]['pt_atual'], k
        f[ipt] = MUDA[k]; feitas += 1
    novas.append('\t'.join(f))
assert feitas == 2
(OUT / 'TRADUCOES_CONSOLIDADAS_DISCO2_2610_REVISAO_NOVA.tsv').write_bytes('\n'.join(novas).encode('utf-8'))

print('A', len(A), Counter(r['verificacao_tecnica'].split(' |')[0][:9] for r in A))
print('B', len(B), [r['verificacao_tecnica'][:40] for r in B])
print('C', len(C), Counter(r['recomendacao_final'].split(' ')[0] for r in C))
print('D', len(DD)); print('E alteradas', feitas)
