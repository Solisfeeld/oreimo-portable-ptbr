# ORN149 PODRE — A27m4: A27m3 com o px (39,98) do canal D–R corrigido (04/12) — CORREÇÃO TÉCNICA, NADA FORMALIZADO

**Estado.**
- Candidata **A27m4**, sem aprovação registrada; aguarda a aprovação final do Mike.
- **Origem:** a A27m3 (`../podre_lettering_J_A27m3_04dez/`, sha256 84d36b9c…) = A27m2 aprovada artisticamente + 5 px de canal corrigidos.
  Não houve alteração artística.
- **Autorização:** o Mike autorizou a correção exclusiva do (39,98), que ficou isolado na A27m3
  (`../ORN149_definitivos_A27m3_04dez/RELATORIO_TECNICO.md` §2.1).
- Manifesto vigente: 22NOV_ao com a J. A3, ISOs, builds, outros Records e o D1 estão intocados.
- Pequeno e cut-in aqui são SIMULAÇÕES; os derivados estão em `../podre_derivados_A27m4_04dez/`. PPSSPP: não testado.

| Arquivo | sha256 | md5 |
|---|---|---|
| `A27m4/ORN149_ornament_J_A27m4.png` | 4ea60f653f76b31c542976b70b540f8c46457d66a11ff7eb023d452d8c0d25a6 | cf1c4e668e03bc4a5ce8369c4915a6d1 |

## Correção (`scripts/podre_lettering_J_A27m4_04dez.py`)

- **Px:** (39,98), canal D–R (3,13 px), α 112. Pela régua do ROTTEN é transição de contorno (mínimo 104), não defeito; entra na lista por
  autorização do Mike.
- **Critério:** o mesmo dos 5 px da A27m3 (`canais_podre_03dez.corrige`, código sem alteração). Média ponderada por alfa dos 6 vizinhos de
  contorno vermelho puro, (38,97) (38,98) (38,99) (39,97) (40,97) (40,98): 241,6 / 1,4 / 1,5 / α 245,2. Cor existente mais próxima:
  **239,0,0,246** (erro 2,6).
- **Alternativas registradas no `medidas.json`:** α 228 (J transladada) e α 255. Distribuição do ROTTEN nos canais de 3–3,5 px: mediana 247,
  quartil inferior 226.
- **Travas:** A27m4 × A27m3 = exatamente 1 px; A27m4 × A27m2 = exatamente os 6 px; nenhuma cor nova; 0 defeitos de canal; ocorrências de
  canal byte a byte iguais (boca 36, fio largo 20, transição 3).

## Conferência

- **Px isolados (α < 200 cercado de α ≥ 200):** só (52,108) α 187 e (59,105) α 139, que vêm da J.
- **Paleta:** 255 cores (nenhuma nova); transparente (255,255,255,0). Caveira = J transladada.
- **Ciclo GIM:** ok no ícone, no pequeno e no cut-in. "Pegou!" opaco = CUT da J.
- **Pequeno, brancura nos vãos:** P–O 133,8, O–D 101,1, D–R 135,8, R–E 139,8 (A27m3: 133,8 / 101,1 / 136,6 / 139,8).
- **Reprodutível:** um ensaio em pasta temporária saiu byte a byte igual (`cmp` nos 7 arquivos).
- `A27m4/px_alterado_vs_A27m3.png` (1 px) e `A27m4/px_alterados_vs_A27m2.png` (6 px).

## Reproduzir

```
cd IF/scripts
build/venv/bin/python podre_lettering_J_A27m4_04dez.py       # exige esta pasta ausente; OREIMO_SAIDA=<pasta> para ensaio
```
