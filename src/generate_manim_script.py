import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_PATH = os.path.join(BASE_DIR, "auto_video.py")

SCENE_COLORS = [
    "#00D4FF", "#FFD700", "#00FF88", "#FF6B6B", "#B388FF",
    "#FF9F1C", "#2EC4B6", "#E71D36", "#9D4EDD", "#5FA8D3",
    "#F15BB5", "#FEE440", "#00F5D4", "#00BBF9"
]

def get_scene_color(idx):
    return SCENE_COLORS[idx % len(SCENE_COLORS)]

# --- Animation Timing Constants (must match scene_narration_generator.py) ---
TITLE_INTRO_TIME = 1.0
TITLE_OUTRO_TIME = 1.8

CONTENT_INTRO_TIME = 2.8
CONTENT_INTER_TIME = 1.2
CONTENT_OUTRO_TIME = 1.3

def classify_scene_type(heading):
    heading_lower = heading.lower()
    if any(kw in heading_lower for kw in ["introduction", "intro", "overview", "welcome", "background", "context", "history"]):
        return "intro"
    elif any(kw in heading_lower for kw in ["core", "concept", "detail", "explanation", "type", "classification", "advanced", "understanding", "principle", "dive", "mechanism", "mechanics", "principle"]):
        return "core"
    elif any(kw in heading_lower for kw in ["example", "real", "application", "practical", "usage", "case", "future", "outlook"]):
        return "example"
    elif any(kw in heading_lower for kw in ["summary", "conclusion", "takeaway", "recap", "review"]):
        return "summary"
    return "default"

def _heading_entry_animation(scene_type, obj):
    if scene_type == "intro":
        return f"DrawBorderThenFill({obj}, run_time=1.0)"
    elif scene_type == "core":
        return f"Write({obj}, run_time=1.0)"
    elif scene_type == "example":
        return f"GrowFromCenter({obj}, run_time=1.0)"
    elif scene_type == "summary":
        return f"FadeIn({obj}, scale=0.7, run_time=1.0)"
    return f"FadeIn({obj}, run_time=1.0)"

def generate_manim_script(scenes):
    lines = []
    lines.append("from manim import *\n")
    lines.append("import random\n\n")
    lines.append(f"SCENE_COLORS = {SCENE_COLORS}\n\n")
    lines.append("config.background_color = '#000000'\n\n")
    lines.append("class AutoLearningVideo(Scene):\n")
    lines.append("    def construct(self):\n")
    lines.append("        bg = Rectangle(width=config.frame_width, height=config.frame_height)\n")
    lines.append("        bg.set_fill(color=['#04041a', '#000000'], opacity=1)\n")
    lines.append("        bg.set_stroke(width=0)\n")
    lines.append("        self.add(bg)\n\n")

    lines.append("        # --- Cinematic Background Orbs (Reduced for Speed) ---\n")
    lines.append("        orbs = VGroup(*[\n")
    lines.append("            Circle(radius=random.uniform(1.5, 4.0), color=random.choice(SCENE_COLORS))\n")
    lines.append("            .set_fill(opacity=random.uniform(0.03, 0.08))\n")
    lines.append("            .set_stroke(width=0)\n")
    lines.append("            .move_to([random.uniform(-7, 7), random.uniform(-4, 4), 0])\n")
    lines.append("            for _ in range(8)\n")
    lines.append("        ])\n")
    lines.append("        self.add(orbs)\n")
    lines.append("        for orb in orbs:\n")
    lines.append("            orb.vel = np.array([random.uniform(-0.05, 0.05), random.uniform(-0.05, 0.05), 0])\n")
    lines.append("            orb.add_updater(lambda m, dt: m.shift(m.vel * dt))\n")
    lines.append("        self.play(FadeIn(orbs), run_time=1.5)\n\n")

    total_scenes = len(scenes)

    for idx, scene in enumerate(scenes):
        duration = round(scene.get("audio_duration", 5.0), 2)

        if scene.get("type") == "title":
            subject = scene["heading"].replace("\\", "\\\\").replace('"', '\\"')
            topic = scene["text"].replace("\\", "\\\\").replace('"', '\\"')
            audio_path = scene.get("audio_path", "")
            
            lines.append(f"        # --- Title Scene ---\n")
            lines.append(f"        self.add_sound(\"{audio_path}\")\n")
            
            lines.append(f"        start_circle = Circle(radius=0.1, color=YELLOW, fill_opacity=1, stroke_width=0)\n")
            lines.append(f"        self.play(start_circle.animate.scale(12).set_opacity(0), run_time=0.5)\n")
            lines.append(f"        self.remove(start_circle)\n")

            lines.append(f"        topic_text = Text(r\"\"\"{topic}\"\"\", font_size=110, weight=BOLD, color=YELLOW)\n")
            lines.append(f"        topic_text.move_to(UP * 0.6)\n")
            lines.append(f"        self.play(FadeIn(topic_text), run_time=0.8)\n\n")
            
            lines.append(f"        self.wait(0.6)\n")
            
            lines.append(f"        subject_label = Text(r\"\"\"Subject: {subject}\"\"\", font_size=58, color=BLUE)\n")
            lines.append(f"        subject_label.next_to(topic_text, DOWN, buff=0.7)\n")
            lines.append(f"        self.play(FadeIn(subject_label, shift=UP), run_time=0.5)\n\n")

            remaining_tts = max(0.0, round(duration - 3.5, 2))
            lines.append(f"        self.wait({remaining_tts})\n\n")

            lines.append(f"        burst_radius = max(topic_text.width, topic_text.height) / 2 + 0.35\n")
            lines.append(f"        lines_burst = VGroup(*[Line(burst_radius * (RIGHT * np.cos(a) + UP * np.sin(a)), (burst_radius + random.uniform(1.2, 2.0)) * (RIGHT * np.cos(a) + UP * np.sin(a))).set_color(random.choice(SCENE_COLORS)) for a in np.linspace(0, 2*PI, 35)])\n")
            lines.append(f"        lines_burst.move_to(topic_text)\n")
            lines.append(f"        self.play(Create(lines_burst), run_time=0.6)\n")
            lines.append(f"        self.play(FadeOut(topic_text), FadeOut(subject_label), FadeOut(lines_burst), run_time=0.5)\n\n")

        else:
            scene_type = classify_scene_type(scene["heading"])
            theme_color = get_scene_color(idx)
            SYMBOLS = ["•", "➤", "◈", "✦", "❖", "➔", "▷", "▪"]
            current_symbol = SYMBOLS[idx % len(SYMBOLS)]
            
            orig_heading = scene["heading"]
            h_audio = scene.get("audio_path_heading", "")
            b_audio = scene.get("audio_path_bullets", "")
            h_dur = round(scene.get("audio_duration_heading", 1.0), 2)
            b_dur = round(scene.get("audio_duration_bullets", 1.0), 2)
            
            lines.append(f"        # --- Content Scene {idx} ---\n")
            if h_audio:
                lines.append(f"        self.add_sound(\"{h_audio}\")\n")
            lines.append(f"        intro_heading = Text(r\"\"\"{orig_heading.upper()}\"\"\", font_size=90, weight=BOLD, color=GOLD)\n")
            lines.append(f"        self.play(FadeIn(intro_heading, scale=1.1), run_time=0.8)\n")
            lines.append(f"        self.wait(max(0.0, {h_dur} - 0.8))\n")
            
            if b_audio:
                lines.append(f"        self.add_sound(\"{b_audio}\")\n")
            lines.append(f"        card = RoundedRectangle(width=13.8, height=7.6, corner_radius=0.3)\n")
            lines.append(f"        card.set_fill('#0D1B2A', opacity=0.4)\n")
            lines.append(f"        card.set_stroke('{theme_color}', width=2, opacity=0.8)\n")
            
            lines.append(f"        pearls = VGroup(*[Dot(radius=0.06, color='{theme_color}') for _ in range(25)])\n")
            lines.append(f"        self.play(intro_heading.animate.scale(0.6).to_edge(UP, buff=0.55), FadeIn(card), AnimationGroup(*[p.animate.move_to(random.uniform(2.5, 5.0) * (RIGHT * np.cos(a) + UP * np.sin(a))).set_opacity(0) for p, a in zip(pearls, np.linspace(0, 2*PI, 25))], lag_ratio=0), run_time=0.75)\n")
            lines.append(f"        underline = Line(LEFT * 3.5, RIGHT * 3.5).next_to(intro_heading, DOWN, buff=0.1).set_color('{theme_color}')\n")
            lines.append(f"        self.play(Create(underline), run_time=0.45)\n")
            
            lines.append(f"        bullets_group = VGroup()\n")
            has_bullets = "bullets" in scene and scene["bullets"]
            if has_bullets:
                for b in scene["bullets"]:
                    # Ensure properly terminated sentence
                    b_safe = str(b).strip()
                    if b_safe and b_safe[-1] not in '.!?':
                        b_safe += '.'
                    b_safe = b_safe.replace("\\", "\\\\").replace('"', '\\"')
                    lines.append(f"        b_icon = Text('{current_symbol}', font_size=48, color='{theme_color}')\n")
                    if len(b_safe) > 65:
                        b_parts = b_safe.split(' ')
                        b_mid = len(b_parts) // 2
                        l1_text = ' '.join([b_parts[i] for i in range(b_mid + 1)])
                        l2_text = ' '.join([b_parts[i] for i in range(b_mid + 1, len(b_parts))])
                        lines.append(f"        b_txt = VGroup(Text(r\"\"\"{l1_text}\"\"\", font_size=48), Text(r\"\"\"{l2_text}\"\"\", font_size=48)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)\n")
                    else:
                        lines.append(f"        b_txt = Text(r\"\"\"{b_safe}\"\"\", font_size=48)\n")
                    lines.append(f"        bullets_group.add(VGroup(b_icon, b_txt).arrange(RIGHT, buff=0.35, aligned_edge=UP))\n")

            if has_bullets:
                lines.append(f"        bullets_group.arrange(DOWN, aligned_edge=LEFT, buff=0.28)\n")
                lines.append(f"        if bullets_group.width > 13.3:\n")
                lines.append(f"            bullets_group.width = 13.3\n")
                lines.append(f"        bullets_group.next_to(underline, DOWN, buff=0.45)\n")
                
                lines.append(f"        # Adaptive Vertical Distribution (fill down to y=-3.6)\n")
                lines.append(f"        available_h = underline.get_bottom()[1] - (-3.6) - 0.4\n")
                lines.append(f"        if len(bullets_group) > 1 and bullets_group.height < available_h:\n")
                lines.append(f"            extra = available_h - bullets_group.height\n")
                lines.append(f"            new_buff = 0.28 + (extra / (len(bullets_group) - 1))\n")
                lines.append(f"            bullets_group.arrange(DOWN, aligned_edge=LEFT, buff=min(0.5, new_buff)).next_to(underline, DOWN, buff=0.45)\n")
                
                lines.append(f"        if bullets_group.get_bottom()[1] < -3.6:\n")
                lines.append(f"            bullets_group.scale_to_fit_height(available_h).next_to(underline, DOWN, buff=0.45)\n")
                
                lines.append(f"        self.play(FadeIn(bullets_group), run_time=0.6)\n")
                
                lines.append(f"        self.wait(max(0.0, {b_dur} - 1.8 - 1.0))\n\n")

            lines.append(f"        bar_bg = Line(LEFT * 7.1, RIGHT * 7.1).to_edge(DOWN, buff=0.05).set_color(DARK_GRAY)\n")
            lines.append(f"        bar_fill_width = max(0.01, 14.2 * (({idx} + 1) / {total_scenes}))\n")
            lines.append(f"        bar_fill = Line(LEFT * (bar_fill_width/2), RIGHT * (bar_fill_width/2)).to_edge(DOWN, buff=0.05).set_color('{theme_color}')\n")
            lines.append(f"        bar_fill.align_to(bar_bg, LEFT)\n")
            lines.append(f"        self.play(FadeIn(bar_bg), Create(bar_fill), run_time=0.4)\n")
            
            if idx == total_scenes - 1:
                lines.append(f"        self.play(Flash(bar_fill.get_right(), color='{theme_color}'), run_time=0.4)\n")
            
            lines.append(f"        self.play(FadeOut(intro_heading), FadeOut(underline), FadeOut(bullets_group), FadeOut(card), FadeOut(bar_bg), FadeOut(bar_fill), run_time=0.6)\n\n")

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.writelines(lines)

    return OUTPUT_PATH