# Compatibilidade

## Versões atuais dos dois discos (28/12/2026)

| verificação | Disco 1 | Disco 2 |
|---|---|---|
| Integridade da imagem | 13/13 | 11/11 |
| Textos | 0 problemas | 0 problemas |
| Finais alcançados em jogo, no PPSSPP | 34/34 | 30/30 |
| Menus, Extras, Salvar e Carregar no PPSSPP | revisados por capturas; save gravado e recarregado | revisados por capturas; save gravado e recarregado |

Os finais foram alcançados em versões de teste anteriores, com o mesmo roteiro de cenas.

## Primeira versão do Disco 1

Resultados de 31/10/2026, da ISO de trabalho daquela data.

| ambiente | situação |
|---|---|
| PPSSPP 1.20.4, flatpak, Linux, renderizador por software | testado por automação |

## O que foi testado

| verificação | resultado |
|---|---|
| Integridade da imagem | 13/13 |
| Textos: 299 cenas | 0 unidades pendentes, 0 problemas |
| Quebra de texto, 18.475 falas | 73.916/73.916 |
| Extração e reconstrução | 35/35 |
| Reconstrução a partir das fontes | byte a byte idêntica |
| 13.650 texturas | abrem, com dimensões iguais às do original |
| Áudio e vozes | arquivos idênticos ao original; 18.132 ids de voz na ordem original |
| Extras no PPSSPP | 5 opções capturadas; fora dos rótulos, 0 pixels diferentes do original no menu |
| Interface no PPSSPP | menus, Opções, Salvar, Histórico, Lista O.R.E., Extras e título revisados por capturas |
| Cenas no PPSSPP | 9 cenas, uma amostra de cada rota e um extra: 472 caixas confirmadas |

A cena CKUR_0000A confirmou 23 de 33 caixas: o teste é linear e a cena tem um ramo que ele não percorre. A ISO japonesa original tem o mesmo desvio.

## Ferramentas públicas

Em cópia limpa, sem nenhum outro arquivo do projeto: 21/21 verificações sem o jogo; com a ISO japonesa, 300 cenas e o `envpsp.dat` remontados idênticos, `RES.DAT` e `first.dat`
remontados byte a byte. As 13.649 texturas do JP decodificaram com sucesso; 13.647 iguais às de outro decodificador, e as 2 diferentes (P4) foram conferidas no PPSSPP, que mostra a
leitura deste repositório como a correta.

## Limitações conhecidas

* **Falas dubladas divididas em 2 caixas (50 casos):** se você avançar para a segunda caixa antes de a voz acabar, a voz é cortada, porque o motor do jogo corta a voz em todo avanço. Basta esperar a voz terminar.
* **Créditos finais em japonês:** mantidos assim por decisão do projeto.
* **Ícones de palavra-chave:** parte da arte fica em japonês de propósito, como placas, logotipos e textos que fazem parte da ilustração.
* **BOA♥ e RUIM!:** aparecem com uma opção liberada com o progresso.

