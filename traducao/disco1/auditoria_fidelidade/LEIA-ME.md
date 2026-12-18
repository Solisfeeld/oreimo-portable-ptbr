# Auditoria de fidelidade do Disco 1 (JP × PT publicado)

Iniciada em 06/11/2026. **Só leitura**: as cenas `traducao/disco1/cenas/` são o texto publicado (nenhuma foi modificada
depois da ISO de 01/11; a reconstrução sai byte a byte igual à ISO entregue). A ISO `entrega/Oreimo_Disco1_PTBR.iso`
(md5 53eab2987b900657fc51d702f92518aa) foi conferida antes e depois e não foi tocada.

## Arquivos
- `registro_auditoria.tsv` — uma linha por unidade (18.852): `estado`, `lote`, `classificacao`, `nota`. É a medida exata
  da abrangência.
- `ocorrencias.tsv` — linhas CONFIRMADA / SUSPEITA / FORA DO ESCOPO com CENA, IDX, JP, EN, ES, PT_ATUAL, MOTIVO,
  FALANTE, OUVINTE, CONTEXTO, CLASSIFICACAO, ESTADO, PT_CORRIGIDO (+ ALINHAMENTO_EN/ES, LOTE). `PT_CORRIGIDO` já
  preenchido é preservado quando o arquivo é regerado.
- `lotes/NNN_*.py` — cada lote de revisão (o que foi lido, o que se concluiu).
- `PROMPT_PARA_OUTRA_IA_DISCO1.md` — instruções para a conferência externa.
- Ferramenta: `ferramentas/auditoria_disco1.py` (`iniciar`, `ler CENA…`, `aplicar LOTE.py`, `ocorrencias`, `resumo`).

## Estados
- `NÃO EXAMINADA`
- `VERIFICADA`: JP e PT lidos inteiros e comparados, com as falas vizinhas quando necessário. A unidade é fiel; adaptação
  natural e compactação sem perda contam como fiéis.
- `CONFIRMADA`: divergência comprovada.
- `SUSPEITA — REVISÃO NECESSÁRIA`
- `FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA`: romance, intimidade ou sexualidade com personagem menor, ou romance
  entre irmãos. No Disco 1, todas as heroínas são menores e a rota da Kirino é de irmãos. O Claude não faz análise
  semântica nem propõe correção nessas unidades: faz só uma triagem mecânica, registrada em `nota`/`MOTIVO`. Exemplo: "JP
  tem キス; PT NÃO contém equivalente esperado". A triagem indica onde olhar e não é conclusão.

## Situação final em 06/11 (lotes 001–112; cobertura completa)
| estado | unidades |
|---|---|
| VERIFICADA (JP e PT lidos inteiros e comparados; fiel) | 14.749 |
| FORA DO ESCOPO DO CLAUDE — CONFERÊNCIA EXTERNA | 4.095 |
| CONFIRMADA | 7 |
| SUSPEITA — REVISÃO NECESSÁRIA | 1 |
| NÃO EXAMINADA | 0 |
| **total** | **18.852** |

Auditoria de cobertura (06/11): 18.852 linhas no registro, 0 duplicadas, 0 sem estado; o conjunto (cena, idx) é idêntico
ao das unidades com JP+PT em `traducao/disco1/cenas/` (0 faltando, 0 sobrando). `ocorrencias.tsv` tem 4.103 linhas
(4.095 FORA + 7 CONFIRMADA + 1 SUSPEITA), 0 duplicadas; nenhuma unidade não VERIFICADA ficou fora dele. Os 3 alertas de
triagem (CKUR_0175T @183 好意 → "gentileza"; DSAO_0038T @181 白銀のゲレンデ → "neve virgem"; AKYO_0160A @35 お二人さん →
"o casalzinho") continuam em FORA DO ESCOPO com a nota original. ISO md5 53eab2987b900657fc51d702f92518aa conferido;
nenhuma cena do Disco 1 mais nova que a ISO.

Cenas: todas (AKYO, BKIR, CKUR, DSAO, EMAN, FAYA, GIFG, HKYM, IYAN, JROC, KIFK, LAKA, MGIM). Nas rotas cujo enredo é
romance com personagem menor de idade ou entre irmãos (Manami, Ayase, Kanako, partes das if), só as falas neutras foram
comparadas; o resto está em FORA DO ESCOPO (auxiliar `lotes/_fora_resto.py`). O epílogo HAPPY END da Ayase (FAYA_0120E,
personagens adultos, conteúdo doméstico) foi comparado.

Divergências CONFIRMADAS (detalhes em `ocorrencias.tsv`, coluna MOTIVO; sugestões só registradas, nada aplicado):
- Tradução (3):
  - AKYO_0030A @32: glosa acrescentada pelo tradutor (baixa gravidade).
  - AKYO_0038T @140: ええ que confirma uma pergunta negativa virou "Tem." (inversão de afirmação/negação; baixa gravidade).
  - BKIR_0107A @328: 自己マン小説 ("romance autoindulgente"; EN "self-satisfying", ES "autocomplacientes") virou "pra se
    masturbar". É um acréscimo de sentido sexual sem base no JP, num insulto entre duas personagens menores.
- Interface (4): BKIR_0160E @371, FAYA_0044A @382, LAKA_0000 @607, MGIM_0000 @936. Os avisos de O.R.E. citam o botão do
  título como "Initial start"; desde 19/10 o botão diz "Novo jogo". É inconsistência de interface, não de fidelidade.

SUSPEITA nova (1):
- FAYA_0035A @288: 若干気持ち悪い (EN "kind of disturbing", ES "un poco perturbadora") → "meio esquisita". Possível
  suavização leve. Sugestão só registrada: "...quando o assunto é a Kirino, meio sinistra, mas...".

Fora isso, nenhuma omissão, troca de falante ou inversão foi encontrada nas unidades VERIFICADAS. As notas de adaptação
fiel ficam no cabeçalho de cada arquivo de lote.

**Limite da conclusão:** as 14.749 unidades VERIFICADAS foram comparadas com o JP e são fiéis (salvo as 8 acima). As 4.095
FORA DO ESCOPO **não** foram analisadas semanticamente pelo Claude; dependem da conferência externa
(`PROMPT_PARA_OUTRA_IA_DISCO1.md` + `ocorrencias.tsv`). Por isso não se pode afirmar que o Disco 1 inteiro é fiel ao
japonês.
Próximo passo: conferência externa das 4.095 FORA DO ESCOPO e decisão do Mike sobre as 7 CONFIRMADAS e a SUSPEITA. Nada é
aplicado ao jogo sem autorização expressa.
