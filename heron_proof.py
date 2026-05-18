from manim import *
import numpy as np


def mid(p1, p2):
    return (np.array(p1) + np.array(p2)) / 2


# ── Posições fixas do triângulo principal ─────────────────────────────────────
A_PT = np.array([-0.8,  2.4, 0])
B_PT = np.array([-3.8, -1.6, 0])
C_PT = np.array([ 3.8, -1.6, 0])
H_PT = np.array([A_PT[0], B_PT[1], 0])   # pé da altura


class HeronProof(Scene):

    GOLD    = "#FFD700"
    RED_T   = "#E74C3C"
    BLUE_T  = "#3498DB"
    GREEN_T = "#27AE60"
    PURPLE  = "#9B59B6"
    GRAY_T  = "#BDC3C7"
    BG      = "#0D0D1A"

    # ── helpers de texto ──────────────────────────────────────────────────────
    def T(self, txt, size=30, color=WHITE):
        return Text(txt, font_size=size, color=color, font="DejaVu Sans")

    def titulo(self, txt, size=36):
        return self.T(txt, size, self.GOLD)

    def formula(self, txt, size=28):
        return self.T(txt, size, WHITE)

    def detalhe(self, txt, size=22):
        return self.T(txt, size, self.GRAY_T)

    def _fadeout_all(self, *mobs):
        self.play(*[FadeOut(m) for m in mobs if m is not None], run_time=0.8)

    # ══════════════════════════════════════════════════════════════════════════
    def construct(self):
        self.camera.background_color = self.BG
        self.slide_titulo()
        self.slide_triangulo_completo()
        self.slide_pitagoras_visual()
        self.slide_isolar_x()
        self.slide_h2()
        self.slide_desenvolvimento()
        self.slide_semperimetro()
        self.slide_formula_final()
        self.slide_exemplo()
        self.slide_encerramento()

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 1 – Título
    # ══════════════════════════════════════════════════════════════════════════
    def slide_titulo(self):
        t1 = self.titulo("Dedução da Fórmula de Heron", 44)
        t2 = self.detalhe("Área do triângulo a partir dos três lados", 28)
        t3 = self.detalhe("Matemática 4 – UTFPR", 22)
        t2.next_to(t1, DOWN, buff=0.4)
        t3.next_to(t2, DOWN, buff=0.3)
        self.play(Write(t1, run_time=1.5))
        self.play(FadeIn(t2), FadeIn(t3))
        self.wait(3)
        self._fadeout_all(t1, t2, t3)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 2 – Triângulo completo com todos os rótulos
    # ══════════════════════════════════════════════════════════════════════════
    def slide_triangulo_completo(self):
        tit = self.titulo("Triângulo ABC: base a, lados b e c, altura h")
        tit.to_edge(UP)
        self.play(Write(tit))

        A, B, C, H = A_PT, B_PT, C_PT, H_PT

        # triângulo principal
        tri = Polygon(A, B, C,
                      color=WHITE,
                      fill_color="#1a3a4a",
                      fill_opacity=0.35,
                      stroke_width=2.5)
        self.play(Create(tri, run_time=1.5))

        # vértices
        lA = self.T("A", 26).next_to(A, UP,    buff=0.12)
        lB = self.T("B", 26).next_to(B, LEFT,  buff=0.12)
        lC = self.T("C", 26).next_to(C, RIGHT, buff=0.12)
        self.play(Write(lA), Write(lB), Write(lC))

        # altura tracejada
        h_line = DashedLine(A, H, color=YELLOW, stroke_width=2.5)
        sq = Square(side_length=0.2, color=YELLOW, stroke_width=1.5)
        sq.move_to(H + np.array([0.1, 0.1, 0]))
        lH = self.T("H", 22).next_to(H, DOWN+LEFT*0.5, buff=0.1)
        lh = self.T("h", 24, YELLOW).next_to(mid(A, H), RIGHT, buff=0.12)
        self.play(Create(h_line), Create(sq), Write(lH), Write(lh))

        # base
        la = self.T("a", 26).next_to(mid(B, C), DOWN, buff=0.4)
        self.play(Write(la))

        # segmentos x e a-x com braces
        brace_bh = Brace(Line(B, H), direction=DOWN, color=self.BLUE_T)
        brace_hc = Brace(Line(H, C), direction=DOWN, color=self.BLUE_T)
        lx  = self.T("x",   22, self.BLUE_T)
        lax = self.T("a-x", 22, self.BLUE_T)
        brace_bh.put_at_tip(lx,  buff=0.12)
        brace_hc.put_at_tip(lax, buff=0.12)
        self.play(
            FadeIn(brace_bh), FadeIn(brace_hc),
            Write(lx), Write(lax)
        )

        # lados c e b
        lc = self.T("c", 26, self.GREEN_T).next_to(mid(A, B), LEFT,  buff=0.12)
        lb = self.T("b", 26, self.GREEN_T).next_to(mid(A, C), RIGHT, buff=0.12)
        self.play(Write(lc), Write(lb))

        self.wait(3)

        # guarda para o próximo slide
        self._tri_group = VGroup(
            tri, lA, lB, lC, h_line, sq, lH, lh,
            la, brace_bh, brace_hc, lx, lax, lc, lb
        )
        self._fadeout_all(tit)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 3 – Pitágoras VISUAL: divide triângulo grande nos dois sub-tri
    # ══════════════════════════════════════════════════════════════════════════
    def slide_pitagoras_visual(self):
        A, B, C, H = A_PT, B_PT, C_PT, H_PT

        tit = self.titulo("Pitágoras nos dois triângulos retângulos")
        tit.to_edge(UP)
        self.play(Write(tit))

        # ── Redesenha o triângulo grande como contexto ─────────────────────
        self.play(FadeOut(self._tri_group))

        tri_bg = Polygon(A, B, C,
                         color=self.GRAY_T,
                         fill_opacity=0,
                         stroke_width=1.5,
                         stroke_opacity=0.5)
        h_line_bg = DashedLine(A, H, color=YELLOW, stroke_width=2, stroke_opacity=0.6)
        sq_bg = Square(side_length=0.2, color=YELLOW, stroke_width=1.2, stroke_opacity=0.6)
        sq_bg.move_to(H + np.array([0.1, 0.1, 0]))

        lA2 = self.T("A", 24).next_to(A, UP,    buff=0.12)
        lB2 = self.T("B", 24).next_to(B, LEFT,  buff=0.12)
        lC2 = self.T("C", 24).next_to(C, RIGHT, buff=0.12)
        lH2 = self.T("H", 22).next_to(H, DOWN+LEFT*0.5, buff=0.1)
        lh2 = self.T("h", 22, YELLOW).next_to(mid(A, H), RIGHT, buff=0.1)
        lx2 = self.T("x",   22, self.BLUE_T).next_to(mid(B, H), DOWN, buff=0.2)
        lax2= self.T("a-x", 22, self.BLUE_T).next_to(mid(H, C), DOWN, buff=0.2)
        lc2 = self.T("c", 24, self.GREEN_T).next_to(mid(A, B), LEFT,  buff=0.1)
        lb2 = self.T("b", 24, self.GREEN_T).next_to(mid(A, C), RIGHT, buff=0.1)

        self.play(
            Create(tri_bg), Create(h_line_bg), Create(sq_bg),
            Write(lA2), Write(lB2), Write(lC2), Write(lH2), Write(lh2),
            Write(lx2), Write(lax2), Write(lc2), Write(lb2),
            run_time=1
        )

        # ── Ilumina triângulo ESQUERDO (AHB) ──────────────────────────────
        tri_left = Polygon(A, B, H,
                           color=self.BLUE_T,
                           fill_color=self.BLUE_T,
                           fill_opacity=0.45,
                           stroke_width=3)

        label_left = self.T("Triangulo AHB", 24, self.BLUE_T)
        label_left.move_to(np.array([-4, 0.4, 0]))

        self.play(Create(tri_left, run_time=1.0))
        self.play(Write(label_left))
        self.wait(0.8)

        eq_I = self.formula("(I)  c² = h² + x²   =>   h² = c² - x²", 28)
        eq_I.set_color(self.BLUE_T)
        eq_I.to_edge(DOWN).shift(UP * 0.55)
        self.play(Write(eq_I))
        self.wait(1.5)

        # ── Apaga esquerdo, ilumina triângulo DIREITO (AHC) ───────────────
        tri_right = Polygon(A, H, C,
                            color=self.PURPLE,
                            fill_color=self.PURPLE,
                            fill_opacity=0.45,
                            stroke_width=3)

        label_right = self.T("Triangulo AHC", 24, self.PURPLE)
        label_right.move_to(np.array([4, 0.4, 0]))

        self.play(
            FadeOut(tri_left), FadeOut(label_left),
            Create(tri_right, run_time=1.0)
        )
        self.play(Write(label_right))
        self.wait(0.8)

        eq_II = self.formula("(II)  b² = h² + (a-x)²", 28)
        eq_II.set_color(self.PURPLE)
        eq_II.next_to(eq_I, UP, buff=0.25)
        self.play(Write(eq_II))
        self.wait(1.5)

        # ── Mostra os DOIS ao mesmo tempo ────────────────────────────────
        tri_left2 = Polygon(A, B, H,
                            color=self.BLUE_T,
                            fill_color=self.BLUE_T,
                            fill_opacity=0.30,
                            stroke_width=2.5)
        self.play(Create(tri_left2))

        nota = self.detalhe(
            "Substituiremos (I) em (II) para eliminar h² e encontrar x", 22
        )
        nota.next_to(eq_II, DOWN, buff=0.75)
        self.play(FadeIn(nota))
        self.wait(3)

        self._fadeout_all(
            tit, tri_bg, h_line_bg, sq_bg,
            lA2, lB2, lC2, lH2, lh2, lx2, lax2, lc2, lb2,
            tri_left2, tri_right,
            label_right, eq_I, eq_II, nota
        )

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 4 – Isolar x (álgebra passo a passo com mini-triângulo)
    # ══════════════════════════════════════════════════════════════════════════
    def slide_isolar_x(self):
        tit = self.titulo("Substituindo (I) em (II): isolando x")
        tit.to_edge(UP)
        self.play(Write(tit))

        # mini-triângulo de referência à esquerda
        sc = 0.45
        offset = np.array([-3.8, 0.0, 0])
        A2 = A_PT * sc + offset
        B2 = B_PT * sc + offset
        C2 = C_PT * sc + offset
        H2 = H_PT * sc + offset

        mini    = Polygon(A2, B2, C2, color=self.GRAY_T,
                          fill_opacity=0, stroke_width=1.5)
        h_mini  = DashedLine(A2, H2, color=YELLOW, stroke_width=1.5)
        sq_mini = Square(side_length=0.09, color=YELLOW, stroke_width=1)
        sq_mini.move_to(H2 + np.array([0.045, 0.045, 0]))
        left_m  = Polygon(A2, B2, H2, color=self.BLUE_T,
                          fill_color=self.BLUE_T, fill_opacity=0.35, stroke_width=1.5)
        right_m = Polygon(A2, H2, C2, color=self.PURPLE,
                          fill_color=self.PURPLE, fill_opacity=0.35, stroke_width=1.5)

        self.play(
            Create(mini), Create(h_mini), Create(sq_mini),
            Create(left_m), Create(right_m)
        )

        # passos algébricos
        passos = VGroup(
            self.formula("b² = c² - x² + (a-x)²",        28),
            self.formula("b² = c² - x² + a² - 2ax + x²", 28),
            self.formula("b² = c² + a² - 2ax",            28),
            self.formula("2ax = a² + c² - b²",            28),
        ).arrange(DOWN, buff=0.42)
        passos.shift(RIGHT * 1.8 + UP * 0.3)

        resultado = self.formula("x  =  (a² - b² + c²) / (2a)", 32)
        resultado.set_color(YELLOW)
        resultado.next_to(passos, DOWN, buff=0.4)
        box = SurroundingRectangle(resultado, color=YELLOW, buff=0.18,
                                   stroke_width=2)

        for p in passos:
            self.play(Write(p, run_time=0.9))
            self.wait(0.4)
        self.play(Write(resultado), Create(box))
        self.wait(3)

        self._fadeout_all(
            tit, mini, h_mini, sq_mini, left_m, right_m,
            passos, resultado, box
        )

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 5 – Calcular h² com destaque visual do triângulo AHB
    # ══════════════════════════════════════════════════════════════════════════
    def slide_h2(self):
        tit = self.titulo("Calculando h² em função de a, b, c")
        tit.to_edge(UP)
        self.play(Write(tit))

        A, B, C, H = A_PT, B_PT, C_PT, H_PT

        tri_bg  = Polygon(A, B, C, color=self.GRAY_T,
                          fill_opacity=0, stroke_width=1.5, stroke_opacity=0.5)
        h_bg    = DashedLine(A, H, color=YELLOW, stroke_width=2)
        sq_bg   = Square(side_length=0.2, color=YELLOW, stroke_width=1.2)
        sq_bg.move_to(H + np.array([0.1, 0.1, 0]))

        tri_ahb = Polygon(A, B, H,
                          color=self.BLUE_T,
                          fill_color=self.BLUE_T,
                          fill_opacity=0.45,
                          stroke_width=3)

        lc_s = self.T("c", 24, self.GREEN_T).next_to(mid(A, B), LEFT,  buff=0.1)
        lh_s = self.T("h", 22, YELLOW).next_to(mid(A, H), RIGHT, buff=0.1)
        lx_s = self.T("x", 22, self.BLUE_T).next_to(mid(B, H), DOWN,  buff=0.2)

        self.play(
            Create(h_bg), Create(sq_bg),
            Create(tri_ahb),
            Write(lc_s), Write(lh_s), Write(lx_s),
            run_time=1.2
        )
        self.wait(0.8)

        eq_group = VGroup(
            self.formula("h² = c² - x²",                               28),
            self.formula("x  = (a²-b²+c²)/(2a)  [calculado antes]",   24),
            self.formula("h² = c² - [(a²-b²+c²)/(2a)]²",              26),
            self.formula("h² = [4a²c² - (a²-b²+c²)²] / 4a²",         26),
        ).arrange(DOWN, buff=0.38)
        eq_group.to_edge(RIGHT, buff=0.05).shift(UP * 0.3)



        for eq in eq_group:
            self.play(Write(eq, run_time=0.9))
            self.wait(0.5)


        area_eq = self.formula("A = ah/2  =>  A² = a²h²/4", 28)
        area_eq.set_color(self.GREEN_T)
        area_eq.next_to(eq_group, DOWN, buff=0.45)
        self.play(Write(area_eq))
        self.wait(3)

        self._fadeout_all(
            tit, h_bg, sq_bg, tri_ahb,
            lc_s, lh_s, lx_s,
            eq_group, area_eq
        )

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 6 – Desenvolvimento algébrico de A²
    # ══════════════════════════════════════════════════════════════════════════
    def slide_desenvolvimento(self):
        tit = self.titulo("Desenvolvimento de A²")
        tit.to_edge(UP)
        self.play(Write(tit))

        passos = VGroup(
            self.formula("A² = (a²h²)/4 = [4a²c²-(a²-b²+c²)²] / 16",     25),
            self.formula("A² = [(2ac)² - (a²-b²+c²)²] / 16",              25),
            self.formula("  diferenca de quadrados:  P²-Q² = (P+Q)(P-Q)", 21),
            self.formula("A² = [2ac+(a²-b²+c²)] · [2ac-(a²-b²+c²)] / 16", 24),
            self.formula("A² = [(a+c)²-b²] · [b²-(a-c)²] / 16",           25),
        ).arrange(DOWN, buff=0.38).center()

        passos[2].set_color(YELLOW)

        for i, p in enumerate(passos):
            self.play(Write(p, run_time=1))
            if i == 1:
                self.wait(0.3)
                arrow = Arrow(
                    passos[1].get_bottom(),
                    passos[2].get_top(),
                    color=YELLOW, buff=0.05, stroke_width=2
                )
                self.play(Create(arrow))
                self.wait(0.5)
                self.play(FadeOut(arrow))
            else:
                self.wait(0.4)

        self.wait(2.5)
        self._fadeout_all(tit, passos)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 7 – Semiperímetro e fatoração
    # ══════════════════════════════════════════════════════════════════════════
    def slide_semperimetro(self):
        tit = self.titulo("Semiperímetro p e fatoração final")
        tit.to_edge(UP)
        self.play(Write(tit))

        semi = self.formula("p = (a + b + c) / 2    (semiperímetro)", 32)
        semi.shift(UP * 2.0)
        self.play(Write(semi))
        self.wait(0.8)

        rels = VGroup(
            self.detalhe("(a+c-b)/2  =  p - b", 25),
            self.detalhe("(a+b-c)/2  =  p - c", 25),
            self.detalhe("(b+c-a)/2  =  p - a", 25),
            self.detalhe("(a+b+c)/2  =  p",     25),
        ).arrange(DOWN, buff=0.28).next_to(semi, DOWN, buff=0.45)

        for r in rels:
            self.play(Write(r, run_time=0.7))
            self.wait(0.2)
        self.wait(0.6)

        fat_txt = self.formula(
            "A² = [(a+c-b)/2] · [(a+b-c)/2] · [(b+c-a)/2] · [(a+b+c)/2]", 22
        )
        fat_txt.next_to(rels, DOWN, buff=0.45)
        arrow1 = Arrow(rels[0].get_bottom(), fat_txt.get_top(),
                       color=YELLOW, stroke_width=1.5, buff=0.05)
        self.play(Write(fat_txt))
        self.wait(0.8)

        compacto = self.formula("A²  =  p · (p-a) · (p-b) · (p-c)", 36)
        compacto.set_color(YELLOW)
        compacto.next_to(fat_txt, DOWN, buff=0.45)
        box = SurroundingRectangle(compacto, color=YELLOW, buff=0.18, stroke_width=2.5)
        self.play(Write(compacto), Create(box))
        self.wait(3)

        self._fadeout_all(tit, semi, rels, fat_txt, compacto, box)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 8 – Fórmula final com triângulo decorativo
    # ══════════════════════════════════════════════════════════════════════════
    def slide_formula_final(self):
        bg = Rectangle(width=10, height=2.8,
                        fill_color="#1A1A2E", fill_opacity=1,
                        stroke_color=self.GOLD, stroke_width=3)

        tit_box = self.titulo("Formula de Heron", 36)
        tit_box.next_to(bg, UP, buff=0.3)

        formula = self.T("A  =  sqrt( p (p-a)(p-b)(p-c) )", 42, WHITE)

        nota = self.detalhe("onde  p = (a+b+c)/2  é o semiperímetro", 24)
        nota.next_to(bg, DOWN, buff=0.3)

        sc = 0.9
        A2 = np.array([ 0.0,  1.1, 0]) * sc + np.array([-5.5, -2.5, 0])
        B2 = np.array([-1.2, -0.5, 0]) * sc + np.array([-5.5, -2.5, 0])
        C2 = np.array([ 1.2, -0.5, 0]) * sc + np.array([-5.5, -2.5, 0])
        deco = Polygon(A2, B2, C2,
                       color=self.GOLD,
                       fill_color=self.GOLD,
                       fill_opacity=0.25,
                       stroke_width=2)

        self.play(FadeIn(bg))
        self.play(Write(tit_box))
        self.play(Write(formula))
        self.play(FadeIn(nota), Create(deco))
        self.wait(4)
        self._fadeout_all(bg, tit_box, formula, nota, deco)

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 9 – Exemplo numérico com triângulo animado
    # ══════════════════════════════════════════════════════════════════════════
    def slide_exemplo(self):
        tit = self.titulo("Exemplo:  a=20 cm,  b=c=26 cm")
        tit.to_edge(UP)
        self.play(Write(tit))

        # Triângulo isósceles  base=20, lados=26, h=24
        sc   = 0.13
        base = 20 * sc
        alt  = 24 * sc
        offset_tri = np.array([-3.6, 0.0, 0])

        Ex_B = np.array([-base, -alt/2, 0]) + offset_tri
        Ex_C = np.array([ base, -alt/2, 0]) + offset_tri
        Ex_A = np.array([  0.0,  alt/2, 0]) + offset_tri
        Ex_H = np.array([  0.0, -alt/2, 0]) + offset_tri

        tri_ex = Polygon(Ex_A, Ex_B, Ex_C,
                         color=self.GREEN_T,
                         fill_color=self.GREEN_T,
                         fill_opacity=0.3,
                         stroke_width=2.5)
        h_ex   = DashedLine(Ex_A, Ex_H, color=YELLOW, stroke_width=2)
        sq_ex  = Square(side_length=0.1, color=YELLOW, stroke_width=1.2)
        sq_ex.move_to(Ex_H + np.array([0.05, 0.05, 0]))

        l20  = self.T("20", 20      ).next_to(mid(Ex_B, Ex_C), DOWN, buff=0.15)
        l26a = self.T("26", 20, self.GREEN_T).next_to(mid(Ex_A, Ex_B), LEFT,  buff=0.1)
        l26b = self.T("26", 20, self.GREEN_T).next_to(mid(Ex_A, Ex_C), RIGHT, buff=0.1)
        l24  = self.T("24", 18, YELLOW      ).next_to(mid(Ex_A, Ex_H), RIGHT, buff=0.08)

        self.play(Create(tri_ex), Create(h_ex), Create(sq_ex))
        self.play(Write(l20), Write(l26a), Write(l26b), Write(l24))
        self.wait(0.8)

        passos = VGroup(
            self.formula("p = (26+26+20)/2  =  36",                   27),
            self.formula("A = sqrt( 36·(36-26)·(36-26)·(36-20) )",    25),
            self.formula("A = sqrt( 36 · 10 · 10 · 16 )",             27),
            self.formula("A = sqrt( 57 600 )",                         27),
        ).arrange(DOWN, buff=0.4)
        passos.to_edge(RIGHT, buff=0.5).shift(UP * 0.3)

        for p in passos:
            self.play(Write(p, run_time=0.9))
            self.wait(0.5)

        resultado = self.T("A  =  240  cm²", 40, YELLOW)
        resultado.next_to(passos, DOWN, buff=0.45)
        box = SurroundingRectangle(resultado, color=YELLOW, buff=0.18,
                                   stroke_width=2.5)
        self.play(Write(resultado), Create(box))

        # triângulo pisca
        for _ in range(2):
            self.play(tri_ex.animate.set_fill(color=YELLOW, opacity=0.6), run_time=0.3)
            self.play(tri_ex.animate.set_fill(color=self.GREEN_T, opacity=0.3), run_time=0.3)

        self.wait(3)
        self._fadeout_all(
            tit, tri_ex, h_ex, sq_ex, l20, l26a, l26b, l24,
            passos, resultado, box
        )

    # ══════════════════════════════════════════════════════════════════════════
    # SLIDE 10 – Encerramento
    # ══════════════════════════════════════════════════════════════════════════
    def slide_encerramento(self):
        A, B, C = A_PT * 0.6, B_PT * 0.6, C_PT * 0.6
        tri_end = Polygon(A, B, C,
                          color=self.GOLD,
                          fill_color=self.GOLD,
                          fill_opacity=0.2,
                          stroke_width=2.5)
        tri_end.shift(DOWN * 0.6)

        t1 = self.titulo("Dedução concluída!", 46)
        t2 = self.T("A  =  sqrt( p(p-a)(p-b)(p-c) )", 36, WHITE)
        t3 = self.detalhe("Matemática 4  –  UTFPR", 24)

        t1.shift(UP * 2.5)
        t2.next_to(t1, DOWN, buff=0.5)
        t3.next_to(t2, DOWN, buff=0.4)

        self.play(Create(tri_end, run_time=1.5))
        self.play(Write(t1))
        self.play(FadeIn(t2))
        self.wait(4)
        self.play(FadeOut(VGroup(t1, t2, tri_end)))