from manim import *
import numpy as np


class TroncoPiramide(Scene):
    """
    Dedução da fórmula do Volume de um Tronco de Pirâmide.
    Baseado nos slides 33-38 de "piramides_final" (Matemática 4 - UTFPR).

    Rodar com:
        manim -pql tronco_piramide.py TroncoPiramide     (rascunho rápido)
        manim -pqh tronco_piramide.py TroncoPiramide     (qualidade final)
    """

    # ── Paleta de cores ───────────────────────────────────────────────
    GOLD    = "#FFD700"
    GRAY_T  = "#BDC3C7"
    BG      = "#0D0D1A"
    RED_T   = "#E74C3C"
    BLUE_T  = "#3498DB"
    GREEN_T = "#27AE60"
    PURPLE  = "#9B59B6"

    # ── Helpers de texto ──────────────────────────────────────────────
    def T(self, txt, size=30, color=WHITE):
        return Text(txt, font_size=size, color=color, font="DejaVu Sans")

    def titulo(self, txt, size=36):
        return self.T(txt, size, self.GOLD)

    def formula(self, txt, size=28):
        return self.T(txt, size, WHITE)

    def detalhe(self, txt, size=22):
        return self.T(txt, size, self.GRAY_T)

    def _fo(self, *mobs):
        self.play(*[FadeOut(m) for m in mobs if m is not None], run_time=0.7)

    def novo_titulo(self, txt):
        """Cria e escreve o título padrão de um slide, já no topo."""
        tit = self.titulo(txt)
        tit.to_edge(UP, buff=0.4)
        self.play(Write(tit, run_time=1.0))
        return tit

    # ══════════════════════════════════════════════════════════════════
    # CONSTRUÇÃO GEOMÉTRICA DO TRONCO DE PIRÂMIDE
    # ══════════════════════════════════════════════════════════════════
    def build_figure(self):
        """
        Constroi o tronco de pirâmide VABCD / VA'B'C'D' com perspectiva
        simples. Os pontos A', B', C', D' são calculados como pontos
        sobre os segmentos VA, VB, VC, VD (garantindo que a face de
        cima seja de fato uma seção plana da pirâmide -- semelhante à
        base, como exige o argumento de semelhança da dedução).
        Retorna um dicionário com todas as peças, para reuso/realce
        em slides posteriores.
        """
        V = np.array([1.0, 2.6, 0.0])
        A = np.array([-1.9, -2.3, 0.0])
        B = np.array([2.6, -2.3, 0.0])
        C = np.array([3.6, -1.3, 0.0])
        D = np.array([-0.9, -1.3, 0.0])

        r = 0.4  # fração VA'/VA  ->  define a altura d/h = r
        Ap = V + r * (A - V)
        Bp = V + r * (B - V)
        Cp = V + r * (C - V)
        Dp = V + r * (D - V)

        base_y = A[1]
        cut_y = Ap[1]
        V_y = V[1]

        # ── faces preenchidas (verde, como no slide original) ─────────
        base_face = Polygon(A, B, C, D, stroke_color=self.GREEN_T,
                             fill_color=self.GREEN_T, fill_opacity=0.30,
                             stroke_width=2)
        top_face = Polygon(Ap, Bp, Cp, Dp, stroke_color=self.GREEN_T,
                            fill_color=self.GREEN_T, fill_opacity=0.55,
                            stroke_width=2)
        side_face_1 = Polygon(A, B, Bp, Ap, stroke_color=self.GREEN_T,
                               fill_color=self.GREEN_T, fill_opacity=0.42,
                               stroke_width=2)
        side_face_2 = Polygon(B, C, Cp, Bp, stroke_color=self.GREEN_T,
                               fill_color=self.GREEN_T, fill_opacity=0.42,
                               stroke_width=2)
        fig_faces = VGroup(base_face, side_face_1, side_face_2, top_face)

        # ── arestas visíveis (sólidas) ─────────────────────────────────
        fig_solid_edges = VGroup(
            Line(A, B, stroke_width=2.5, color=WHITE),
            Line(B, C, stroke_width=2.5, color=WHITE),
            Line(Ap, Bp, stroke_width=2.5, color=WHITE),
            Line(Bp, Cp, stroke_width=2.5, color=WHITE),
            Line(A, Ap, stroke_width=2.5, color=WHITE),
            Line(B, Bp, stroke_width=2.5, color=WHITE),
            Line(C, Cp, stroke_width=2.5, color=WHITE),
        )

        # ── arestas ocultas (tracejadas) ───────────────────────────────
        fig_dashed_edges = VGroup(
            DashedLine(C, D, dash_length=0.1, stroke_width=1.8, color=self.GRAY_T),
            DashedLine(D, A, dash_length=0.1, stroke_width=1.8, color=self.GRAY_T),
            DashedLine(Cp, Dp, dash_length=0.1, stroke_width=1.8, color=self.GRAY_T),
            DashedLine(Dp, Ap, dash_length=0.1, stroke_width=1.8, color=self.GRAY_T),
            DashedLine(D, Dp, dash_length=0.1, stroke_width=1.8, color=self.GRAY_T),
        )

        # ── "pirâmide fantasma" -- linhas do ápice V até a base ────────
        fig_apex_lines = VGroup(*[
            DashedLine(V, P, dash_length=0.08, stroke_width=1.5, color=self.GRAY_T)
            for P in (A, B, C, D)
        ])

        # ── rótulos dos vértices ────────────────────────────────────────
        V_label = self.T("V", 24, WHITE).next_to(V, UP, buff=0.12)
        A_label = self.T("A", 22, WHITE).next_to(A, DOWN + LEFT, buff=0.08)
        B_label = self.T("B", 22, WHITE).next_to(B, DOWN + RIGHT, buff=0.08)
        C_label = self.T("C", 22, WHITE).next_to(C, RIGHT, buff=0.08)
        D_label = self.T("D", 22, WHITE).next_to(D, LEFT, buff=0.08)
        Ap_label = self.T("A'", 20, self.GRAY_T).next_to(Ap, LEFT, buff=0.06)
        Bp_label = self.T("B'", 20, self.GRAY_T).next_to(Bp, DOWN + RIGHT, buff=0.06)
        Cp_label = self.T("C'", 20, self.GRAY_T).next_to(Cp, RIGHT, buff=0.06)
        Dp_label = self.T("D'", 20, self.GRAY_T).next_to(Dp, UP + LEFT, buff=0.06)
        fig_vertex_labels = VGroup(V_label, A_label, B_label, C_label, D_label,
                                    Ap_label, Bp_label, Cp_label, Dp_label)

        # ── rótulos das áreas ────────────────────────────────────────────
        SB_label = self.T("S_B", 22, WHITE).move_to((A + B + C + D) / 4 + DOWN * 0.15)
        Sb_label = self.T("S_b", 18, WHITE).move_to((Ap + Bp + Cp + Dp) / 4)
        fig_area_labels = VGroup(SB_label, Sb_label)

        # ── setas verticais de altura (d, h, k) ──────────────────────────
        x_left = min(A[0], D[0])
        x_d = x_left - 1.7
        x_h = x_left - 1.0
        x_k = x_left - 0.4

        d_arrow = DoubleArrow(np.array([x_d, cut_y, 0]), np.array([x_d, V_y, 0]),
                               buff=0, stroke_width=2.2, tip_length=0.15, color=self.PURPLE)
        d_label = self.T("d", 22, self.PURPLE).next_to(d_arrow, RIGHT, buff=0.08)

        h_arrow = DoubleArrow(np.array([x_h, base_y, 0]), np.array([x_h, V_y, 0]),
                               buff=0, stroke_width=2.2, tip_length=0.15, color=self.GOLD)
        h_label = self.T("h", 22, self.GOLD).next_to(h_arrow, RIGHT, buff=0.08)

        k_arrow = DoubleArrow(np.array([x_k, base_y, 0]), np.array([x_k, cut_y, 0]),
                               buff=0, stroke_width=2.2, tip_length=0.15, color=self.BLUE_T)
        k_label = self.T("k", 22, self.BLUE_T).next_to(k_arrow, RIGHT, buff=0.08)

        fig_arrows = VGroup(d_arrow, d_label, h_arrow, h_label, k_arrow, k_label)

        full_group = VGroup(fig_apex_lines, fig_faces, fig_solid_edges,
                             fig_dashed_edges, fig_vertex_labels,
                             fig_area_labels, fig_arrows)

        return {
            "group": full_group,
            "apex_lines": fig_apex_lines,
            "faces": fig_faces,
            "base_face": base_face,
            "top_face": top_face,
            "side_faces": VGroup(side_face_1, side_face_2),
            "solid_edges": fig_solid_edges,
            "dashed_edges": fig_dashed_edges,
            "vertex_labels": fig_vertex_labels,
            "SB_label": SB_label,
            "Sb_label": Sb_label,
            "d_arrow": VGroup(d_arrow, d_label),
            "h_arrow": VGroup(h_arrow, h_label),
            "k_arrow": VGroup(k_arrow, k_label),
        }

    # ══════════════════════════════════════════════════════════════════
    # CONSTRUCT
    # ══════════════════════════════════════════════════════════════════
    def construct(self):
        self.camera.background_color = self.BG
        self.slide_titulo()
        self.slide_figura()
        self.slide_setup_mini_figura()
        self.slide_definicao_volume()
        self.slide_semelhanca_d()
        self.slide_semelhanca_h()
        self.slide_combinando()
        self.slide_diferenca_cubos()
        self.slide_substituicao()
        self.slide_simplificacao()
        self.slide_encerramento()

    # ── Slide 1: título ────────────────────────────────────────────────
    def slide_titulo(self):
        t1 = self.titulo("Volume de um Tronco de Pirâmide", 40)
        t2 = self.detalhe("Dedução da Fórmula", 26)
        t3 = self.detalhe("Matemática 4 – UTFPR", 22)
        t1.move_to(UP * 0.6)
        t2.next_to(t1, DOWN, buff=0.4)
        t3.next_to(t2, DOWN, buff=0.3)
        self.play(Write(t1, run_time=1.4))
        self.play(FadeIn(t2), FadeIn(t3))
        self.wait(3)
        self._fo(t1, t2, t3)

    # ── Slide 2: construção da figura completa ──────────────────────────
    def slide_figura(self):
        tit = self.novo_titulo("O Tronco de Pirâmide")
        fig = self.build_figure()
        self._fig = fig

        # 1) "pirâmide fantasma" surge primeiro (linhas tracejadas do ápice)
        self.play(Create(fig["apex_lines"]), run_time=1.2)
        self.wait(0.3)

        # 2) base da pirâmide grande (S_B)
        self.play(FadeIn(fig["base_face"]), Create(VGroup(
            *[e for e in fig["solid_edges"] if e is fig["solid_edges"][0] or e is fig["solid_edges"][1]]
        )))
        self.play(Create(fig["dashed_edges"][0]), Create(fig["dashed_edges"][1]))
        self.play(Write(fig["SB_label"]))
        self.wait(0.4)

        # 3) corte que gera o tronco: face de cima (S_b) + paredes laterais
        self.play(
            FadeIn(fig["top_face"]),
            FadeIn(fig["side_faces"]),
            Create(fig["solid_edges"][2:]),
            Create(fig["dashed_edges"][2:]),
        )
        self.play(Write(fig["Sb_label"]))
        self.wait(0.4)

        # 4) rótulos dos vértices
        self.play(Write(fig["vertex_labels"]), run_time=1.2)
        self.wait(0.3)

        # 5) alturas h, k, d
        self.play(Create(fig["h_arrow"]))
        self.wait(0.5)
        self.play(Create(fig["k_arrow"]))
        self.wait(0.5)
        self.play(Create(fig["d_arrow"]))
        self.wait(0.6)

        legenda = self.detalhe(
            "Tronco = Pirâmide VABCD  menos  Pirâmide VA'B'C'D'", 22
        ).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(legenda))
        self.wait(3)
        self._fo(tit, legenda)
        # a figura (self._fig["group"]) permanece na tela

    # ── Slide 3: encolhe a figura para o canto e mantém visível ─────────
    def slide_setup_mini_figura(self):
        fig_group = self._fig["group"]
        self.play(fig_group.animate.scale(0.42).to_corner(UR, buff=0.25))
        self.wait(0.3)

    # ── Slide 4: definição do volume do tronco ───────────────────────────
    def slide_definicao_volume(self):
        tit = self.novo_titulo("Volume do Tronco: Definição")

        l1 = self.formula("V_tronco = V(VABCD) - V(VA'B'C'D')", 26)
        l2 = self.formula("V(VABCD) = (1/3) S_B h", 26)
        l3 = self.formula("V(VA'B'C'D') = (1/3) S_b (h - k)", 26)
        l4 = self.detalhe("(h - k) = d", 24)
        grupo = VGroup(l1, l2, l3, l4).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        grupo.move_to(LEFT * 2.3)

        self.play(Write(l1, run_time=0.9))
        self.wait(0.4)
        self.play(Write(l2, run_time=0.9))
        self.play(Indicate(self._fig["base_face"]), Indicate(self._fig["SB_label"]),
                   Indicate(self._fig["h_arrow"]), run_time=0.9)
        self.wait(0.4)
        self.play(Write(l3, run_time=0.9))
        self.play(Indicate(self._fig["top_face"]), Indicate(self._fig["Sb_label"]),
                   Indicate(self._fig["k_arrow"]), run_time=0.9)
        self.wait(0.4)
        self.play(Write(l4, run_time=0.7))
        self.play(Indicate(self._fig["d_arrow"]), run_time=0.7)
        self.wait(0.5)

        resultado = self.formula("(1)   V_tronco = (1/3) (S_B h - S_b d)", 28)
        resultado.set_color(YELLOW).next_to(grupo, DOWN, buff=0.6)
        box = SurroundingRectangle(resultado, color=YELLOW, buff=0.18, stroke_width=2.5)
        self.play(Write(resultado), Create(box))
        self.wait(3)
        self._fo(tit, grupo, resultado, box)

    # ── Slide 5: semelhança de pirâmides -> fórmula de d ─────────────────
    def slide_semelhanca_d(self):
        tit = self.novo_titulo("Semelhança de Pirâmides")

        intro = self.detalhe("VABCD e VA'B'C'D' são pirâmides semelhantes", 22)
        l1 = self.formula("S_b / S_B = (d/h)²", 26)
        l2 = self.formula("d/h = √S_b / √S_B", 26)
        l3 = self.detalhe("h = d + k", 24)
        l4 = self.formula("d √S_B = h √S_b", 26)
        l5 = self.formula("d √S_B = (d + k) √S_b", 26)
        l6 = self.formula("d (√S_B - √S_b) = k √S_b", 26)

        grupo = VGroup(intro, l1, l2, l3, l4, l5, l6).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        grupo.scale(0.95).move_to(LEFT * 2.3)

        self.play(FadeIn(intro))
        self.wait(0.3)
        for linha in (l1, l2, l3, l4, l5, l6):
            self.play(Write(linha, run_time=0.8))
            self.wait(0.35)
        self.play(Indicate(self._fig["d_arrow"]), Indicate(self._fig["h_arrow"]),
                   Indicate(self._fig["k_arrow"]), run_time=0.8)
        self.wait(0.4)

        resultado = self.formula("(2)   d = k√S_b / (√S_B - √S_b)", 28)
        resultado.set_color(YELLOW).next_to(grupo, DOWN, buff=0.5)
        box = SurroundingRectangle(resultado, color=YELLOW, buff=0.18, stroke_width=2.5)
        self.play(Write(resultado), Create(box))
        self.wait(3)
        self._fo(tit, grupo, resultado, box)

    # ── Slide 6: fórmula de h ─────────────────────────────────────────────
    def slide_semelhanca_h(self):
        tit = self.novo_titulo("Altura da Pirâmide Maior")

        l1 = self.formula("h - k = d   →   h = d + k", 26)
        l2 = self.formula("h = k√S_b/(√S_B - √S_b) + k", 26)
        l3 = self.formula("h = [k√S_b + k√S_B - k√S_b] / (√S_B - √S_b)", 24)
        grupo = VGroup(l1, l2, l3).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        grupo.move_to(LEFT * 2.0)

        for linha in (l1, l2, l3):
            self.play(Write(linha, run_time=0.9))
            self.wait(0.4)
        self.play(Indicate(self._fig["h_arrow"]), run_time=0.8)
        self.wait(0.4)

        resultado = self.formula("(3)   h = k√S_B / (√S_B - √S_b)", 28)
        resultado.set_color(YELLOW).next_to(grupo, DOWN, buff=0.6)
        box = SurroundingRectangle(resultado, color=YELLOW, buff=0.18, stroke_width=2.5)
        self.play(Write(resultado), Create(box))
        self.wait(3)
        self._fo(tit, grupo, resultado, box)

    # ── Slide 7: combinando (1), (2) e (3) ────────────────────────────────
    def slide_combinando(self):
        tit = self.novo_titulo("Combinando os Resultados")

        l1 = self.formula("V_tronco = (1/3)(S_B·h - S_b·d)", 26)
        l2 = self.formula(
            "= (1/3)[S_B·(k√S_B/(√S_B-√S_b)) - S_b·(k√S_b/(√S_B-√S_b))]", 20
        )
        l3 = self.formula("= (k/3)·[(√S_B)³ - (√S_b)³] / (√S_B - √S_b)", 24)
        grupo = VGroup(l1, l2, l3).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        grupo.move_to(LEFT * 1.9)

        self.play(Write(l1, run_time=0.9))
        self.wait(0.4)
        self.play(Write(l2, run_time=1.1))
        self.wait(0.5)
        self.play(Write(l3, run_time=1.0))
        self.wait(0.5)

        box = SurroundingRectangle(l3, color=YELLOW, buff=0.18, stroke_width=2.5)
        self.play(Create(box))
        self.wait(3)
        self._fo(tit, grupo, box)

    # ── Slide 8: diferença de dois cubos ──────────────────────────────────
    def slide_diferenca_cubos(self):
        tit = self.novo_titulo("Diferença de Dois Cubos")

        nome = self.detalhe("Um resultado de álgebra:", 24)
        ident = self.formula("x³ - y³ = (x - y)(x² + xy + y²)", 30)
        ident.set_color(self.GOLD)
        box = SurroundingRectangle(ident, color=self.GOLD, buff=0.25, stroke_width=2.5)
        box.move_to(DOWN * .5)

        grupo = VGroup(nome, ident).arrange(DOWN, buff=0.7)
        self.play(FadeIn(nome))
        self.wait(0.5)
        self.play(Write(ident, run_time=1.2), Create(box))
        self.wait(3)
        self._fo(tit, grupo, box)

    # ── Slide 9: substituição na identidade ───────────────────────────────
    def slide_substituicao(self):
        tit = self.novo_titulo("Aplicando a Identidade")

        l1 = self.formula("x = √S_B  ,   y = √S_b", 26)
        l2 = self.formula(
            "(√S_B)³-(√S_b)³ = (√S_B-√S_b)·[(√S_B)²+√S_B√S_b+(√S_b)²]", 19
        )
        l3 = self.formula("= (√S_B - √S_b)·[S_B + √(S_B·S_b) + S_b]", 24)
        l3.set_color(YELLOW)

        grupo = VGroup(l1, l2, l3).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        grupo.move_to(LEFT * 1.7)

        self.play(Write(l1, run_time=0.8))
        self.wait(0.4)
        self.play(Write(l2, run_time=1.2))
        self.wait(0.5)
        self.play(Write(l3, run_time=1.0))
        self.wait(0.5)

        box = SurroundingRectangle(l3, color=YELLOW, buff=0.18, stroke_width=2.5)
        self.play(Create(box))
        self.wait(3)
        self._fo(tit, grupo, box)

    # ── Slide 10: simplificação final ──────────────────────────────────────
    def slide_simplificacao(self):
        tit = self.novo_titulo("Simplificando")

        expr = self.formula(
            "V_tronco = (k/3)·[(√S_B-√S_b)(S_B+√(S_B·S_b)+S_b)] / (√S_B-√S_b)",
            19,
        )
        expr.move_to(UP * 1.1)
        self.play(Write(expr, run_time=1.3))
        self.wait(0.6)

        nota = self.detalhe("os termos (√S_B - √S_b) se cancelam", 22, )
        nota.set_color(self.RED_T)
        nota.next_to(expr, DOWN, buff=0.5)

        # marca de cancelamento (linha diagonal, estilo "corte")
        risco1 = Line(expr.get_left() + RIGHT * 1.55 + DOWN * 0.12,
                      expr.get_left() + RIGHT * 3.15 + UP * 0.12,
                      color=self.RED_T, stroke_width=2.5)
        risco2 = Line(expr.get_right() + LEFT * 1.55 + DOWN * 0.12,
                      expr.get_right() + LEFT * 3.15 + UP * 0.12,
                      color=self.RED_T, stroke_width=2.5)

        self.play(Create(risco1), Create(risco2), FadeIn(nota))
        self.wait(1.5)

        resultado = self.formula("V_tronco = (k/3) (S_B + √(S_B·S_b) + S_b)", 30)
        resultado.set_color(YELLOW)
        resultado.next_to(nota, DOWN, buff=0.8)
        box = SurroundingRectangle(resultado, color=YELLOW, buff=0.2, stroke_width=3)

        self.play(
            Transform(VGroup(expr, risco1, risco2), VGroup(expr, risco1, risco2).copy().fade(0.6)),
            run_time=0.5,
        )
        self.play(Write(resultado), Create(box))
        self.wait(3)

        # a figura "pisca" para celebrar o resultado final
        for _ in range(2):
            self.play(self._fig["top_face"].animate.set_fill(color=YELLOW, opacity=0.8), run_time=0.3)
            self.play(self._fig["top_face"].animate.set_fill(color=self.GREEN_T, opacity=0.55), run_time=0.3)

        self.wait(1)
        self._fo(tit, expr, risco1, risco2, nota, resultado, box, self._fig["group"])

    # ── Slide 11: encerramento ──────────────────────────────────────────────
    def slide_encerramento(self):
        t1 = self.titulo("Dedução concluída!", 42)
        t2 = self.formula("V_tronco = (k/3) (S_B + √(S_B·S_b) + S_b)", 30)
        t2.set_color(YELLOW)
        t3 = self.detalhe("Matemática 4 – UTFPR", 22)
        t2.next_to(t1, DOWN, buff=0.55)
        t3.next_to(t2, DOWN, buff=0.4)
        self.play(Write(t1))
        self.play(FadeIn(t2))
        self.play(FadeIn(t3))
        self.wait(4)
        self.play(FadeOut(VGroup(t1, t2, t3)))