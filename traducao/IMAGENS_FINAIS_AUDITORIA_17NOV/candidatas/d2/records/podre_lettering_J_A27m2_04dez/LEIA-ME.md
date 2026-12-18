# ORN149 PODRE — A27m2: A27m + topo do D e base do O do Paint do Mike (04/12) — EXPERIMENTAL, NADA FORMALIZADO

**Estado.**
- Candidata **A27m2**, sem aprovação registrada.
- **Base:** A27m (`../podre_lettering_J_A27m_04dez/`, cc82f7d1…).
- Manifesto vigente: 22NOV_ao com a J. A3, ISOs, builds, outros Records e o D1 estão intocados.
- Pequeno e cut-in são SIMULAÇÕES. PPSSPP: não testado.

| Arquivo | sha256 | md5 |
|---|---|---|
| `A27m2/ORN149_ornament_J_A27m2.png` | cbe8a72b81a359bec24cf04887d949ba44da742eec7894da1d94009255bb88ca | af4c623f9fef0055314d02c35f377d48 |

## Referência e registro

**Arquivo:** `referencias_mike/ORN149_ref_A27m_D_topo_O_base_04dez.png` (sha256 cc839428…), um recorte de 218×199 sobre preto.

**Registro:**
- É uma captura da A27m a **6× exatos**, alinhada à grade; o canto do recorte é o px (66, 13) do ícone.
- Foi encontrada por busca de escala (2–8) e de posição.
- Cobre 1.188 px do ícone.
- **Exatamente 4 px** diferem da A27m (> 8 níveis). O resto da captura é idêntico, com diferença máxima de 0.

| px (linha, col.) | onde | A27m (RGBA) | referência (sobre preto) | A27m2 (RGBA) |
|---|---|---|---|---|
| (16, 93) | topo do D | 243, 0, 0, 192 | 240, 0, 0 | 239, 0, 0, 255 |
| (43, 72) | base do O | 251, 173, 173, 255 | 252, 192, 192 | 252, 189, 189, 255 |
| (43, 73) | base do O | 254, 243, 243, 255 | 252, 201, 201 | 252, 201, 201, 255 |
| (43, 76) | base do O | 242, 14, 14, 255 | 248, 107, 107 | 248, 107, 107, 255 |

**Topo do D:**
- O px era um furo de transparência no contorno vermelho logo acima do D: alfa 192, contra 254 à direita e 236 acima.
- Sobre preto, ele aparecia mais escuro que os vizinhos.
- A pintura o fecha com vermelho cheio, opaco como o vizinho da direita.

**Base do O:**
- A ponta de baixo fica mais plana e acompanha o contorno até a direita.
- Em (43, 72) o pincel cobriu 4/6 do px, por isso entra a média do bloco (192). A cor mais próxima da paleta é 189, erro de 2,7 níveis.

Nenhum outro px foi tocado. Não houve suavização: o retoque já casa com os vizinhos.

## Conferência

- **Só os 4 px mudaram** em relação à A27m. Tudo o que estava aprovado na A27m continua igual: O, P, pé, limpeza do fundo, cabeça, brilho e contorno.
- Caveira idêntica à J transladada. Folga O–caveira: 2,12 px.
- 0 brancos soltos, 0 furos de 1 px. O pico de luminância em (61, 69) já existia.
- 255 cores; cor transparente (255, 255, 255, 0).
- Ciclo GIM ok no ícone, no pequeno e no cut-in. A área opaca do "Pegou!" no cut-in é idêntica à do CUT da J.
- Reprodutível: um ensaio em pasta temporária saiu byte a byte igual (`cmp`).
- As máscaras 8× das letras (`letras_8x` da A27m) não mudam: o retoque é de px.

## Folhas (`folhas/`)

| Folha | Conteúdo |
|---|---|
| `Am2_1` | **topo do D e base do O, antes/depois** a 24× (preto e xadrez), com a referência pintada |
| `Am2_2` | contexto a 10×, ícone 3×/1×, SIMULAÇÕES de pequeno e cut-in, mapa do que mudou |

## Reproduzir

```
cd IF/scripts
build/venv/bin/python podre_lettering_J_A27m2_04dez.py       # exige esta pasta ausente; OREIMO_SAIDA=<pasta> para ensaio
build/venv/bin/python folha_podre_J_A27m2_04dez.py
```

## Pendente (cada passo com autorização própria do Mike)

- Aprovação visual.
- Escolha entre esta e a K3.2 aprovada.
- Derivados definitivos, formalização no manifesto e teste no PPSSPP.
