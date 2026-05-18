from manim import *
import numpy as np


# ─────────────────────────────────────────────────────────────────────────────
# helpers
# ─────────────────────────────────────────────────────────────────────────────
def mid(p1, p2):
    return (np.array(p1) + np.array(p2)) / 2


class BandeiraBrasil(Scene):
    """
    Exercício 37 – Unicamp-SP
    Bandeira do Brasil: retângulo verde, losango amarelo, círculo azul.
    a) Área pintada de verde
    b) % da área amarela em relação à área total
    """

    # paleta
    GOLD    = "#FFD700"
    GREEN_B = "#009C3B"   # verde bandeira
    YELLOW_B= "#FFDF00"   # amarelo losango
    BLUE_B  = "#002776"   # azul círculo
    GRAY_T  = "#BDC3C7"
    BG      = "#0D0D1A"

    # medidas do problema (em metros)
    COMP = 2.0     # comprimento retângulo
    LARG = 1.40    # largura retângulo
    DIST = 0.17    # distância vértice losango → lado retângulo
    RAIO = 0.35    # raio do círculo  (35 cm)
    PI_7 = 22/7    # π ≈ 22/7

    # escala pixels (1 m → k unidades Manim)
    K = 2.5

    # ── helpers de texto ──────────────────────────────────────────────────────
    def T(self, txt, size=28, color=WHITE):
        return Text(txt, font_size=size, color=color, font="DejaVu Sans")

    def titulo(self, txt, size=34):
        return self.T(txt, size, self.GOLD)

    def formula(self, txt, size=26):
        return self.T(txt, size, WHITE)

    def detalhe(self, txt, size=21):
        return self.T(txt, size, self.GRAY_T)

    def _fo(self, *mobs):
        """FadeOut all"""
        self.play(*[FadeOut(m) for m in mobs if m is not None], run_time=0.7)

    # ── geometria da bandeira em coords Manim ────────────────────────────────
    def _rect_pts(self):
        w = self.COMP * self.K / 2
        h = self.LARG * self.K / 2
        return (np.array([-w, -h, 0]),
                np.array([ w, -h, 0]),
                np.array([ w,  h, 0]),
                np.array([-w,  h, 0]))

    def _losango_pts(self):
        # vértices do losango: afastados DIST do lado do retângulo
        d = self.DIST * self.K
        w = self.COMP * self.K / 2 - d
        h = self.LARG * self.K / 2 - d
        return (np.array([ 0,  h, 0]),   # topo
                np.array([-w,  0, 0]),   # esquerda
                np.array([ 0, -h, 0]),   # baixo
                np.array([ w,  0, 0]))   # direita

    # ══════════════════════════════════════════════════════════════════════════
    def construct(self):
        self.camera.background_color = self.BG

        self.slide_titulo()
        self.slide_enunciado()
        self.slide_desenho_inicial()
        self.slide_retangulo_area()
        self.slide_losango_area()
        self.slide_verde_final()
        self.slide_circulo_area()
        self.slide_amarelo_area()
        self.slide_porcentagem()
        self.slide_encerramento()

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 1 – Título
    # ══════════════════════════════════════════════════════════════════════════
    def slide_titulo(self):
        t1 = self.titulo("Exercício 37 – Unicamp-SP", 40)
        t2 = self.detalhe("Bandeira do Brasil: áreas e porcentagens", 28)
        t3 = self.detalhe("Matemática 4 – UTFPR", 22)
        t2.next_to(t1, DOWN, buff=0.4)
        t3.next_to(t2, DOWN, buff=0.3)
        self.play(Write(t1, run_time=1.4))
        self.play(FadeIn(t2), FadeIn(t3))
        self.wait(3)
        self._fo(t1, t2, t3)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 2 – Enunciado resumido
    # ══════════════════════════════════════════════════════════════════════════
    def slide_enunciado(self):
        tit = self.titulo("Enunciado")
        tit.to_edge(UP)
        self.play(Write(tit))

        linhas = VGroup(
            self.formula("Retangulo verde:  2 m  x  1,40 m", 27),
            self.formula("Losango amarelo: vertices a 17 cm dos lados", 27),
            self.formula("Circulo azul:  raio = 35 cm", 27),
            self.formula("Usar  pi = 22/7", 27),
        ).arrange(DOWN, buff=0.38).center()

        perguntas = VGroup(
            self.T("a) Qual a area pintada de verde?",       26, self.GREEN_B),
            self.T("b) Qual o % da area amarela / total?",   26, self.YELLOW_B),
        ).arrange(DOWN, buff=0.30).next_to(linhas, DOWN, buff=0.5)

        for l in linhas:
            self.play(Write(l, run_time=0.8))
            self.wait(0.2)
        self.wait(0.5)
        for p in perguntas:
            self.play(Write(p, run_time=0.8))
        self.wait(3)
        self._fo(tit, linhas, perguntas)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 3 – Desenho da bandeira completo (figura se constrói camada a camada)
    # ══════════════════════════════════════════════════════════════════════════
    def slide_desenho_inicial(self):
        tit = self.titulo("A Bandeira do Brasil (figura)")
        tit.to_edge(UP)
        self.play(Write(tit))
 
        K    = self.K
        COMP = self.COMP   # 2.0 m
        LARG = self.LARG   # 1.40 m
        DIST = self.DIST   # 0.17 m
        RAIO = self.RAIO   # 0.35 m
 
        # ── Retângulo verde (centralizado) ────────────────────────────────
        rect = Rectangle(
            width=COMP * K, height=LARG * K,
            fill_color=self.GREEN_B, fill_opacity=0.85,
            stroke_color=WHITE, stroke_width=2.5,
        )
        lbl_rect = self.T("Retangulo verde  2 m x 1,40 m", 22, WHITE)
        lbl_rect.next_to(rect, DOWN, buff=0.3)
 
        self.play(FadeIn(rect, scale=0.8), run_time=1.2)
        self.play(Write(lbl_rect))
        self.wait(1)

        offset = np.array([-2.5, 0, 0])

 
        # ── Losango amarelo ────────────────────────────────────────────────
        d_px = DIST * K
        Rw   = COMP * K / 2
        Rh   = LARG * K / 2
        Lw   = Rw - d_px
        Lh   = Rh - d_px
 
        t_v = np.array([ 0,  Lh, 0])
        l_v = np.array([-Lw,  0, 0])
        b_v = np.array([ 0, -Lh, 0])
        r_v = np.array([ Lw,  0, 0])
 
        losango = Polygon(t_v, l_v, b_v, r_v,
                          fill_color=self.YELLOW_B, fill_opacity=0.95,
                          stroke_color=WHITE, stroke_width=2)
        lbl_los = self.T("Losango amarelo", 22, "#333300")
        lbl_los.move_to(losango.get_center())
 
        self.play(Create(losango, run_time=1.2))
        self.play(Write(lbl_los))
        self.wait(1)
 
        # ── Círculo azul ───────────────────────────────────────────────────
        raio_m = RAIO * K
        circ = Circle(radius=raio_m,
                      fill_color=self.BLUE_B, fill_opacity=0.90,
                      stroke_color=WHITE, stroke_width=2)
        lbl_cir = self.T("r = 35 cm", 20, WHITE)
        lbl_cir.move_to(circ.get_center())
 
        self.play(Create(circ, run_time=1))
        self.play(Write(lbl_cir))
        self.wait(1.2)
 
        # ── Remove labels provisórios ──────────────────────────────────────
        self.play(FadeOut(lbl_rect), FadeOut(lbl_los), FadeOut(lbl_cir))
        self.wait(0.4)
 
        # ══════════════════════════════════════════════════════════════════
        # MEDIDAS ANIMADAS com braces — igual à figura da direita
        # ══════════════════════════════════════════════════════════════════
 
        # ── 17 cm (topo): brace horizontal de cima mostrando a folga ──────
        # segmento do topo do retângulo onde mora o vértice superior do losango
        # vai do centro até a borda direita do rect (= metade de cima)
        pt_top_center = np.array([0,      Rh, 0])
        pt_top_right  = np.array([Rw,     Rh, 0])
        pt_top_losango= np.array([t_v[0], Rh, 0])   # ponto do vértice projetado no topo
 
        arr_top = DoubleArrow(pt_top_center, t_v,
                              color=ORANGE, stroke_width=2.5,
                              tip_length=0.18, buff=0.04)
        lbl_17_top = self.T("17 cm", 19, ORANGE)
        lbl_17_top.next_to(arr_top, RIGHT, buff=0.10)
        self.play(Create(arr_top),Write(lbl_17_top))
        self.wait(0.8)
 
        # ── 2 m (base): brace horizontal embaixo cobrindo toda a largura ──
        pt_bot_left  = np.array([-Rw, -Rh, 0])
        pt_bot_right = np.array([ Rw, -Rh, 0])
 
        brace_2m = Brace(
            Line(pt_bot_left, pt_bot_right),
            direction=DOWN, color=WHITE, buff=0.08
        )
        lbl_2m = self.T("2 m", 22, WHITE)
        brace_2m.put_at_tip(lbl_2m, buff=0.1)
 
        self.play(FadeIn(brace_2m), Write(lbl_2m))
        self.wait(0.8)
 
        # ── 1,40 m (lateral): brace vertical direito ─────────────────────
        pt_right_top = np.array([Rw,  Rh, 0])
        pt_right_bot = np.array([Rw, -Rh, 0])
 
        brace_14 = Brace(
            Line(pt_right_bot, pt_right_top),
            direction=RIGHT, color=WHITE, buff=0.08
        )
        lbl_14 = self.T("1,40 m", 22, WHITE)
        brace_14.put_at_tip(lbl_14, buff=0.1)
 
        self.play(FadeIn(brace_14), Write(lbl_14))
        self.wait(0.8)
 
        # ── r = 35 cm dentro do círculo ───────────────────────────────────
        raio_line = Line(
            ORIGIN, np.array([raio_m, 0, 0]),
            color=WHITE, stroke_width=2
        )
        lbl_r = self.T("35 cm", 19, WHITE)
        lbl_r.next_to(raio_line, UP, buff=0.08)
 
        self.play(Create(raio_line), Write(lbl_r))
        self.wait(2.5)
 
        # guarda tudo para fadeout
        self._bandeira = VGroup(
            rect, losango, circ,
            arr_top, lbl_17_top,
            brace_2m, lbl_2m,
            brace_14, lbl_14,
            raio_line, lbl_r,
        )
        self._fo(tit, self._bandeira)
    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 4 – Área do retângulo
    # ══════════════════════════════════════════════════════════════════════════
    def slide_retangulo_area(self):
        tit = self.titulo("Passo 1: Area do Retangulo (A_ret)")
        tit.to_edge(UP)
        self.play(Write(tit))

        # Retângulo em destaque
        rect = Rectangle(
            width=self.COMP * self.K,
            height=self.LARG * self.K,
            fill_color=self.GREEN_B,
            fill_opacity=0.7,
            stroke_color=WHITE,
            stroke_width=2.5,
        )
        rect.shift(LEFT * 2.5)
        self.play(FadeIn(rect, scale=0.85), run_time=1)

        # cotas animadas
        brace_w = Brace(rect, direction=DOWN, color=WHITE)
        brace_h = Brace(rect, direction=RIGHT, color=WHITE)
        lbl_w   = self.T("2 m",    22).next_to(brace_w, DOWN, buff=0.15)
        lbl_h   = self.T("1,40 m", 22).next_to(brace_h, RIGHT, buff=0.15)

        self.play(FadeIn(brace_w), Write(lbl_w))
        self.play(FadeIn(brace_h), Write(lbl_h))
        self.wait(0.8)

        # cálculo
        calc = VGroup(
            self.formula("A_ret  =  base  x  altura",       27),
            self.formula("A_ret  =  2  x  1,40",            27),
            self.formula("A_ret  =  2,8  m²",               30),
        ).arrange(DOWN, buff=0.38)
        calc.to_edge(RIGHT, buff=0.5).shift(UP * 0.3)
        calc[-1].set_color(self.GREEN_B)

        box = SurroundingRectangle(calc[-1], color=self.GREEN_B,
                                   buff=0.15, stroke_width=2)

        for c in calc:
            self.play(Write(c, run_time=0.9))
            self.wait(0.4)
        self.play(Create(box))
        self.wait(3)
        self._fo(tit, rect, brace_w, brace_h, lbl_w, lbl_h, calc, box)
        
    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 5 – Área do losango com demonstração visual das diagonais
    # ══════════════════════════════════════════════════════════════════════════
    def slide_losango_area(self):
        tit = self.titulo("Passo 2: Area do Losango (A_los)")
        tit.to_edge(UP)
        self.play(Write(tit))

        K    = self.K
        DIST = self.DIST   # 0.17 m
        COMP = self.COMP   # 2.0 m
        LARG = self.LARG   # 1.40 m

        # ── coordenadas em Manim ───────────────────────────────────────────
        offset = np.array([-2.5, 0, 0])

        # retângulo de referência
        Rw = COMP * K / 2
        Rh = LARG * K / 2
        R_bl = offset + np.array([-Rw, -Rh, 0])
        R_br = offset + np.array([ Rw, -Rh, 0])
        R_tr = offset + np.array([ Rw,  Rh, 0])
        R_tl = offset + np.array([-Rw,  Rh, 0])

        # vértices do losango
        d_px = DIST * K
        Lw   = Rw - d_px   # meia-diagonal horizontal
        Lh   = Rh - d_px   # meia-diagonal vertical
        L_t  = offset + np.array([  0,  Lh, 0])
        L_l  = offset + np.array([-Lw,   0, 0])
        L_b  = offset + np.array([  0, -Lh, 0])
        L_r  = offset + np.array([ Lw,   0, 0])

        # ── 1) Retângulo de fundo + Losango ────────────────────────────────
        rect_bg = Rectangle(
            width=COMP * K, height=LARG * K,
            fill_color=self.GREEN_B, fill_opacity=0.25,
            stroke_color=self.GRAY_T, stroke_width=2,
        ).shift(offset)

        losango = Polygon(L_t, L_l, L_b, L_r,
                          fill_color=self.YELLOW_B, fill_opacity=0.85,
                          stroke_color=WHITE, stroke_width=2.5)

        self.play(FadeIn(rect_bg), Create(losango, run_time=1.2))
        self.wait(0.5)

        # ══════════════════════════════════════════════════════════════════
        # ── 2) DIAGONAL MAIOR D (horizontal) ──────────────────────────────
        # ══════════════════════════════════════════════════════════════════

        # Linha da diagonal D
        diag_D = Line(L_l, L_r, color=RED, stroke_width=3)
        lbl_D  = self.T("D = ?", 22, RED).next_to(diag_D, DOWN, buff=0.3)
        self.play(Create(diag_D), Write(lbl_D))
        self.wait(0.4)

        # lados verticais do retângulo (tracejados) para mostrar a folga
        lado_esq = DashedLine(R_tl, R_bl, color=WHITE,
                              stroke_width=1.8, dash_length=0.12)
        lado_dir = DashedLine(R_tr, R_br, color=WHITE,
                              stroke_width=1.8, dash_length=0.12)
        self.play(Create(lado_esq), Create(lado_dir))

        # pontos no nível do vértice lateral do losango
        y_mid = L_l[1]
        pt_esq_rect = np.array([R_tl[0], y_mid, 0])
        pt_dir_rect = np.array([R_tr[0], y_mid, 0])

        # seta esq: lado do retângulo → vértice esquerdo
        arr_esq = DoubleArrow(pt_esq_rect, L_l,
                              color=ORANGE, stroke_width=2.5,
                              tip_length=0.18, buff=0.04)
        lbl_17_esq = self.T("17 cm", 19, ORANGE)
        lbl_17_esq.next_to(arr_esq, UP, buff=0.10)

        # seta dir: vértice direito → lado do retângulo
        arr_dir = DoubleArrow(L_r, pt_dir_rect,
                              color=ORANGE, stroke_width=2.5,
                              tip_length=0.18, buff=0.04)
        lbl_17_dir = self.T("17 cm", 19, ORANGE)
        lbl_17_dir.next_to(arr_dir, UP, buff=0.10)

        # seta comprimento total do retângulo (abaixo)
        arr_2m = DoubleArrow(
            R_bl + np.array([0, -0.38, 0]),
            R_br + np.array([0, -0.38, 0]),
            color=WHITE, stroke_width=2, tip_length=0.18, buff=0.0,
        )
        lbl_2m = self.T("2 m", 20, WHITE)
        lbl_2m.next_to(arr_2m, DOWN, buff=0.12)

        self.play(Create(arr_esq), Write(lbl_17_esq))
        self.play(Create(arr_dir), Write(lbl_17_dir))
        self.play(Create(arr_2m),  Write(lbl_2m))
        self.wait(0.8)

        # equação D à direita
        eq_D = VGroup(
            self.T("D = 2,00 - 2 x 0,17", 24, RED),
            self.T("D = 2,00 - 0,34 = 1,66 m", 24, RED),
        ).arrange(DOWN, buff=0.24)
        eq_D.to_edge(RIGHT, buff=0.35).shift(UP * 1.8)
        for e in eq_D:
            self.play(Write(e, run_time=0.8))
            self.wait(0.3)

        lbl_D2 = self.T("D = 1,66 m", 22, RED).next_to(diag_D, DOWN, buff=0.3)
        self.play(Transform(lbl_D, lbl_D2))
        self.wait(0.8)
        self._fo(eq_D)

        # ══════════════════════════════════════════════════════════════════
        # ── 3) DIAGONAL MENOR d (vertical) ────────────────────────────────
        # ══════════════════════════════════════════════════════════════════

        lado_top = DashedLine(R_tl, R_tr, color=WHITE,
                              stroke_width=1.8, dash_length=0.12)
        lado_bot = DashedLine(R_bl, R_br, color=WHITE,
                              stroke_width=1.8, dash_length=0.12)
        self.play(Create(lado_top), Create(lado_bot))

        diag_d = Line(L_t, L_b, color=YELLOW, stroke_width=3)
        lbl_d  = self.T("d = ?", 22, YELLOW).next_to(diag_d, RIGHT, buff=0.28)
        self.play(Create(diag_d), Write(lbl_d))
        self.wait(0.3)

        x_mid = L_t[0]
        pt_top_rect = np.array([x_mid, R_tl[1], 0])
        pt_bot_rect = np.array([x_mid, R_bl[1], 0])

        arr_top = DoubleArrow(pt_top_rect, L_t,
                              color=ORANGE, stroke_width=2.5,
                              tip_length=0.18, buff=0.04)
        lbl_17_top = self.T("17 cm", 19, ORANGE)
        lbl_17_top.next_to(arr_top, RIGHT, buff=0.10)

        arr_bot = DoubleArrow(L_b, pt_bot_rect,
                              color=ORANGE, stroke_width=2.5,
                              tip_length=0.18, buff=0.04)
        lbl_17_bot = self.T("17 cm", 19, ORANGE)
        lbl_17_bot.next_to(arr_bot, RIGHT, buff=0.10)

        # seta altura total do retângulo (à esquerda)
        arr_14 = DoubleArrow(
            R_tl + np.array([-0.44, 0, 0]),
            R_bl + np.array([-0.44, 0, 0]),
            color=WHITE, stroke_width=2, tip_length=0.18, buff=0.0,
        )
        lbl_14 = self.T("1,40 m", 20, WHITE)
        lbl_14.next_to(arr_14, LEFT, buff=0.12)

        self.play(Create(arr_top), Write(lbl_17_top))
        self.play(Create(arr_bot), Write(lbl_17_bot))
        self.play(Create(arr_14),  Write(lbl_14))
        self.wait(0.8)

        eq_d = VGroup(
            self.T("d = 1,40 - 2 x 0,17", 24, YELLOW),
            self.T("d = 1,40 - 0,34 = 1,06 m", 24, YELLOW),
        ).arrange(DOWN, buff=0.24)
        eq_d.to_edge(RIGHT, buff=0.35).next_to(eq_D, DOWN, buff=0.45)
        for e in eq_d:
            self.play(Write(e, run_time=0.8))
            self.wait(0.3)

        lbl_d2 = self.T("d = 1,06 m", 22, YELLOW).next_to(diag_d, RIGHT, buff=0.28)
        self.play(Transform(lbl_d, lbl_d2))
        self.wait(1)
        self._fo(eq_d)

        # ── 4) Limpa setas e mostra cálculo final ──────────────────────────
        self.play(
            FadeOut(VGroup(
                lado_esq, lado_dir, lado_top, lado_bot,
                arr_esq, arr_dir, arr_top, arr_bot,
                lbl_17_esq, lbl_17_dir, lbl_17_top, lbl_17_bot,
                arr_2m, lbl_2m, arr_14, lbl_14,
            )), run_time=0.6
        )

        calc = VGroup(
            self.formula("A_los  =  (D x d) / 2",       27),
            self.formula("A_los  =  (1,66 x 1,06) / 2", 27),
            self.formula("A_los  =  1,7596 / 2",        27),
            self.formula("A_los  =  0,8798  m²",        30),
        ).arrange(DOWN, buff=0.34)
        calc.to_edge(RIGHT, buff=0.4).shift(DOWN * 0.5)
        calc[-1].set_color(self.YELLOW_B)

        box = SurroundingRectangle(calc[-1], color=self.YELLOW_B,
                                   buff=0.15, stroke_width=2.5)

        for c in calc:
            self.play(Write(c, run_time=0.9))
            self.wait(0.4)
        self.play(Create(box))
        self.wait(3)

        self._fo(tit, rect_bg, losango, diag_D, diag_d,
                 lbl_D, lbl_d, calc, box)


    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 6 – Área verde = retângulo − losango  (transformação visual)
    # ══════════════════════════════════════════════════════════════════════════
    def slide_verde_final(self):
        tit = self.titulo("Parte a)  Area Verde  =  A_ret  -  A_los")
        tit.to_edge(UP)
        self.play(Write(tit))

        K = self.K
        offset_l = np.array([-2.5, 0, 0])
        t, l, b, r = self._losango_pts()
        t2, l2, b2, r2 = t+offset_l, l+offset_l, b+offset_l, r+offset_l

        # ── Retângulo cheio ───────────────────────────────────────────────
        rect = Rectangle(
            width=self.COMP * K, height=self.LARG * K,
            fill_color=self.GREEN_B, fill_opacity=0.80,
            stroke_color=WHITE, stroke_width=2.5,
        )
        rect.shift(offset_l)
        self.play(FadeIn(rect, scale=0.9), run_time=0.9)
        self.wait(0.5)

        # ── Aparece o losango recortando o retângulo ───────────────────────
        losango = Polygon(t2, l2, b2, r2,
                          fill_color="#0D0D1A",   # cor de fundo = "buraco"
                          fill_opacity=1.0,
                          stroke_color=self.YELLOW_B,
                          stroke_width=3)
        lbl_cut = self.T("- A_los", 26, self.YELLOW_B)
        lbl_cut.move_to(losango.get_center())

        self.play(Create(losango, run_time=1.2))
        self.play(Write(lbl_cut))
        self.wait(0.8)

        # seta visual
        seta_nota = self.detalhe("O losango 'retira' sua area do retangulo", 22)
        seta_nota.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(seta_nota))
        self.wait(1)

        # ── Cálculo ───────────────────────────────────────────────────────
        calc = VGroup(
            self.formula("A_verde  =  A_ret  -  A_los",     27),
            self.formula("A_verde  =  2,8  -  0,8798",      27),
            self.formula("A_verde  =  1,9202  m²",          32),
        ).arrange(DOWN, buff=0.38)
        calc.to_edge(RIGHT, buff=0.4).shift(UP * 0.3)
        calc[-1].set_color(self.GREEN_B)

        box = SurroundingRectangle(calc[-1], color=self.GREEN_B,
                                   buff=0.15, stroke_width=2.5)

        for c in calc:
            self.play(Write(c, run_time=0.9))
            self.wait(0.5)
        self.play(Create(box))

        # pisca a área verde
        for _ in range(2):
            self.play(rect.animate.set_fill(opacity=1.0), run_time=0.3)
            self.play(rect.animate.set_fill(opacity=0.55), run_time=0.3)

        self.wait(3)
        self._fo(tit, rect, losango, lbl_cut, seta_nota, calc, box)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 7 – Área do círculo
    # ══════════════════════════════════════════════════════════════════════════
    def slide_circulo_area(self):
        tit = self.titulo("Passo 3: Area do Circulo (A_circ)")
        tit.to_edge(UP)
        self.play(Write(tit))

        # Losango de fundo
        t, l, b, r = self._losango_pts()
        offset_l = np.array([-2.5, 0, 0])
        t2, l2, b2, r2 = t+offset_l, l+offset_l, b+offset_l, r+offset_l
        los_bg = Polygon(t2, l2, b2, r2,
                         fill_color=self.YELLOW_B, fill_opacity=0.3,
                         stroke_color=self.GRAY_T, stroke_width=1.5)

        # Círculo em destaque
        raio_m = self.RAIO * self.K
        circ = Circle(radius=raio_m,
                      fill_color=self.BLUE_B,
                      fill_opacity=0.85,
                      stroke_color=WHITE,
                      stroke_width=2.5)
        circ.shift(offset_l)

        self.play(FadeIn(los_bg), Create(circ, run_time=1))
        self.wait(0.5)

        # raio animado
        centro = circ.get_center()
        raio_line = Line(centro, centro + np.array([raio_m, 0, 0]),
                         color=RED, stroke_width=2.5)
        lbl_r = self.T("r = 35 cm = 0,35 m", 22, RED)
        lbl_r.next_to(raio_line, UP, buff=0.12)

        self.play(Create(raio_line), Write(lbl_r))
        self.wait(0.8)

        # cálculo
        calc = VGroup(
            self.formula("A_circ  =  pi * r²",                         27),
            self.formula("A_circ  =  (22/7) * (0,35)²",               27),
            self.formula("A_circ  =  (22/7) * (35/100)²",             26),
            self.formula("A_circ  =  (22/7) * (35² / 100²)",          26),
            self.formula("A_circ  =  22 * 35 * 35 / (7 * 10000)",     26),
            self.formula("A_circ  =  26 950 / 70 000",                 26),
            self.formula("A_circ  =  0,385  m²",                       30),
        ).arrange(DOWN, buff=0.32)
        calc.to_edge(RIGHT, buff=0.4).shift(UP * 0.5)
        calc[-1].set_color(self.BLUE_B)

        box = SurroundingRectangle(calc[-1], color=self.BLUE_B,
                                   buff=0.15, stroke_width=2.5)

        for c in calc:
            self.play(Write(c, run_time=0.7))
            self.wait(0.3)
        self.play(Create(box))
        self.wait(3)

        self._fo(tit, los_bg, circ, raio_line, lbl_r, calc, box)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 8 – Área amarela = losango − círculo  (transformação visual)
    # ══════════════════════════════════════════════════════════════════════════
    def slide_amarelo_area(self):
        tit = self.titulo("Parte b – Passo 1:  Area Amarela  =  A_los  -  A_circ")
        tit.to_edge(UP)
        self.play(Write(tit))

        offset_l = np.array([-2.5, 0, 0])
        t, l, b, r = self._losango_pts()
        t2, l2, b2, r2 = t+offset_l, l+offset_l, b+offset_l, r+offset_l

        # losango cheio
        losango = Polygon(t2, l2, b2, r2,
                          fill_color=self.YELLOW_B, fill_opacity=0.85,
                          stroke_color=WHITE, stroke_width=2.5)
        self.play(Create(losango, run_time=1))
        self.wait(0.5)

        # círculo "remove" a área
        raio_m = self.RAIO * self.K
        circ = Circle(radius=raio_m,
                      fill_color="#0D0D1A",
                      fill_opacity=1.0,
                      stroke_color=self.BLUE_B,
                      stroke_width=3)
        circ.shift(offset_l)
        lbl_cut = self.T("- A_circ", 26, self.BLUE_B)
        lbl_cut.move_to(circ.get_center())

        self.play(Create(circ, run_time=1))
        self.play(Write(lbl_cut))

        seta_nota = self.detalhe("O circulo 'retira' sua area do losango", 22)
        seta_nota.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(seta_nota))
        self.wait(0.8)

        # cálculo
        calc = VGroup(
            self.formula("A_amar  =  A_los  -  A_circ",     27),
            self.formula("A_amar  =  0,8798  -  0,385",     27),
            self.formula("A_amar  =  0,4948  m²",           32),
        ).arrange(DOWN, buff=0.4)
        calc.to_edge(RIGHT, buff=0.4).shift(UP * 0.3)
        calc[-1].set_color(self.YELLOW_B)

        box = SurroundingRectangle(calc[-1], color=self.YELLOW_B,
                                   buff=0.15, stroke_width=2.5)

        for c in calc:
            self.play(Write(c, run_time=0.9))
            self.wait(0.5)
        self.play(Create(box))
        self.wait(3)

        self._fo(tit, losango, circ, lbl_cut, seta_nota, calc, box)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 9 – % área amarela / área total
    # ══════════════════════════════════════════════════════════════════════════
    def slide_porcentagem(self):
        tit = self.titulo("Parte b – Passo 2:  Porcentagem Amarela")
        tit.to_edge(UP)
        self.play(Write(tit))

        # ── Barra visual de porcentagem ───────────────────────────────────
        barra_tot = Rectangle(width=7, height=0.7,
                              fill_color=self.GREEN_B, fill_opacity=0.7,
                              stroke_color=WHITE, stroke_width=1.5)
        barra_tot.shift(UP * 1.6)

        # 17.67% de 7 unidades = 1.937
        pct_w = 7 * 0.1767
        barra_amar = Rectangle(width=pct_w, height=0.7,
                               fill_color=self.YELLOW_B, fill_opacity=0.9,
                               stroke_color=WHITE, stroke_width=1.5)
        barra_amar.align_to(barra_tot, LEFT)
        barra_amar.shift(UP * 1.6)

        lbl_tot  = self.T("Area total = 2,8 m²",    22, self.GREEN_B)
        lbl_tot.next_to(barra_tot, DOWN, buff=0.12)
        lbl_amar = self.T("Amarelo = 17,67%",        22, self.YELLOW_B)
        lbl_amar.next_to(barra_amar, UP, buff=0.12)

        self.play(FadeIn(barra_tot), Write(lbl_tot))
        self.play(FadeIn(barra_amar, shift=RIGHT*0.2), Write(lbl_amar))
        self.wait(1)

        # ── Cálculo ───────────────────────────────────────────────────────
        calc = VGroup(
            self.formula("% amar  =  (A_amar / A_ret) x 100",   27),
            self.formula("% amar  =  (0,4948 / 2,8)  x 100",    27),
            self.formula("% amar  =  0,1767  x  100",            27),
            self.formula("% amar  =  17,67 %",                   34),
        ).arrange(DOWN, buff=0.40).shift(DOWN * 0.6)
        calc[-1].set_color(self.YELLOW_B)

        box = SurroundingRectangle(calc[-1], color=self.YELLOW_B,
                                   buff=0.18, stroke_width=2.5)

        for c in calc:
            self.play(Write(c, run_time=0.9))
            self.wait(0.5)
        self.play(Create(box))
        self.wait(3)

        self._fo(tit, barra_tot, barra_amar,
                 lbl_tot, lbl_amar, calc, box)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 10 – Resumo final com a bandeira completa
    # ══════════════════════════════════════════════════════════════════════════
    def slide_encerramento(self):
        tit = self.titulo("Resumo das Respostas")
        tit.to_edge(UP)
        self.play(Write(tit))

        # Bandeira em miniatura centralizada
        K = self.K * 0.55
        rect = Rectangle(
            width=self.COMP * K, height=self.LARG * K,
            fill_color=self.GREEN_B, fill_opacity=0.80,
            stroke_color=WHITE, stroke_width=2,
        )
        rect.shift(LEFT * 3.2)

        t, l, b, r = self._losango_pts()
        sc = 0.55
        offset = np.array([-3.2, 0, 0])
        t2, l2, b2, r2 = t*sc+offset, l*sc+offset, b*sc+offset, r*sc+offset
        los = Polygon(t2, l2, b2, r2,
                      fill_color=self.YELLOW_B, fill_opacity=0.90,
                      stroke_color=WHITE, stroke_width=2)

        raio_m = self.RAIO * self.K * 0.55
        circ = Circle(radius=raio_m,
                      fill_color=self.BLUE_B, fill_opacity=0.85,
                      stroke_color=WHITE, stroke_width=2)
        circ.shift(offset)

        self.play(FadeIn(rect), Create(los), Create(circ), run_time=1.2)

        # respostas
        resp = VGroup(
            self.T("a)  A_verde  =  1,9202  m²",     30, self.GREEN_B),
            self.T("b)  % amarelo  =  17,67 %",       30, self.YELLOW_B),
        ).arrange(DOWN, buff=0.55)
        resp.to_edge(RIGHT, buff=0.6).shift(UP * 0.3)

        box_a = SurroundingRectangle(resp[0], color=self.GREEN_B,  buff=0.18, stroke_width=2)
        box_b = SurroundingRectangle(resp[1], color=self.YELLOW_B, buff=0.18, stroke_width=2)

        for r_item, box in zip(resp, [box_a, box_b]):
            self.play(Write(r_item, run_time=0.9))
            self.play(Create(box))
            self.wait(0.5)

        self.wait(4)
        self.play(FadeOut(VGroup(tit, rect, los, circ, resp, box_a, box_b)))
