from manim import *
import numpy as np


class ConeAguaOleo(Scene):
    """
    Cone com água e óleo (ESPCEx-SP) -- Livro 360º Matemática Fundamental,
    Caderno de Atividades, pág. 169, exercício 10.

    Cone circular reto, vértice para baixo, raio da base R, altura h,
    completamente cheio de água (embaixo) e óleo (em cima), com a
    interface inicialmente na metade da altura. Abre-se uma torneira no
    vértice; quando TODA a água (e nenhum óleo) escoar, qual a altura do
    nível de óleo, medida a partir do vértice?

    Resposta:  Y = h * (7/8)^(1/3) = (h * cbrt(7)) / 2

    Rodar com:
        manim -pql cone_agua_oleo.py ConeAguaOleo
        manim -pqh cone_agua_oleo.py ConeAguaOleo
    """

    # ── Paleta de cores ───────────────────────────────────────────────
    GOLD    = "#FFD700"
    GRAY_T  = "#BDC3C7"
    BG      = "#0D0D1A"
    RED_T   = "#E74C3C"
    BLUE_T  = "#3498DB"
    GREEN_T = "#27AE60"
    OIL     = "#E67E22"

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
        tit = self.titulo(txt)
        tit.to_edge(UP, buff=0.4)
        self.play(Write(tit, run_time=1.0))
        return tit

    # ══════════════════════════════════════════════════════════════════
    # GEOMETRIA DO CONE (seção transversal 2D, vértice para baixo)
    # ══════════════════════════════════════════════════════════════════
    def setup_geometria(self):
        self.apex = np.array([-0.6, -2.6, 0.0])
        self.h_visual = 5.0
        self.R_visual = 2.3
        self.top_y = self.apex[1] + self.h_visual
        # razão real: (Y/h)^3 = 7/8  ->  Y = h * (7/8)^(1/3)
        self.Y_final_visual = self.h_visual * (6/8)

    def largura(self, y):
        """Meia-largura do cone na altura y (y medido a partir do vértice)."""
        return self.R_visual * y / self.h_visual

    def pt_esq(self, y):
        return self.apex + np.array([-self.largura(y), y, 0.0])

    def pt_dir(self, y):
        return self.apex + np.array([self.largura(y), y, 0.0])

    # ══════════════════════════════════════════════════════════════════
    # CONSTRUCT
    # ══════════════════════════════════════════════════════════════════
    def construct(self):
        self.camera.background_color = self.BG
        self.setup_geometria()
        self.slide_titulo()
        self.slide_figura()
        self.slide_volume_total()
        self.slide_volume_agua()
        self.slide_volume_oleo()
        self.slide_drenagem()
        self.slide_setup_mini_figura()
        self.slide_equacao()
        self.slide_resolucao()
        self.slide_encerramento()

    # ── Slide 1: título ────────────────────────────────────────────────
    def slide_titulo(self):
        t1 = self.titulo("Cone com Água e Óleo", 38)
        t2 = self.detalhe("EsPCEx-SP  –  360º Matemática Fundamental", 24)
        t3 = self.detalhe("Matemática 4 – UTFPR", 22)
        t1.move_to(UP * 0.6)
        t2.next_to(t1, DOWN, buff=0.4)
        t3.next_to(t2, DOWN, buff=0.3)
        self.play(Write(t1, run_time=1.4))
        self.play(FadeIn(t2), FadeIn(t3))
        self.wait(3)
        self._fo(t1, t2, t3)

    # ── Slide 2: construção da figura ────────────────────────────────────
    def slide_figura(self):
        tit = self.novo_titulo("O Problema")

        apex, h, R, top_y = self.apex, self.h_visual, self.R_visual, self.top_y

        # contorno do cone (paredes)
        parede_esq = Line(apex, self.pt_esq(h), stroke_width=2.5, color=WHITE)
        parede_dir = Line(apex, self.pt_dir(h), stroke_width=2.5, color=WHITE)
        boca = Ellipse(width=2 * R, height=0.55, color=WHITE, stroke_width=2.5)
        boca.move_to(np.array([apex[0], top_y, 0]))
        self.contorno = VGroup(parede_esq, parede_dir, boca)

        # ponto H (vértice) e rótulos h, R
        H_label = self.T("H", 22, WHITE).next_to(apex, DOWN, buff=0.15)

        h_arrow = DoubleArrow(
            np.array([apex[0] - R - 1.0, apex[1], 0]),
            np.array([apex[0] - R - 1.0, top_y, 0]),
            buff=0, stroke_width=2.2, tip_length=0.15, color=self.GOLD,
        )
        h_label = self.T("h", 22, self.GOLD).next_to(h_arrow, LEFT, buff=0.1)

        R_arrow = DoubleArrow(
            np.array([apex[0]-1.2, top_y + .4, 0]),
            np.array([apex[0] + R -1.2, top_y + .4, 0]),
            buff=0, stroke_width=2, tip_length=0.13, color=self.GRAY_T,
        )
        R_label = self.T("R", 20, self.GRAY_T).next_to(R_arrow, UP, buff=0.08)

        self.play(Create(self.contorno), run_time=1.3)
        self.play(FadeIn(H_label))
        self.play(Create(h_arrow), Write(h_label))
        self.play(Create(R_arrow), Write(R_label))
        self.wait(0.4)

        # líquidos: água embaixo (0 -> h/2), óleo em cima (h/2 -> h)
        y_meio = h / 2
        agua_poly = Polygon(apex, self.pt_esq(y_meio), self.pt_dir(y_meio),
                             stroke_color=self.BLUE_T, fill_color=self.BLUE_T,
                             fill_opacity=0.55, stroke_width=2)
        oleo_poly = Polygon(self.pt_esq(y_meio), self.pt_esq(h), self.pt_dir(h),
                             self.pt_dir(y_meio), stroke_color=self.OIL,
                             fill_color=self.OIL, fill_opacity=0.5, stroke_width=2)
        interface = DashedVMobject(
            Ellipse(width=2 * self.largura(y_meio), height=0.35, color=WHITE)
            .move_to(np.array([apex[0], y_meio + apex[1], 0])),
            num_dashes=14,
        )

        agua_label = self.T("água", 22, WHITE).move_to(
            np.array([apex[0], apex[1] + y_meio * 0.45, 0])
        )
        oleo_label = self.T("óleo", 22, WHITE).move_to(
            np.array([apex[0], apex[1] + y_meio + (h - y_meio) * 0.55, 0])
        )

        self.play(FadeIn(agua_poly), FadeIn(agua_label))
        self.wait(0.3)
        self.play(FadeIn(oleo_poly), FadeIn(oleo_label))
        self.play(Create(interface))
        self.wait(0.4)

        # guarda referências para os próximos slides
        self.agua_poly, self.oleo_poly, self.interface = agua_poly, oleo_poly, interface
        self.agua_label, self.oleo_label = agua_label, oleo_label
        self.h_arrow_grp = VGroup(h_arrow, h_label)
        self.R_arrow_grp = VGroup(R_arrow, R_label)
        self.H_label = H_label

        legenda = self.detalhe(
            "Interface água/óleo inicialmente na metade da altura h", 22
        ).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(legenda))
        self.wait(3)
        self._fo(tit, legenda)
        # a figura permanece na tela

    # ── Slide 3: volume total do cone ────────────────────────────────────
    def slide_volume_total(self):
        tit = self.novo_titulo("Volume Total do Cone")

        eq = self.formula("V_total = (1/3) π R² h", 30)
        eq.to_edge(RIGHT, buff=1.0).shift(UP * 0.3)
        self.play(Write(eq, run_time=1.0))
        self.play(Indicate(self.contorno), run_time=0.8)
        self.wait(3)
        self._V_total_eq = eq
        self._fo(tit)
        # a equação também permanece (referência para os próximos cálculos)

    # ── Slide 4: volume inicial de água ──────────────────────────────────
    def slide_volume_agua(self):
        tit = self.novo_titulo("Volume Inicial de Água")

        l2 = self.formula("V_água = (1/2)³ · V_total", 28)
        l3 = self.formula("V_água = V_total / 8", 28)
        grupo = VGroup( l2, l3).arrange(DOWN, buff=0.45, aligned_edge=RIGHT)
        grupo.next_to(self._V_total_eq, DOWN, buff=0.6, aligned_edge=RIGHT)

        self.play(Indicate(self.agua_poly), Indicate(self.interface), run_time=0.9)
        self.wait(0.4)
        self.play(Write(l2, run_time=0.9))
        self.wait(0.4)

        box = SurroundingRectangle(l3, color=YELLOW, buff=0.15, stroke_width=2.2)
        self.play(Write(l3, run_time=0.8), Create(box))
        self.wait(3)
        self._V_agua_txt = VGroup(l3, box).copy()
        self._fo(tit, l2, l3, box)

    # ── Slide 5: volume do óleo ───────────────────────────────────────────
    def slide_volume_oleo(self):
        tit = self.novo_titulo("Volume de Óleo")

        l1 = self.formula("V_óleo = V_total - V_água", 28)
        l2 = self.formula("V_óleo = V_total - V_total/8", 28)
        l3 = self.formula("V_óleo = (7/8) V_total", 30)
        grupo = VGroup(l1, l2, l3).arrange(DOWN, buff=0.5, aligned_edge=RIGHT)
        grupo.next_to(self._V_total_eq, DOWN, buff=0.6, aligned_edge=RIGHT)

        self.play(Write(l1, run_time=0.9))
        self.play(Indicate(self.oleo_poly), run_time=0.8)
        self.wait(0.4)
        self.play(Write(l2, run_time=0.9))
        self.wait(0.4)

        box = SurroundingRectangle(l3, color=YELLOW, buff=0.18, stroke_width=2.5)
        self.play(Write(l3, run_time=0.9), Create(box))
        self.wait(3)
        self._V_oleo_result = VGroup(l3.copy(), box.copy())
        self._fo(tit, l1, l2, l3, box, self._V_total_eq)

    # ── Slide 6: abertura da torneira e drenagem ─────────────────────────
    def slide_drenagem(self):
        tit = self.novo_titulo("Abrindo a Torneira")

        aviso = self.detalhe(
            "Toda a água escoa pelo vértice; o óleo não escoa", 22
        ).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(aviso))
        self.play(FadeOut(self.agua_label))
        self.wait(0.3)

        # remove as formas estáticas e substitui por versões dinâmicas
        self.remove(self.agua_poly, self.oleo_poly, self.interface)

        s = ValueTracker(0.0)
        h = self.h_visual
        y_meio = h / 2
        Y_final = self.Y_final_visual
        apex = self.apex
        R = self.R_visual

        def get_y_agua():
            return y_meio * (1 - s.get_value())

        def get_y_topo():
            return h - s.get_value() * (h - Y_final)

        def agua_din():
            y = get_y_agua()
            if y < 0.03:
                return VMobject()
            return Polygon(apex, self.pt_esq(y), self.pt_dir(y),
                            stroke_color=self.BLUE_T, fill_color=self.BLUE_T,
                            fill_opacity=0.55, stroke_width=2)

        def oleo_din():
            y_a, y_t = get_y_agua(), get_y_topo()
            return Polygon(self.pt_esq(y_a), self.pt_esq(y_t), self.pt_dir(y_t),
                            self.pt_dir(y_a), stroke_color=self.OIL,
                            fill_color=self.OIL, fill_opacity=0.5, stroke_width=2)

        def interface_din():
            y = get_y_agua()
            if y < 0.05:
                return VMobject()
            largura = 2 * self.largura(y)
            return DashedVMobject(
                Ellipse(width=largura, height=0.35, color=WHITE)
                .move_to(np.array([apex[0], apex[1] + y, 0])),
                num_dashes=14,
            )

        agua_mob = always_redraw(agua_din)
        oleo_mob = always_redraw(oleo_din)
        interf_mob = always_redraw(interface_din)

        self.add(oleo_mob, agua_mob, interf_mob)

        # ícone da torneira aberta
        torneira = self.T("↓ torneira aberta", 20, self.RED_T)
        torneira.next_to(apex, DOWN, buff=0.55)
        self.play(FadeIn(torneira))

        self.play(s.animate.set_value(1.0), run_time=4, rate_func=linear)
        self.wait(0.5)

        # congela o estado final: só resta óleo, do vértice até Y_final
        self.remove(agua_mob, oleo_mob, interf_mob)
        oleo_final = Polygon(apex, self.pt_esq(Y_final), self.pt_dir(Y_final),
                              stroke_color=self.OIL, fill_color=self.OIL,
                              fill_opacity=0.5, stroke_width=2)
        self.add(oleo_final)
        self.oleo_label.move_to(
            np.array([apex[0], apex[1] + Y_final * 0.5, 0])
        )
        self.play(FadeOut(torneira))
        self.wait(2)

        self._oleo_final = oleo_final
        self._fo(tit, aviso)

    # ── Slide 7: reduz a figura final para o canto ───────────────────────
    def slide_setup_mini_figura(self):
        grupo_final = VGroup(self.contorno, self._oleo_final,
                              self.oleo_label, self.H_label,
                              self.h_arrow_grp, self.R_arrow_grp)
        self.play(grupo_final.animate.scale(0.42).to_corner(UR, buff=0.2))
        self.wait(0.3)

    # ── Slide 8: montando a equação final ────────────────────────────────
    def slide_equacao(self):
        tit = self.novo_titulo("O Óleo Ocupa o Vértice")

        l1 = self.detalhe(
            "Como o óleo não escoou, seu volume não mudou;", 22
        )
        l2 = self.detalhe(
            "agora ele forma sozinho um cone de altura Y", 22
        )
        l3 = self.formula("V(Y) = (Y/h)³ · V_total", 28)
        l4 = self.formula("(Y/h)³ · V_total  =  (7/8) V_total", 26)
        l5 = self.formula("(Y/h)³ = 7/8", 30)

        grupo = VGroup(l1, l2, l3, l4, l5).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        grupo.move_to(LEFT * 2.2)

        self.play(FadeIn(l1), FadeIn(l2))
        self.play(Indicate(self._oleo_final), run_time=0.8)
        self.wait(0.4)
        self.play(Write(l3, run_time=0.9))
        self.wait(0.4)
        self.play(Write(l4, run_time=1.0))
        self.wait(0.4)

        box = SurroundingRectangle(l5, color=YELLOW, buff=0.16, stroke_width=2.4)
        self.play(Write(l5, run_time=0.8), Create(box))
        self.wait(3)
        self._fo(tit, grupo, box)

    # ── Slide 9: resolução ────────────────────────────────────────────────
    def slide_resolucao(self):
        tit = self.novo_titulo("Isolando Y")

        l1 = self.formula("(Y/h)³ = 7/8", 28)
        l2 = self.formula("Y/h = ∛(7/8)", 28)
        l3 = self.formula("Y = h · ∛(7/8)", 30)
        l4 = self.formula("Y = h · ∛7 / ∛8", 26)
        grupo = VGroup(l1, l2, l3, l4).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        grupo.move_to(LEFT * 2.0)

        for linha in (l1, l2, l3, l4):
            self.play(Write(linha, run_time=0.9))
            self.wait(0.4)

        resultado = self.formula("Y = (h · ∛7) / 2", 34)
        resultado.set_color(YELLOW).next_to(grupo, DOWN, buff=0.65)
        box = SurroundingRectangle(resultado, color=YELLOW, buff=0.22, stroke_width=3)
        self.play(Write(resultado), Create(box))
        self.wait(3)

        for _ in range(2):
            self.play(self._oleo_final.animate.set_fill(color=YELLOW, opacity=0.8), run_time=0.3)
            self.play(self._oleo_final.animate.set_fill(color=self.OIL, opacity=0.5), run_time=0.3)

        self.wait(1)
        self._fo(tit, grupo, resultado, box, self.contorno, self._oleo_final,
                  self.oleo_label, self.H_label, self.h_arrow_grp, self.R_arrow_grp)

    # ── Slide 10: encerramento ───────────────────────────────────────────
    def slide_encerramento(self):
        t1 = self.titulo("Resolução concluída!", 40)
        t2 = self.formula("Y = (h · ∛7) / 2", 32)
        t2.set_color(YELLOW)
        t3 = self.detalhe("Matemática 4 – UTFPR", 22)
        t2.next_to(t1, DOWN, buff=0.55)
        t3.next_to(t2, DOWN, buff=0.4)
        self.play(Write(t1))
        self.play(FadeIn(t2))
        self.play(FadeIn(t3))
        self.wait(4)
        self.play(FadeOut(VGroup(t1, t2, t3)))