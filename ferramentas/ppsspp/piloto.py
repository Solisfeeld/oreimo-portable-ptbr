"""Piloto de rotas (08/12/2026): percorre o jogo em execução NORMAL seguindo um roteiro de decisões.

Usado pelo servidor_comandos.py (comando `piloto PLANO.json`). Só usa entrada de botões e leitura de RAM (nada é escrito na RAM).

O roteiro (JSON) diz:
  oraculo      endereço do u32 com o índice do bloco em execução (D2: 0x08B0B1E8, FORMATOS §10)
  cena_addr    endereço do u32 com o índice da cena em execução (posição no scriptname.txt); opcional
  nomes        lista de nomes de cena na ordem do scriptname.txt (para o log)
  blocos       {cena: número de blocos} (para saber quando a cena acaba)
  acoes        lista de {"cena", "bloco", "tipo": "record"|"replica", "lado": "left"|"right" (padrão left), "destino": índice}
               "record": a janela 1301 do bloco abre nas falas seguintes; o piloto chega à 1ª fala, aperta ← (abre), espera, ←
               (USAR?) e □ (USOU!!); depois confere se o oráculo passou pelo destino.
               "replica": o balão da réplica (1400) abre na fala seguinte ("janela_ate" = índice dessa fala); o piloto avança
               com ○ até ela e aperta □ (correção de 08/12: antes o piloto aceitava só até bloco+1 e perdia o balão quando
               entre o 1400 e a fala havia outro bloco, ex. _IYAM_0003T 1400@28, 1500@29, fala@30).
  parar        {"cena": nome, "bloco": n} (para ao chegar), {"cena_saida": nome} (para ao sair dessa cena) e/ou
               {"queda_apos": n} (para quando o oráculo, depois de passar de n, cair abaixo de 100 = troca de cena)
  cada ação vale enquanto o oráculo estiver até "janela_ate" (última fala em que a janela aceita o Record; padrão bloco+1)
  pular        true = segura R (modo pular do jogo) longe das ações; false = só ○
  margem       nº de blocos antes de uma ação em que o modo pular é solto (padrão 12)
               (12/12: uma ação pode ter a sua própria "margem", ex. 40 na janela @157 do prólogo do D2, que só aceita até @159)
  max_seg      prazo
  parado_seg   segundos sem o oráculo mudar, em modo pular, até o piloto apertar ○ (padrão 6; o modo pular do jogo para em
               cada fala com janela de Record aberta, ex. as 7 janelas da escolha do dia do D2)
  parar_titulo true (padrão) = para ao entrar no título (_AASTARTPOINT) depois de outra cena: depois de um fim de jogo o
               modo pular/○ iniciaria um Novo jogo. Também para se existir o arquivo PARAR_PILOTO na pasta de saída.
  shot_cena    true = captura no início de cada cena
  (14/12) uma ação "record" pode ter "pular_passagens": N = deixa as N primeiras passagens da janela correrem sem escolher
               (ex. _AKYO_0000A@166 do D2: a explicação @173–183 só aparece se o jogador não usar Record na 1ª passagem)
  shot_blocos  {cena: [blocos do OBJ em execução]} (12/12): captura essas caixas mesmo em modo pular (solta o pular perto do alvo,
               espera "espera_alvo" s = 2,5 e captura alvo_<cena>_<bloco>.png); alvo de ramo não percorrido é ignorado
  shot_falas   true (só com pular false) = uma captura por bloco/caixa antes de cada ○ (11/12: Cenários extras do D2); usar
               "intervalo" ≥ 1,5 s para o texto estar completo
  observar     true (só com pular false) = não aperta ○: o modo auto do jogo avança; captura a cada obs_shot_seg (1,5 s) na mesma
               caixa, sobrescrevendo (fica a última imagem antes do avanço); ○ só depois de parado_seg s sem mudança
  videos       {cena: [blocos 706]} (gerado com --iso): parado perto de um vídeo, o piloto só espera (sem ○ nem captura)
  video_max_seg espera máxima numa fala antes de vídeo (padrão 240); depois disso volta ao ○ e não espera mais nessa fala
  videos_fala  {cena: [falas]} (gerado com --iso, desde a s85): falas de onde se chega a um 706 sem outra fala; quando existe, só
               nelas o piloto espera vídeo (a regra antiga "706 a até 45 blocos" disparou no meio das janelas do dia, s85 @922)
Grava log (piloto_log.tsv) e capturas na pasta de saída do servidor.
"""
import json
import struct
import time
from pathlib import Path


def u32(p, addr):
    return struct.unpack("<I", p.read(addr, 4))[0]


class Piloto:
    def __init__(self, srv, plano):
        self.srv, self.p = srv, srv.p
        self.pl = plano
        self.or_ = int(plano["oraculo"], 0)
        self.ca = int(plano["cena_addr"], 0) if plano.get("cena_addr") else None
        self.nomes = plano.get("nomes", [])
        self.acoes = sorted(plano.get("acoes", []), key=lambda a: (a["cena"], a["bloco"]))
        self.janela_usada = {}   # 13/12 (s123): (cena, bloco) -> janela_ate da ação recém-feita; outra ação na MESMA janela só depois
                                 # que o oráculo sair dela (o salto do Record vem um instante depois do □; sem isso a 2ª escolha do
                                 # laço _AKYO_0000A@166 era gasta na mesma passagem)
        self.passagens = {}   # 14/12: id() da ação -> passagens da janela deixadas correr sem escolher ("pular_passagens")
        self.feitas = set()   # 13/12: id() de cada ação feita (antes (cena, bloco): a 2ª escolha na mesma janela, numa volta de laço
                              # como o _AKYO_0000A@166 do D2, ficava dada como feita — s120 cob_d2_01, laço 173→190 até o prazo)
        self.videos = {k: list(v) for k, v in plano.get("videos", {}).items()}   # cena -> blocos 706 (índice PT)
        # cena -> falas das quais se chega a um 706 sem outra fala (planos gerados desde a s85); sem isso, a regra antiga (706 a até 45 blocos)
        self.videos_fala = {k: set(v) for k, v in plano.get("videos_fala", {}).items()} if "videos_fala" in plano else None
        self.video_esperado = set()                                 # (cena, fala) em que já esperou video_max_seg
        self.log_f = open(srv.out / "piloto_log.tsv", "a", encoding="utf-8")
        self.pulando = False
        self.t0 = time.time()
        # 12/12: save periódico do PRÓPRIO JOGO para recuperar travamentos do emulador (0 = desligado, comportamento anterior)
        self.salvar_seg = float(plano.get("salvar_a_cada_seg", 0))
        self.slot_salvar = int(plano.get("slot_salvar", 5))
        self.t_ultimo_save = self.t0
        self.falas = {k: set(v) for k, v in plano.get("falas", {}).items()}   # cena -> blocos de fala (caixas de texto)
        self.shot_blocos = {k: sorted(set(int(x) for x in v)) for k, v in plano.get("shot_blocos", {}).items()}  # 12/12: cena -> blocos a capturar
        self.shots_alvo_feitos = set()

    def log(self, *x):
        self.log_f.write(f"{time.time() - self.t0:8.1f}\t" + "\t".join(map(str, x)) + "\n")
        self.log_f.flush()

    def estado(self):
        b = u32(self.p, self.or_)
        c = u32(self.p, self.ca) if self.ca else None
        nome = self.nomes[c] if (c is not None and 0 <= c < len(self.nomes)) else str(c)
        return nome, b

    def pular(self, sim):
        if not self.pl.get("pular"):
            return
        if sim != self.pulando:
            self.p.hold({"rtrigger": bool(sim)})
            self.pulando = sim

    def proxima(self, cena, b):
        for k, ate in list(self.janela_usada.items()):
            if k[0] != cena or b > ate:
                del self.janela_usada[k]
        for a in self.acoes:
            if id(a) in self.feitas or (a["cena"], a["bloco"]) in self.janela_usada:
                continue
            if a["cena"] == cena and b <= a.get("janela_ate", a["bloco"] + 1):
                n = self.passagens.get(id(a), 0)
                if n < int(a.get("pular_passagens", 0)):   # deixa ESTA passagem da janela correr sem escolher (o jogador que
                    self.passagens[id(a)] = n + 1          # só lê a explicação); a ação vale na passagem seguinte do laço
                    self.janela_usada[(a["cena"], a["bloco"])] = a.get("janela_ate", a["bloco"] + 1)
                    self.log("passagem_sem_escolha", a["cena"], a["bloco"], n + 1)
                    continue
                return a
        return None

    def avancar_ate(self, alvo, prazo=30):
        """Aperta ○ uma vez por vez até o oráculo chegar a >= alvo; depois de cada ○ espera o oráculo mudar (até 2,5 s)."""
        t = time.time()
        c0 = self.estado()[0]
        while time.time() - t < prazo:
            c, b = self.estado()
            if b >= alvo:
                return b
            if c != c0:              # a cena mudou (ex. janela perdida → fim): não continuar apertando ○ (título → Novo jogo)
                self.log("avancar_interrompido", c0, "->", c, b)
                return b
            self.p.press("circle", 3)
            t1 = time.time()
            while time.time() - t1 < 2.5:
                time.sleep(0.05)
                if self.estado()[1] != b:
                    break
        return self.estado()[1]

    def pode_salvar(self, cena, b, parado_desde):
        """Ponto seguro para o save do jogo: caixa de texto comum (bloco de fala conhecido), fora de Conversa a Dois (cenas *T, modo
        automático), sem ação a menos de 2×margem blocos, sem vídeo próximo e sem o título."""
        cena = str(cena)
        if cena.endswith("T") or cena.lstrip("_") == "AASTARTPOINT" or b not in self.falas.get(cena, ()):
            return False
        m = 2 * int(self.pl.get("margem", 12))
        for a in self.acoes:
            if id(a) not in self.feitas and a["cena"] == cena and -2 <= a["bloco"] - b <= m:
                return False
        if any(b <= v <= b + 45 for v in self.videos.get(cena, [])):
            return False
        return True

    def salvar_jogo(self, cena, b):
        """Save do próprio jogo (START → Save → espaço) num ponto seguro; confere que a posição não mudou."""
        import checkpoint
        self.pular(False)
        time.sleep(1.2)
        c0, b0 = self.estado()
        mudou = checkpoint.salvar(self.p, self.slot_salvar)
        time.sleep(0.5)
        c1, b1 = self.estado()
        self.t_ultimo_save = time.time()
        if mudou and (c1, b1) == (c0, b0):
            self.log("save_jogo", c0, b0, "slot", self.slot_salvar, json.dumps(checkpoint.ULTIMO))
            self.shot(f"save_{c0}_{b0}")
            self.vigiar_save = (c0, b0, time.time())   # o jogo tem de voltar a andar depois do save (ver rodar)
        else:
            self.log("save_jogo_falhou", c0, b0, "slot", self.slot_salvar, "mudou", mudou, "depois", c1, b1, json.dumps(checkpoint.ULTIMO))

    def shot(self, nome):
        try:
            self.srv.shot(nome)
        except Exception as e:  # noqa: BLE001
            self.log("erro_shot", nome, repr(e))

    def executar(self, a):
        self.feitas.add(id(a))
        self.janela_usada[(a["cena"], a["bloco"])] = a.get("janela_ate", a["bloco"] + 1)
        self.pular(False)
        tag = f"{a['cena']}_{a['bloco']}_{a['tipo']}"
        if a["tipo"] == "record":
            # chega à 1ª fala depois do 1301 (a janela abre com ela). Um ○ por vez, esperando o oráculo mudar: há janelas que
            # aceitam o Record durante UMA fala só (ex. _DSAO_0031A 110/125, s81 08/12) e um 2º ○ pularia a fala.
            self.avancar_ate(a["bloco"] + 1)
            time.sleep(0.5)
            self.log("janela", tag, "oraculo", self.estado()[1])
            lado = a.get("lado", "left")          # janela com 2 Records: ← = o da esquerda, → = o da direita
            self.p.press(lado, 4)
            time.sleep(0.9)
            self.p.press(lado, 4)
            time.sleep(0.7)
            self.shot(tag + "_2usar")
            self.p.press("square", 4)
            time.sleep(1.2)
            self.shot(tag + "_3usou")
            self.log("acao", tag, "feita")
            self.esperado = (a["cena"], a.get("destino"))
        elif a["tipo"] == "replica":
            alvo = a.get("janela_ate", a["bloco"] + 1)   # a fala em que o balão abre
            self.avancar_ate(alvo)
            time.sleep(0.4)
            self.log("balao", tag, "oraculo", self.estado()[1])
            self.shot(tag + "_1balao")
            # □ repetido enquanto o oráculo estiver na fala do balão (s82 08/12: no _EMAN_0008T/0023T um □ só não foi aceito,
            # com o balão aberto; no _IYAM_0003T e no _BKIR_0013T foi). Para quando o oráculo sair da fala.
            t0, n = time.time(), 0
            while time.time() - t0 < 6:
                b0 = self.estado()[1]
                if b0 != alvo:
                    break
                self.p.press("square", 8)
                n += 1
                time.sleep(0.6)
            self.log("replica_tentativas", tag, n, "oraculo", self.estado()[1], "com", a.get("destino"), "sem", a.get("sem_replica"))
            self.shot(tag + "_2depois")
            self.log("acao", tag, "feita")
            self.esperado = (a["cena"], a.get("destino"))

    def rodar(self):
        pl = self.pl
        prazo = float(pl.get("max_seg", 3600))
        margem = int(pl.get("margem", 12))
        parar = pl.get("parar", {})
        ultima_cena, ultimo_b, parado_desde = None, None, time.time()
        self.esperado = None
        self.passou = False
        visitados = []
        n = 0
        while time.time() - self.t0 < prazo:
            cena, b = self.estado()
            if (self.srv.out / "PARAR_PILOTO").exists():
                self.pular(False)
                self.log("parou", "arquivo PARAR_PILOTO", cena, b)
                return {"parou": "arquivo", "cena": cena, "bloco": b, "cenas": visitados}
            if cena != ultima_cena:
                self.log("cena", cena, b)
                if pl.get("parar_titulo", True) and ultima_cena is not None and str(cena).lstrip("_") == "AASTARTPOINT":  # D1: sem "_"
                    self.pular(False)
                    self.log("parou", "titulo depois de", ultima_cena)
                    self.shot(f"titulo_depois_{ultima_cena}")
                    return {"parou": "titulo", "cenas": visitados, "seg": round(time.time() - self.t0)}
                visitados.append(cena)
                if pl.get("shot_cena", True):
                    self.shot(f"c{len(visitados):03d}_{cena}")
                if parar.get("cena_saida") and ultima_cena == parar.get("cena_saida"):
                    self.pular(False)
                    self.log("parou", "saiu de", ultima_cena)
                    return {"parou": "cena_saida", "cenas": visitados, "seg": round(time.time() - self.t0)}
                ultima_cena = cena
            if self.esperado and self.esperado[0] == cena and self.esperado[1] is not None and b >= self.esperado[1]:
                self.log("destino", cena, b, "esperado", self.esperado[1], "OK" if b == self.esperado[1] or b - self.esperado[1] < 3 else "?")
                self.esperado = None
            if parar.get("cena") == cena and b >= int(parar.get("bloco", 0)):
                self.pular(False)
                self.log("parou", cena, b)
                self.shot(f"fim_{cena}_{b}")
                return {"parou": "alvo", "cena": cena, "bloco": b, "cenas": visitados, "seg": round(time.time() - self.t0)}
            if parar.get("queda_apos") is not None:      # troca de cena sem variável de cena: o oráculo cai depois de passar do bloco
                if b >= int(parar["queda_apos"]):
                    self.passou = True
                elif getattr(self, "passou", False) and b < 100:
                    self.pular(False)
                    self.log("parou", "queda do oraculo", b)
                    self.shot(f"queda_{b}")
                    return {"parou": "queda", "bloco": b, "seg": round(time.time() - self.t0)}
            if b != ultimo_b:
                ultimo_b, parado_desde = b, time.time()
            vs = getattr(self, "vigiar_save", None)
            if vs:
                if (cena, b) != vs[:2]:
                    self.vigiar_save = None
                elif time.time() - vs[2] > 60:
                    # 12/12: o jogo não voltou a andar 60 s depois do save (ex. preso numa tela de save): para; o lote carrega o save
                    self.pular(False)
                    self.log("parou", "save_preso", cena, b)
                    self.shot(f"save_preso_{cena}_{b}")
                    return {"parou": "save_preso", "cena": cena, "bloco": b, "cenas": visitados}
            if pl.get("pular") and parar.get("cena") == cena and parar.get("bloco") is not None and 0 < int(parar["bloco"]) - b <= margem:
                # (12/12, tarde: só em modo pular; sem ele o ○ caixa a caixa passava sem captura as últimas caixas dos _JDAI: s113–s118)
                # 12/12: ponto de parada (save antes de ramificação) tratado como ação: solta o modo pular e avança um ○ por vez,
                # para não passar do ponto (nem da janela seguinte) em modo pular
                self.pular(False)
                self.avancar_ate(b + 1, prazo=3)
                continue
            if self.salvar_seg and time.time() - self.t_ultimo_save >= self.salvar_seg and self.pode_salvar(cena, b, parado_desde):
                self.salvar_jogo(cena, b)
                parado_desde = time.time()
                continue
            a = self.proxima(cena, b)
            if a and a["bloco"] - b <= int(a.get("margem", margem)):   # 12/12: margem própria da ação (janelas estreitas do prólogo)
                self.pular(False)
                if a["bloco"] - b <= 1:
                    self.executar(a)
                    continue
                self.avancar_ate(b + 1, prazo=3)          # um ○ e espera o oráculo mudar
                continue
            alvos = self.shot_blocos.get(cena)
            if alvos:
                # 12/12 (AG22): captura de caixas escolhidas em partida normal. Perto do alvo solta o modo pular e avança um ○ por vez
                # (como numa ação); no alvo espera o texto completo, captura e segue. Alvo de ramo não percorrido é ignorado.
                prox = next((x for x in alvos if x >= b and (cena, x) not in self.shots_alvo_feitos), None)
                if prox is not None and prox - b <= margem:
                    self.pular(False)
                    if prox == b:
                        time.sleep(float(pl.get("espera_alvo", 2.5)))
                        self.shot(f"alvo_{cena}_{b:04d}")
                        self.shots_alvo_feitos.add((cena, b))
                        self.log("shot_alvo", cena, b)
                    self.avancar_ate(b + 1, prazo=3)
                    continue
            vids = self.videos.get(cena, [])
            perto_video = (b in self.videos_fala.get(cena, ())) if self.videos_fala is not None else \
                (bool(vids) and any(b < v <= b + 45 for v in vids))
            if (cena, b) in self.video_esperado:
                perto_video = False                          # já esperou o vídeo nesta fala: o que vem depois (302, 705) pede ○
            # o limiar da espera de vídeo tem de ficar ABAIXO do parado_seg: com parado_seg 1,2 e limiar 2 s o ○ vinha antes e o piloto
            # apertava ○ durante o vídeo final (D1 08/12, BKIR_0140E@248: travamentos do PPSSPP isolado)
            limiar_video = min(2.0, 0.6 * float(pl.get("parado_seg", 6)))
            if perto_video and time.time() - parado_desde > limiar_video:
                # vídeo (706) logo depois da última fala: o oráculo fica parado durante o vídeo. Não apertar ○ nem capturar
                # (s83b/s84 08/12: o PPSSPP travou no fim de vídeos com ○ e capturas durante o vídeo). Só espera.
                self.pular(False)
                if not getattr(self, "em_video", False):
                    self.log("video", cena, b)
                    self.em_video = True
                time.sleep(1.0)
                if time.time() - parado_desde > float(pl.get("video_max_seg", 240)):
                    # vídeo não passa de ~3 min; depois disso volta ao ○ e não espera mais nesta fala (s86 08/12: depois do vídeo do
                    # _KIFK_0039E vêm 707/302/705 com o oráculo na mesma fala; a regra anterior, que só zerava o relógio, nunca
                    # chegava ao ○ porque a espera de vídeo (2 s) vence o parado_seg (2,5 s))
                    self.video_esperado.add((cena, b))
                    self.log("video_fim_espera", cena, b)
                    parado_desde = time.time() - float(pl.get("parado_seg", 6))
                    self.em_video = False
                continue
            self.em_video = False
            if pl.get("pular"):
                self.pular(True)
                time.sleep(0.25)
                n += 1
                if time.time() - parado_desde > float(pl.get("parado_seg", 6)):   # modo pular parado (vídeo, tela de sistema, janela): ○
                    if time.time() - getattr(self, "ultimo_shot_parado", 0) > float(pl.get("shot_parado_seg", 20)):
                        self.shot(f"parado_{cena}_{b}_{int(time.time() - self.t0)}")   # no máximo 1 a cada 20 s (espaço; vídeos)
                        self.ultimo_shot_parado = time.time()
                    self.p.press("circle", 3)
                    parado_desde = time.time()
                    self.log("ciclo_parado", cena, b)
                continue
            if pl.get("observar"):
                # v3 (11/12): sem ○ — o modo auto do jogo avança; captura a cada "obs_shot_seg" s na mesma caixa (sobrescreve), então
                # fica a última imagem antes do avanço (texto completo); ○ só se o oráculo ficar parado "parado_seg" s (fim, aviso)
                agora = time.time()
                if agora - getattr(self, "t_obs", 0) >= float(pl.get("obs_shot_seg", 1.5)):
                    self.shot(f"f_{cena}_{b:04d}")
                    self.t_obs = time.time()
                if agora - parado_desde > float(pl.get("parado_seg", 20)):
                    self.p.press("circle", 3)
                    parado_desde = time.time()
                    self.log("ciclo_parado", cena, b)
                time.sleep(0.2)
                continue
            if pl.get("shot_falas") and (cena, b) != getattr(self, "ultimo_shot_fala", None):
                # 11/12: uma captura por caixa (sem modo pular), tirada ANTES do ○, com o texto completo
                self.shot(f"f_{cena}_{b:04d}")
                self.ultimo_shot_fala = (cena, b)
            self.p.press("circle", 3)
            if pl.get("shot_falas"):
                # v2 (11/12): o modo auto do jogo pode avançar a caixa durante a espera; consultar o oráculo a cada 0,2 s e, se a caixa
                # mudar, esperar "espera_texto" s (texto completo) e voltar ao laço para capturar antes do próximo ○
                t1 = time.time()
                while time.time() - t1 < float(pl.get("intervalo", 0.7)):
                    time.sleep(0.2)
                    c2, b2 = self.estado()
                    if (c2, b2) != (cena, b):
                        time.sleep(float(pl.get("espera_texto", 1.0)))
                        break
                continue
            time.sleep(float(pl.get("intervalo", 0.7)))
        self.pular(False)
        self.log("prazo_esgotado", ultima_cena, ultimo_b)
        return {"parou": "prazo", "cena": ultima_cena, "bloco": ultimo_b, "cenas": visitados}


def rodar(srv, caminho):
    plano = json.loads(Path(caminho).read_text(encoding="utf-8"))
    return Piloto(srv, plano).rodar()
