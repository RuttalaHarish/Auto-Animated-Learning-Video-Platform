from manim import *
import random

SCENE_COLORS = ['#00D4FF', '#FFD700', '#00FF88', '#FF6B6B', '#B388FF', '#FF9F1C', '#2EC4B6', '#E71D36', '#9D4EDD', '#5FA8D3', '#F15BB5', '#FEE440', '#00F5D4', '#00BBF9']

config.background_color = '#000000'

class AutoLearningVideo(Scene):
    def construct(self):
        bg = Rectangle(width=config.frame_width, height=config.frame_height)
        bg.set_fill(color=['#04041a', '#000000'], opacity=1)
        bg.set_stroke(width=0)
        self.add(bg)

        # --- Cinematic Background Orbs (Reduced for Speed) ---
        orbs = VGroup(*[
            Circle(radius=random.uniform(1.5, 4.0), color=random.choice(SCENE_COLORS))
            .set_fill(opacity=random.uniform(0.03, 0.08))
            .set_stroke(width=0)
            .move_to([random.uniform(-7, 7), random.uniform(-4, 4), 0])
            for _ in range(8)
        ])
        self.add(orbs)
        for orb in orbs:
            orb.vel = np.array([random.uniform(-0.05, 0.05), random.uniform(-0.05, 0.05), 0])
            orb.add_updater(lambda m, dt: m.shift(m.vel * dt))
        self.play(FadeIn(orbs), run_time=1.5)

        # --- Title Scene ---
        self.add_sound("audio_scenes\scene_0_title.wav")
        start_circle = Circle(radius=0.1, color=YELLOW, fill_opacity=1, stroke_width=0)
        self.play(start_circle.animate.scale(12).set_opacity(0), run_time=0.5)
        self.remove(start_circle)
        topic_text = Text(r"""gravity""", font_size=110, weight=BOLD, color=YELLOW)
        topic_text.move_to(UP * 0.6)
        self.play(FadeIn(topic_text), run_time=0.8)

        self.wait(0.6)
        subject_label = Text(r"""Subject: Physics""", font_size=58, color=BLUE)
        subject_label.next_to(topic_text, DOWN, buff=0.7)
        self.play(FadeIn(subject_label, shift=UP), run_time=0.5)

        self.wait(3.45)

        burst_radius = max(topic_text.width, topic_text.height) / 2 + 0.35
        lines_burst = VGroup(*[Line(burst_radius * (RIGHT * np.cos(a) + UP * np.sin(a)), (burst_radius + random.uniform(1.2, 2.0)) * (RIGHT * np.cos(a) + UP * np.sin(a))).set_color(random.choice(SCENE_COLORS)) for a in np.linspace(0, 2*PI, 35)])
        lines_burst.move_to(topic_text)
        self.play(Create(lines_burst), run_time=0.6)
        self.play(FadeOut(topic_text), FadeOut(subject_label), FadeOut(lines_burst), run_time=0.5)

        # --- Content Scene 1 ---
        self.add_sound("audio_scenes\scene_1_heading.wav")
        intro_heading = Text(r"""INTRODUCTION""", font_size=90, weight=BOLD, color=GOLD)
        self.play(FadeIn(intro_heading, scale=1.1), run_time=0.8)
        self.wait(max(0.0, 5.99 - 0.8))
        self.add_sound("audio_scenes\scene_1_bullets.wav")
        card = RoundedRectangle(width=13.8, height=7.6, corner_radius=0.3)
        card.set_fill('#0D1B2A', opacity=0.4)
        card.set_stroke('#FFD700', width=2, opacity=0.8)
        pearls = VGroup(*[Dot(radius=0.06, color='#FFD700') for _ in range(25)])
        self.play(intro_heading.animate.scale(0.6).to_edge(UP, buff=0.55), FadeIn(card), AnimationGroup(*[p.animate.move_to(random.uniform(2.5, 5.0) * (RIGHT * np.cos(a) + UP * np.sin(a))).set_opacity(0) for p, a in zip(pearls, np.linspace(0, 2*PI, 25))], lag_ratio=0), run_time=0.75)
        underline = Line(LEFT * 3.5, RIGHT * 3.5).next_to(intro_heading, DOWN, buff=0.1).set_color('#FFD700')
        self.play(Create(underline), run_time=0.45)
        bullets_group = VGroup()
        b_icon = Text('➤', font_size=48, color='#FFD700')
        b_txt = Text(r"""Gravity is a fundamental force in physics.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('➤', font_size=48, color='#FFD700')
        b_txt = Text(r"""It affects everything with mass or energy.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('➤', font_size=48, color='#FFD700')
        b_txt = Text(r"""Understanding gravity helps us comprehend the universe.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('➤', font_size=48, color='#FFD700')
        b_txt = Text(r"""Newton's laws of motion and universal gravitation are crucial.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        bullets_group.arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        if bullets_group.width > 13.3:
            bullets_group.width = 13.3
        bullets_group.next_to(underline, DOWN, buff=0.45)
        # Adaptive Vertical Distribution (fill down to y=-3.6)
        available_h = underline.get_bottom()[1] - (-3.6) - 0.4
        if len(bullets_group) > 1 and bullets_group.height < available_h:
            extra = available_h - bullets_group.height
            new_buff = 0.28 + (extra / (len(bullets_group) - 1))
            bullets_group.arrange(DOWN, aligned_edge=LEFT, buff=min(0.5, new_buff)).next_to(underline, DOWN, buff=0.45)
        if bullets_group.get_bottom()[1] < -3.6:
            bullets_group.scale_to_fit_height(available_h).next_to(underline, DOWN, buff=0.45)
        self.play(FadeIn(bullets_group), run_time=0.6)
        self.wait(max(0.0, 22.03 - 1.8 - 1.0))

        bar_bg = Line(LEFT * 7.1, RIGHT * 7.1).to_edge(DOWN, buff=0.05).set_color(DARK_GRAY)
        bar_fill_width = max(0.01, 14.2 * ((1 + 1) / 7))
        bar_fill = Line(LEFT * (bar_fill_width/2), RIGHT * (bar_fill_width/2)).to_edge(DOWN, buff=0.05).set_color('#FFD700')
        bar_fill.align_to(bar_bg, LEFT)
        self.play(FadeIn(bar_bg), Create(bar_fill), run_time=0.4)
        self.play(FadeOut(intro_heading), FadeOut(underline), FadeOut(bullets_group), FadeOut(card), FadeOut(bar_bg), FadeOut(bar_fill), run_time=0.6)

        # --- Content Scene 2 ---
        self.add_sound("audio_scenes\scene_2_heading.wav")
        intro_heading = Text(r"""BACKGROUND""", font_size=90, weight=BOLD, color=GOLD)
        self.play(FadeIn(intro_heading, scale=1.1), run_time=0.8)
        self.wait(max(0.0, 3.98 - 0.8))
        self.add_sound("audio_scenes\scene_2_bullets.wav")
        card = RoundedRectangle(width=13.8, height=7.6, corner_radius=0.3)
        card.set_fill('#0D1B2A', opacity=0.4)
        card.set_stroke('#00FF88', width=2, opacity=0.8)
        pearls = VGroup(*[Dot(radius=0.06, color='#00FF88') for _ in range(25)])
        self.play(intro_heading.animate.scale(0.6).to_edge(UP, buff=0.55), FadeIn(card), AnimationGroup(*[p.animate.move_to(random.uniform(2.5, 5.0) * (RIGHT * np.cos(a) + UP * np.sin(a))).set_opacity(0) for p, a in zip(pearls, np.linspace(0, 2*PI, 25))], lag_ratio=0), run_time=0.75)
        underline = Line(LEFT * 3.5, RIGHT * 3.5).next_to(intro_heading, DOWN, buff=0.1).set_color('#00FF88')
        self.play(Create(underline), run_time=0.45)
        bullets_group = VGroup()
        b_icon = Text('◈', font_size=48, color='#00FF88')
        b_txt = Text(r"""The concept of gravity dates back to ancient Greece.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('◈', font_size=48, color='#00FF88')
        b_txt = Text(r"""Aristotle believed in a natural force attracting objects.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('◈', font_size=48, color='#00FF88')
        b_txt = VGroup(Text(r"""Copernicus introduced the idea of celestial""", font_size=48), Text(r"""bodies influencing each other.""", font_size=48)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('◈', font_size=48, color='#00FF88')
        b_txt = Text(r"""Newton's groundbreaking work unified these concepts.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        bullets_group.arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        if bullets_group.width > 13.3:
            bullets_group.width = 13.3
        bullets_group.next_to(underline, DOWN, buff=0.45)
        # Adaptive Vertical Distribution (fill down to y=-3.6)
        available_h = underline.get_bottom()[1] - (-3.6) - 0.4
        if len(bullets_group) > 1 and bullets_group.height < available_h:
            extra = available_h - bullets_group.height
            new_buff = 0.28 + (extra / (len(bullets_group) - 1))
            bullets_group.arrange(DOWN, aligned_edge=LEFT, buff=min(0.5, new_buff)).next_to(underline, DOWN, buff=0.45)
        if bullets_group.get_bottom()[1] < -3.6:
            bullets_group.scale_to_fit_height(available_h).next_to(underline, DOWN, buff=0.45)
        self.play(FadeIn(bullets_group), run_time=0.6)
        self.wait(max(0.0, 24.57 - 1.8 - 1.0))

        bar_bg = Line(LEFT * 7.1, RIGHT * 7.1).to_edge(DOWN, buff=0.05).set_color(DARK_GRAY)
        bar_fill_width = max(0.01, 14.2 * ((2 + 1) / 7))
        bar_fill = Line(LEFT * (bar_fill_width/2), RIGHT * (bar_fill_width/2)).to_edge(DOWN, buff=0.05).set_color('#00FF88')
        bar_fill.align_to(bar_bg, LEFT)
        self.play(FadeIn(bar_bg), Create(bar_fill), run_time=0.4)
        self.play(FadeOut(intro_heading), FadeOut(underline), FadeOut(bullets_group), FadeOut(card), FadeOut(bar_bg), FadeOut(bar_fill), run_time=0.6)

        # --- Content Scene 3 ---
        self.add_sound("audio_scenes\scene_3_heading.wav")
        intro_heading = Text(r"""MECHANISM""", font_size=90, weight=BOLD, color=GOLD)
        self.play(FadeIn(intro_heading, scale=1.1), run_time=0.8)
        self.wait(max(0.0, 4.02 - 0.8))
        self.add_sound("audio_scenes\scene_3_bullets.wav")
        card = RoundedRectangle(width=13.8, height=7.6, corner_radius=0.3)
        card.set_fill('#0D1B2A', opacity=0.4)
        card.set_stroke('#FF6B6B', width=2, opacity=0.8)
        pearls = VGroup(*[Dot(radius=0.06, color='#FF6B6B') for _ in range(25)])
        self.play(intro_heading.animate.scale(0.6).to_edge(UP, buff=0.55), FadeIn(card), AnimationGroup(*[p.animate.move_to(random.uniform(2.5, 5.0) * (RIGHT * np.cos(a) + UP * np.sin(a))).set_opacity(0) for p, a in zip(pearls, np.linspace(0, 2*PI, 25))], lag_ratio=0), run_time=0.75)
        underline = Line(LEFT * 3.5, RIGHT * 3.5).next_to(intro_heading, DOWN, buff=0.1).set_color('#FF6B6B')
        self.play(Create(underline), run_time=0.45)
        bullets_group = VGroup()
        b_icon = Text('✦', font_size=48, color='#FF6B6B')
        b_txt = Text(r"""Gravity is a force resulting from mass-energy interactions.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('✦', font_size=48, color='#FF6B6B')
        b_txt = Text(r"""Massive objects warp space-time around them.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('✦', font_size=48, color='#FF6B6B')
        b_txt = Text(r"""The more massive the object, the stronger its gravitational pull.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('✦', font_size=48, color='#FF6B6B')
        b_txt = Text(r"""Gravity pulls objects together, not apart.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        bullets_group.arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        if bullets_group.width > 13.3:
            bullets_group.width = 13.3
        bullets_group.next_to(underline, DOWN, buff=0.45)
        # Adaptive Vertical Distribution (fill down to y=-3.6)
        available_h = underline.get_bottom()[1] - (-3.6) - 0.4
        if len(bullets_group) > 1 and bullets_group.height < available_h:
            extra = available_h - bullets_group.height
            new_buff = 0.28 + (extra / (len(bullets_group) - 1))
            bullets_group.arrange(DOWN, aligned_edge=LEFT, buff=min(0.5, new_buff)).next_to(underline, DOWN, buff=0.45)
        if bullets_group.get_bottom()[1] < -3.6:
            bullets_group.scale_to_fit_height(available_h).next_to(underline, DOWN, buff=0.45)
        self.play(FadeIn(bullets_group), run_time=0.6)
        self.wait(max(0.0, 23.06 - 1.8 - 1.0))

        bar_bg = Line(LEFT * 7.1, RIGHT * 7.1).to_edge(DOWN, buff=0.05).set_color(DARK_GRAY)
        bar_fill_width = max(0.01, 14.2 * ((3 + 1) / 7))
        bar_fill = Line(LEFT * (bar_fill_width/2), RIGHT * (bar_fill_width/2)).to_edge(DOWN, buff=0.05).set_color('#FF6B6B')
        bar_fill.align_to(bar_bg, LEFT)
        self.play(FadeIn(bar_bg), Create(bar_fill), run_time=0.4)
        self.play(FadeOut(intro_heading), FadeOut(underline), FadeOut(bullets_group), FadeOut(card), FadeOut(bar_bg), FadeOut(bar_fill), run_time=0.6)

        # --- Content Scene 4 ---
        self.add_sound("audio_scenes\scene_4_heading.wav")
        intro_heading = Text(r"""EXAMPLES""", font_size=90, weight=BOLD, color=GOLD)
        self.play(FadeIn(intro_heading, scale=1.1), run_time=0.8)
        self.wait(max(0.0, 4.86 - 0.8))
        self.add_sound("audio_scenes\scene_4_bullets.wav")
        card = RoundedRectangle(width=13.8, height=7.6, corner_radius=0.3)
        card.set_fill('#0D1B2A', opacity=0.4)
        card.set_stroke('#B388FF', width=2, opacity=0.8)
        pearls = VGroup(*[Dot(radius=0.06, color='#B388FF') for _ in range(25)])
        self.play(intro_heading.animate.scale(0.6).to_edge(UP, buff=0.55), FadeIn(card), AnimationGroup(*[p.animate.move_to(random.uniform(2.5, 5.0) * (RIGHT * np.cos(a) + UP * np.sin(a))).set_opacity(0) for p, a in zip(pearls, np.linspace(0, 2*PI, 25))], lag_ratio=0), run_time=0.75)
        underline = Line(LEFT * 3.5, RIGHT * 3.5).next_to(intro_heading, DOWN, buff=0.1).set_color('#B388FF')
        self.play(Create(underline), run_time=0.45)
        bullets_group = VGroup()
        b_icon = Text('❖', font_size=48, color='#B388FF')
        b_txt = Text(r"""Planets orbiting the sun demonstrate gravity's power.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('❖', font_size=48, color='#B388FF')
        b_txt = Text(r"""Gravitational waves reveal cosmic events' secrets.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('❖', font_size=48, color='#B388FF')
        b_txt = VGroup(Text(r"""Apollo missions showcased the challenges of""", font_size=48), Text(r"""space travel in Earth's gravity.""", font_size=48)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('❖', font_size=48, color='#B388FF')
        b_txt = Text(r"""Black holes exemplify gravity's extreme strength.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        bullets_group.arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        if bullets_group.width > 13.3:
            bullets_group.width = 13.3
        bullets_group.next_to(underline, DOWN, buff=0.45)
        # Adaptive Vertical Distribution (fill down to y=-3.6)
        available_h = underline.get_bottom()[1] - (-3.6) - 0.4
        if len(bullets_group) > 1 and bullets_group.height < available_h:
            extra = available_h - bullets_group.height
            new_buff = 0.28 + (extra / (len(bullets_group) - 1))
            bullets_group.arrange(DOWN, aligned_edge=LEFT, buff=min(0.5, new_buff)).next_to(underline, DOWN, buff=0.45)
        if bullets_group.get_bottom()[1] < -3.6:
            bullets_group.scale_to_fit_height(available_h).next_to(underline, DOWN, buff=0.45)
        self.play(FadeIn(bullets_group), run_time=0.6)
        self.wait(max(0.0, 23.95 - 1.8 - 1.0))

        bar_bg = Line(LEFT * 7.1, RIGHT * 7.1).to_edge(DOWN, buff=0.05).set_color(DARK_GRAY)
        bar_fill_width = max(0.01, 14.2 * ((4 + 1) / 7))
        bar_fill = Line(LEFT * (bar_fill_width/2), RIGHT * (bar_fill_width/2)).to_edge(DOWN, buff=0.05).set_color('#B388FF')
        bar_fill.align_to(bar_bg, LEFT)
        self.play(FadeIn(bar_bg), Create(bar_fill), run_time=0.4)
        self.play(FadeOut(intro_heading), FadeOut(underline), FadeOut(bullets_group), FadeOut(card), FadeOut(bar_bg), FadeOut(bar_fill), run_time=0.6)

        # --- Content Scene 5 ---
        self.add_sound("audio_scenes\scene_5_heading.wav")
        intro_heading = Text(r"""SUMMARY""", font_size=90, weight=BOLD, color=GOLD)
        self.play(FadeIn(intro_heading, scale=1.1), run_time=0.8)
        self.wait(max(0.0, 4.84 - 0.8))
        self.add_sound("audio_scenes\scene_5_bullets.wav")
        card = RoundedRectangle(width=13.8, height=7.6, corner_radius=0.3)
        card.set_fill('#0D1B2A', opacity=0.4)
        card.set_stroke('#FF9F1C', width=2, opacity=0.8)
        pearls = VGroup(*[Dot(radius=0.06, color='#FF9F1C') for _ in range(25)])
        self.play(intro_heading.animate.scale(0.6).to_edge(UP, buff=0.55), FadeIn(card), AnimationGroup(*[p.animate.move_to(random.uniform(2.5, 5.0) * (RIGHT * np.cos(a) + UP * np.sin(a))).set_opacity(0) for p, a in zip(pearls, np.linspace(0, 2*PI, 25))], lag_ratio=0), run_time=0.75)
        underline = Line(LEFT * 3.5, RIGHT * 3.5).next_to(intro_heading, DOWN, buff=0.1).set_color('#FF9F1C')
        self.play(Create(underline), run_time=0.45)
        bullets_group = VGroup()
        b_icon = Text('➔', font_size=48, color='#FF9F1C')
        b_txt = Text(r"""Gravity is a force shaping our universe.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('➔', font_size=48, color='#FF9F1C')
        b_txt = Text(r"""It's essential to understanding celestial mechanics and motion.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('➔', font_size=48, color='#FF9F1C')
        b_txt = Text(r"""Newton's laws remain fundamental principles in modern physics.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('➔', font_size=48, color='#FF9F1C')
        b_txt = VGroup(Text(r"""Gravity continues to fascinate scientists and""", font_size=48), Text(r"""the general public alike.""", font_size=48)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        bullets_group.arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        if bullets_group.width > 13.3:
            bullets_group.width = 13.3
        bullets_group.next_to(underline, DOWN, buff=0.45)
        # Adaptive Vertical Distribution (fill down to y=-3.6)
        available_h = underline.get_bottom()[1] - (-3.6) - 0.4
        if len(bullets_group) > 1 and bullets_group.height < available_h:
            extra = available_h - bullets_group.height
            new_buff = 0.28 + (extra / (len(bullets_group) - 1))
            bullets_group.arrange(DOWN, aligned_edge=LEFT, buff=min(0.5, new_buff)).next_to(underline, DOWN, buff=0.45)
        if bullets_group.get_bottom()[1] < -3.6:
            bullets_group.scale_to_fit_height(available_h).next_to(underline, DOWN, buff=0.45)
        self.play(FadeIn(bullets_group), run_time=0.6)
        self.wait(max(0.0, 24.02 - 1.8 - 1.0))

        bar_bg = Line(LEFT * 7.1, RIGHT * 7.1).to_edge(DOWN, buff=0.05).set_color(DARK_GRAY)
        bar_fill_width = max(0.01, 14.2 * ((5 + 1) / 7))
        bar_fill = Line(LEFT * (bar_fill_width/2), RIGHT * (bar_fill_width/2)).to_edge(DOWN, buff=0.05).set_color('#FF9F1C')
        bar_fill.align_to(bar_bg, LEFT)
        self.play(FadeIn(bar_bg), Create(bar_fill), run_time=0.4)
        self.play(FadeOut(intro_heading), FadeOut(underline), FadeOut(bullets_group), FadeOut(card), FadeOut(bar_bg), FadeOut(bar_fill), run_time=0.6)

        # --- Content Scene 6 ---
        self.add_sound("audio_scenes\scene_6_heading.wav")
        intro_heading = Text(r"""FINAL SUMMARY""", font_size=90, weight=BOLD, color=GOLD)
        self.play(FadeIn(intro_heading, scale=1.1), run_time=0.8)
        self.wait(max(0.0, 5.49 - 0.8))
        self.add_sound("audio_scenes\scene_6_bullets.wav")
        card = RoundedRectangle(width=13.8, height=7.6, corner_radius=0.3)
        card.set_fill('#0D1B2A', opacity=0.4)
        card.set_stroke('#2EC4B6', width=2, opacity=0.8)
        pearls = VGroup(*[Dot(radius=0.06, color='#2EC4B6') for _ in range(25)])
        self.play(intro_heading.animate.scale(0.6).to_edge(UP, buff=0.55), FadeIn(card), AnimationGroup(*[p.animate.move_to(random.uniform(2.5, 5.0) * (RIGHT * np.cos(a) + UP * np.sin(a))).set_opacity(0) for p, a in zip(pearls, np.linspace(0, 2*PI, 25))], lag_ratio=0), run_time=0.75)
        underline = Line(LEFT * 3.5, RIGHT * 3.5).next_to(intro_heading, DOWN, buff=0.1).set_color('#2EC4B6')
        self.play(Create(underline), run_time=0.45)
        bullets_group = VGroup()
        b_icon = Text('▷', font_size=48, color='#2EC4B6')
        b_txt = Text(r"""We have covered the essentials of gravity.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('▷', font_size=48, color='#2EC4B6')
        b_txt = Text(r"""This understanding is crucial in Physics.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('▷', font_size=48, color='#2EC4B6')
        b_txt = Text(r"""Review these points to master the concept.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        b_icon = Text('▷', font_size=48, color='#2EC4B6')
        b_txt = Text(r"""Thank you for joining this learning session.""", font_size=48)
        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))
        bullets_group.arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        if bullets_group.width > 13.3:
            bullets_group.width = 13.3
        bullets_group.next_to(underline, DOWN, buff=0.45)
        # Adaptive Vertical Distribution (fill down to y=-3.6)
        available_h = underline.get_bottom()[1] - (-3.6) - 0.4
        if len(bullets_group) > 1 and bullets_group.height < available_h:
            extra = available_h - bullets_group.height
            new_buff = 0.28 + (extra / (len(bullets_group) - 1))
            bullets_group.arrange(DOWN, aligned_edge=LEFT, buff=min(0.5, new_buff)).next_to(underline, DOWN, buff=0.45)
        if bullets_group.get_bottom()[1] < -3.6:
            bullets_group.scale_to_fit_height(available_h).next_to(underline, DOWN, buff=0.45)
        self.play(FadeIn(bullets_group), run_time=0.6)
        self.wait(max(0.0, 19.15 - 1.8 - 1.0))

        bar_bg = Line(LEFT * 7.1, RIGHT * 7.1).to_edge(DOWN, buff=0.05).set_color(DARK_GRAY)
        bar_fill_width = max(0.01, 14.2 * ((6 + 1) / 7))
        bar_fill = Line(LEFT * (bar_fill_width/2), RIGHT * (bar_fill_width/2)).to_edge(DOWN, buff=0.05).set_color('#2EC4B6')
        bar_fill.align_to(bar_bg, LEFT)
        self.play(FadeIn(bar_bg), Create(bar_fill), run_time=0.4)
        self.play(Flash(bar_fill.get_right(), color='#2EC4B6'), run_time=0.4)
        self.play(FadeOut(intro_heading), FadeOut(underline), FadeOut(bullets_group), FadeOut(card), FadeOut(bar_bg), FadeOut(bar_fill), run_time=0.6)

