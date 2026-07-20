"""
BloomBot - a tiny pixel desktop companion
Run with:  python bloombot.py
Needs only the Python standard library (tkinter ships with Python on Windows).
"""

import tkinter as tk
import random

# ============================================================
# THEME - green & brown, with a night mode variant
# ============================================================
LIGHT = {
    "bg":         "#F6EEDF",   # warm cream/tan desktop
    "panel":      "#FBF3E7",
    "accent":     "#4C8C5B",   # main green
    "accent_dk":  "#2F5D3A",   # deep green (borders/headers)
    "brown":      "#7A5230",   # mid brown
    "brown_dk":   "#4A3220",   # dark brown (text)
    "sage":       "#CFE0C6",
    "sage_dk":    "#8FB884",
    "bubble":     "#FFFFFF",
    "text":       "#3A2A1A",
}
DARK = {
    "bg":         "#161A14",
    "panel":      "#1E2318",
    "accent":     "#7FCB90",
    "accent_dk":  "#4C8C5B",
    "brown":      "#C9A27E",
    "brown_dk":   "#EFE3CF",
    "sage":       "#31402C",
    "sage_dk":    "#4C8C5B",
    "bubble":     "#242A1D",
    "text":       "#F1E9DA",
}

# ---- pixel-art palette (grid codes -> colors) ----
PIXEL_COLORS = {
    '1': "#C9A27E",  # body tan
    '2': "#4C8C5B",  # outfit / accent green
    '3': "#FBF3E7",  # cream muzzle patch
    '4': "#6FA36B",  # belly green
    '5': "#3A2A1A",  # pupil
    '6': "#E8B84B",  # gold (flower center)
    '7': "#4A3220",  # outline brown
}

BOT_BASE = [
    "0000000000000000",
    "0001177777711000",
    "0011777777777100",
    "0117777777777710",
    "1177722211222771",
    "1172555215552171",
    "1172111111112171",
    "1172111331112171",
    "1172113333112171",
    "1172111331112171",
    "1177777777777771",
    "0117777777777710",
    "0011777777777100",
    "0001144444411000",
    "0000144444441000",
    "0000011111100000",
]
OUTFIT_ROWS = {
    "bow":     "0000022022200000",
    "crown":   "0000262626260000",
    "headset": "0002000000002000",
}

FLOWER_STAGES = {
    "seed": [
        "0000000000000000","0000000000000000","0000000000000000","0000000000000000",
        "0000000000000000","0000000000000000","0000000000000000","0000000000000000",
        "0000000000000000","0000000000000000","0000000000000000","0000000220000000",
        "0000000770000000","0000004444400000","0000044444440000","0000444444444000",
    ],
    "sprout": [
        "0000000000000000","0000000000000000","0000000000000000","0000000000000000",
        "0000000000000000","0000000000000000","0000000000000000","0000000440000000",
        "0000004440000000","0000000440000000","0000000440000000","0000440440044000",
        "0000004440000000","0000004444400000","0000444444444000","0004444444444400",
    ],
    "bud": [
        "0000000000000000","0000000000000000","0000000000000000","0000000000000000",
        "0000000220000000","0000022222000000","0000222222200000","0000022222000000",
        "0000000440000000","0000000440000000","0000440440044000","0000004440000000",
        "0000004444400000","0000444444444000","0004444444444400","0000000000000000",
    ],
    "bloom": [
        "0000006000600000","0000260226002000","0002222222222000","0022266226622200",
        "0226222222226220","0026222662226200","0002226666222000","0000226666220000",
        "0000000440000000","0000004440000000","0000000440000000","0000440440044000",
        "0000004440000000","0000004444400000","0000444444444000","0004444444444400",
    ],
}
STAGE_ORDER = ["seed", "sprout", "bud", "bloom"]
STAGE_SUB = {
    "seed": "try an activity to help it grow",
    "sprout": "a little sprout is peeking out",
    "bud": "a bud is forming, keep going",
    "bloom": "fully bloomed! amazing work",
}

MOOD_RESPONSES = {
    "great": ["YES! That's the energy! I'm so proud of you right now.",
              "Look at you go! Keep riding that wave, superstar."],
    "okay":  ["Showing up on an 'okay' day is still a win.",
              "Steady is strong. Consistency like yours is a superpower."],
    "down":  ["Hey, you're still here and still trying. That takes courage.",
              "One breath at a time. You've gotten through every hard day so far."],
    "tired": ["Resting IS productive. You've earned this pause, champion.",
              "Recharge time. You'll come back even stronger."],
}

ACTIVITIES = {
    "water":   ("leaf",      "Hydration hero! Your plant (and you) thank you."),
    "code":    ("sparkle",   "Another step forward. Proud of you, developer."),
    "outside": ("butterfly", "Fresh air arrived, and so did a friend."),
    "sleep8":  ("sparkle",   "8 hours?! Your brain is throwing a party."),
    "study":   ("bee",       "A tiny bee showed up to cheer your studying."),
    "journal": ("sparkle",   "Writing it down takes courage. Real growth."),
}
GARDEN_ICON = {"leaf": "leaf", "butterfly": "butterfly", "bee": "bee", "sparkle": "spark"}

FACTS = [
    "Did you know? Repetition helps your brain build stronger neural pathways.",
    "Short breaks actually improve memory consolidation.",
    "Writing things down reduces mental load and stress.",
    "Sunlight and movement boost serotonin, your 'feel good' chemical.",
    "Celebrating small wins trains your brain to expect more of them.",
    "Sleep is when your brain files away everything you learned that day.",
]

SEASON_TINT = {
    "spring": {"light": "#F6EEDF", "dark": "#161A14"},
    "summer": {"light": "#F3EFCB", "dark": "#181A12"},
    "autumn": {"light": "#F0DDBB", "dark": "#1D170F"},
    "winter": {"light": "#EAF0E6", "dark": "#12181A"},
}


def pixel_image(grid, size=6, bg="#F6EEDF"):
    """Build a scaled tk.PhotoImage from a grid of palette-code strings."""
    h, w = len(grid), len(grid[0])
    img = tk.PhotoImage(width=w, height=h)
    for y, row in enumerate(grid):
        for x, code in enumerate(row):
            color = PIXEL_COLORS.get(code, bg) if code != "0" else bg
            img.put(color, (x, y))
    return img.zoom(size, size)


class BloomBot(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BloomBot")
        self.overrideredirect(True)          # no OS title bar - feels like a widget
        self.attributes("-topmost", True)

        self.theme = LIGHT
        self.season = "spring"
        self.outfit = "bow"
        self.night = False
        self.shrunk = False
        self.growth = 0
        self.garden = {"leaf": 0, "butterfly": 0, "bee": 0, "sparkle": 0}
        self.stats = {"friendship": 15, "energy": 60, "curiosity": 20}
        self.widgets = []   # (widget, role) for re-theming
        self._drag = {"x": 0, "y": 0}

        self._build_ui()
        self._apply_theme()
        self._reposition_bottom_right()
        self._cycle_idle()

    def _reposition_bottom_right(self):
        """Size the window to fit its content and pin it near the bottom-right corner."""
        self.update_idletasks()
        w = self.winfo_reqwidth()
        h = self.winfo_reqheight()
        x = self.winfo_screenwidth() - w - 30
        y = self.winfo_screenheight() - h - 60
        self.geometry(f"{w}x{h}+{x}+{y}")

    # ---------------------------------------------------------- UI BUILD
    def _build_ui(self):
        self.panel = tk.Frame(self, highlightthickness=3)
        self.panel.pack(fill="both", expand=True)
        self.widgets.append((self.panel, "panel_border"))

        # --- title bar (draggable) ---
        self.titlebar = tk.Frame(self.panel)
        self.titlebar.pack(fill="x", padx=6, pady=(6, 0))
        self.widgets.append((self.titlebar, "panel"))
        self.titlebar.bind("<ButtonPress-1>", self._start_drag)
        self.titlebar.bind("<B1-Motion>", self._do_drag)

        self.title_label = tk.Label(self.titlebar, text="BLOOMBOT", font=("Courier New", 9, "bold"))
        self.title_label.pack(side="left")
        self.widgets.append((self.title_label, "title"))
        self.title_label.bind("<ButtonPress-1>", self._start_drag)
        self.title_label.bind("<B1-Motion>", self._do_drag)

        btn_frame = tk.Frame(self.titlebar)
        btn_frame.pack(side="right")
        self.widgets.append((btn_frame, "panel"))

        self.outfit_btn = self._mk_icon_btn(btn_frame, "OUT", self._cycle_outfit)
        self.night_btn = self._mk_icon_btn(btn_frame, "NIT", self._toggle_night)
        self.shrink_btn = self._mk_icon_btn(btn_frame, "-", self._toggle_shrink)
        for b in (self.outfit_btn, self.night_btn, self.shrink_btn):
            b.pack(side="left", padx=1)

        # --- bot canvas ---
        self.bot_canvas = tk.Canvas(self.panel, width=96, height=96, highlightthickness=0)
        self.bot_canvas.pack(pady=(4, 0))
        self.widgets.append((self.bot_canvas, "panel"))
        self.bot_canvas.bind("<Button-1>", self._on_bot_click)

        self.idle_label = tk.Label(self.panel, text="looking around...", font=("Segoe UI", 8, "italic"))
        self.idle_label.pack()
        self.widgets.append((self.idle_label, "sub_text"))

        # --- content (hidden when shrunk) ---
        self.content = tk.Frame(self.panel)
        self.content.pack(fill="both", expand=True, padx=8, pady=6)
        self.widgets.append((self.content, "panel"))

        self.bubble = tk.Label(
            self.content, text="You showed up today, and that already makes you a winner!\nHow are you feeling?",
            wraplength=210, justify="left", font=("Segoe UI", 9), highlightthickness=2, padx=6, pady=6)
        self.bubble.pack(fill="x", pady=(0, 6))
        self.widgets.append((self.bubble, "bubble_text"))

        mood_row = tk.Frame(self.content)
        mood_row.pack(fill="x")
        self.widgets.append((mood_row, "panel"))
        for mood, emoji in [("great", "😊"), ("okay", "😌"), ("down", "😔"), ("tired", "😴")]:
            b = tk.Button(mood_row, text=emoji, font=("Segoe UI", 12),
                          command=lambda m=mood: self._on_mood(m))
            b.pack(side="left", expand=True, fill="x", padx=1)
            self.widgets.append((b, "accent_btn"))

        self._section_label("Grow your garden")
        act_grid = tk.Frame(self.content)
        act_grid.pack(fill="x")
        self.widgets.append((act_grid, "panel"))
        act_list = [("water", "Water"), ("code", "Coded"), ("outside", "Outside"),
                    ("sleep8", "Slept 8h"), ("study", "Studied"), ("journal", "Journaled")]
        for i, (key, label) in enumerate(act_list):
            b = tk.Button(act_grid, text=label, font=("Segoe UI", 7, "bold"),
                          command=lambda k=key: self._on_activity(k), width=8)
            b.grid(row=i // 3, column=i % 3, padx=1, pady=2, sticky="ew")
            self.widgets.append((b, "sage_btn"))
        for c in range(3):
            act_grid.grid_columnconfigure(c, weight=1)

        self._section_label("BloomBot's feelings")
        self.stat_bars = {}
        for key, label in [("friendship", "Friendship"), ("energy", "Energy"), ("curiosity", "Curiosity")]:
            row = tk.Frame(self.content)
            row.pack(fill="x", pady=1)
            self.widgets.append((row, "panel"))
            lbl = tk.Label(row, text=label, font=("Segoe UI", 8, "bold"), width=10, anchor="w")
            lbl.pack(side="left")
            self.widgets.append((lbl, "text"))
            track = tk.Canvas(row, height=8, highlightthickness=1, highlightbackground="#4A3220")
            track.pack(side="left", fill="x", expand=True)
            track.bind("<Configure>", lambda e, k=key: self._draw_stat_bar(k))
            self.stat_bars[key] = track

        self._section_label("Your garden")
        flower_row = tk.Frame(self.content, highlightthickness=2)
        flower_row.pack(fill="x", pady=(0, 4))
        self.widgets.append((flower_row, "bubble_frame"))
        self.flower_canvas = tk.Canvas(flower_row, width=48, height=48, highlightthickness=0)
        self.flower_canvas.pack(side="left", padx=4, pady=4)
        self.widgets.append((self.flower_canvas, "bubble_frame"))
        flower_text_frame = tk.Frame(flower_row)
        flower_text_frame.pack(side="left", fill="both", expand=True)
        self.widgets.append((flower_text_frame, "bubble_frame"))
        self.stage_label = tk.Label(flower_text_frame, text="Stage: seed", font=("Segoe UI", 9, "bold"), anchor="w")
        self.stage_label.pack(fill="x")
        self.widgets.append((self.stage_label, "text"))
        self.stage_sub = tk.Label(flower_text_frame, text=STAGE_SUB["seed"], font=("Segoe UI", 8), anchor="w", wraplength=150, justify="left")
        self.stage_sub.pack(fill="x")
        self.widgets.append((self.stage_sub, "sub_text"))
        self.garden_icons = tk.Label(flower_text_frame, text="", font=("Segoe UI", 8), anchor="w")
        self.garden_icons.pack(fill="x")
        self.widgets.append((self.garden_icons, "sub_text"))

        actions_row = tk.Frame(self.content)
        actions_row.pack(fill="x", pady=(6, 0))
        self.widgets.append((actions_row, "panel"))
        fact_btn = tk.Button(actions_row, text="Fact", font=("Segoe UI", 8, "bold"), command=self._on_fact)
        letter_btn = tk.Button(actions_row, text="Letter", font=("Segoe UI", 8, "bold"), command=self._on_letter)
        self.rest_btn = tk.Button(actions_row, text="Rest", font=("Segoe UI", 8, "bold"), command=self._toggle_rest)
        for b in (fact_btn, letter_btn, self.rest_btn):
            b.pack(side="left", expand=True, fill="x", padx=1)
            self.widgets.append((b, "sage_btn"))

        self._section_label("Season")
        season_row = tk.Frame(self.content)
        season_row.pack(fill="x")
        self.widgets.append((season_row, "panel"))
        self.season_btns = {}
        for key, label in [("spring", "Spring"), ("summer", "Summer"), ("autumn", "Autumn"), ("winter", "Winter")]:
            b = tk.Button(season_row, text=label, font=("Segoe UI", 7, "bold"),
                          command=lambda k=key: self._set_season(k))
            b.pack(side="left", expand=True, fill="x", padx=1)
            self.season_btns[key] = b
            self.widgets.append((b, "sage_btn"))

        close_btn = tk.Button(self.content, text="Close BloomBot", font=("Segoe UI", 7), command=self.destroy)
        close_btn.pack(fill="x", pady=(6, 0))
        self.widgets.append((close_btn, "sub_text"))

        self._render_bot()
        self._render_flower()
        self._render_stats()

    def _section_label(self, text):
        lbl = tk.Label(self.content, text=text.upper(), font=("Segoe UI", 7, "bold"), anchor="w")
        lbl.pack(fill="x", pady=(6, 1))
        self.widgets.append((lbl, "sub_text"))

    def _mk_icon_btn(self, parent, text, cmd):
        b = tk.Button(parent, text=text, font=("Courier New", 7, "bold"), width=3, command=cmd)
        self.widgets.append((b, "icon_btn"))
        return b

    # ---------------------------------------------------------- RENDER
    def _render_bot(self):
        grid = list(BOT_BASE)
        grid[0] = OUTFIT_ROWS[self.outfit]
        img = pixel_image(grid, size=6, bg=self.theme["panel"])
        self.bot_canvas.delete("all")
        self.bot_canvas.configure(bg=self.theme["panel"])
        self.bot_canvas.create_image(48, 48, image=img)
        self.bot_canvas.image = img  # keep reference

    def _render_flower(self):
        idx = min(self.growth // 2, len(STAGE_ORDER) - 1)
        name = STAGE_ORDER[idx]
        img = pixel_image(FLOWER_STAGES[name], size=3, bg=self.theme["bubble"])
        self.flower_canvas.delete("all")
        self.flower_canvas.configure(bg=self.theme["bubble"])
        self.flower_canvas.create_image(24, 24, image=img)
        self.flower_canvas.image = img
        self.stage_label.config(text=f"Stage: {name}")
        self.stage_sub.config(text=STAGE_SUB[name])
        icons = []
        names = {"leaf": "leaves", "butterfly": "butterflies", "bee": "bees", "sparkle": "sparkles"}
        for k, v in self.garden.items():
            if v:
                icons.append(f"{v} {names[k]}")
        self.garden_icons.config(text=", ".join(icons) if icons else "")

    def _draw_stat_bar(self, key):
        track = self.stat_bars[key]
        val = max(0, min(100, self.stats[key]))
        w = track.winfo_width()
        if w <= 1:
            return  # not laid out yet; the <Configure> event will redraw once it is
        track.delete("all")
        track.configure(bg=self.theme["bubble"], highlightbackground=self.theme["accent_dk"])
        track.create_rectangle(0, 0, w * val / 100, 8, fill=self.theme["accent"], width=0)

    def _render_stats(self):
        for key in self.stat_bars:
            self._draw_stat_bar(key)

    # ---------------------------------------------------------- ACTIONS
    def _set_bubble(self, text):
        self.bubble.config(text=text)

    def _on_bot_click(self, _e=None):
        if self.shrunk:
            self._toggle_shrink()
            return
        self._set_bubble(random.choice([
            "Hehe, that tickles!", "Aw, hi there!", "You found me! Thanks for saying hi."]))

    def _on_mood(self, mood):
        self._set_bubble(random.choice(MOOD_RESPONSES[mood]))
        self.growth += 1
        self.stats["friendship"] += 4
        self.stats["energy"] += -3 if mood in ("down", "tired") else 2
        self._render_flower()
        self._render_stats()

    def _on_activity(self, key):
        garden_key, msg = ACTIVITIES[key]
        self._set_bubble(msg)
        self.growth += 1
        self.garden[garden_key] = self.garden.get(garden_key, 0) + 1
        self.stats["curiosity"] += 3
        self.stats["friendship"] += 2
        self.stats["energy"] += 6 if key == "sleep8" else 1
        self._render_flower()
        self._render_stats()

    def _on_fact(self):
        self._set_bubble(random.choice(FACTS))

    def _on_letter(self):
        total = sum(self.garden.values()) + self.growth
        self._set_bubble(
            f"Dear friend, this session you checked in {self.growth} time(s) and logged "
            f"{total} small win(s). I'm really proud of you. Let's keep growing together."
        )

    def _toggle_rest(self):
        resting = self.rest_btn.cget("relief") != "sunken"
        self.rest_btn.config(relief="sunken" if resting else "raised")
        self._set_bubble("Resting now. You crushed it today." if resting
                          else "Welcome back! Ready to bloom again?")
        if resting:
            self.stats["energy"] += 8
            self._render_stats()

    def _cycle_outfit(self):
        order = ["bow", "crown", "headset"]
        self.outfit = order[(order.index(self.outfit) + 1) % len(order)]
        self._render_bot()
        names = {"bow": "a bow", "crown": "a tiny crown", "headset": "headphones"}
        self._set_bubble(f"New look! I'm wearing {names[self.outfit]} now.")

    def _set_season(self, key):
        self.season = key
        self._apply_theme()
        self._set_bubble(f"Switched to {key}. New scenery, same growth.")

    def _toggle_night(self):
        self.night = not self.night
        self._apply_theme()
        self._set_bubble("Night mode on. Still showing up - that's discipline."
                          if self.night else "Morning brightness! Fresh start, fresh wins.")

    def _toggle_shrink(self):
        self.shrunk = not self.shrunk
        if self.shrunk:
            self.content.pack_forget()
            self.title_label.pack_forget()
            self.outfit_btn.pack_forget()
            self.night_btn.pack_forget()
            self.idle_label.pack_forget()
            self.shrink_btn.config(text="+")
        else:
            self.title_label.pack(side="left")
            # re-pack all title-bar icon buttons together, in order, so
            # nothing depends on a sibling that isn't managed yet
            self.outfit_btn.pack_forget()
            self.night_btn.pack_forget()
            self.shrink_btn.pack_forget()
            self.outfit_btn.pack(side="left", padx=1)
            self.night_btn.pack(side="left", padx=1)
            self.shrink_btn.pack(side="left", padx=1)
            self.idle_label.pack()
            self.content.pack(fill="both", expand=True, padx=8, pady=6)
            self.shrink_btn.config(text="-")
        self._reposition_bottom_right()

    def _cycle_idle(self):
        phrases = ["looking around...", "watering the flower...", "humming a tune...",
                   "reading a tiny book...", "waving at the cursor...", "dozing off for a sec..."]
        if not self.shrunk:
            self.idle_label.config(text=random.choice(phrases))
        self.after(5000, self._cycle_idle)

    # ---------------------------------------------------------- THEME
    def _apply_theme(self):
        self.theme = DARK if self.night else LIGHT
        mode = "dark" if self.night else "light"
        bg = SEASON_TINT[self.season][mode]
        self.configure(bg=bg)
        for widget, role in self.widgets:
            try:
                if role == "panel_border":
                    widget.configure(bg=self.theme["panel"],
                                      highlightbackground=self.theme["accent_dk"],
                                      highlightcolor=self.theme["accent_dk"])
                elif role == "panel":
                    widget.configure(bg=self.theme["panel"])
                elif role == "bubble_text":
                    widget.configure(bg=self.theme["bubble"], fg=self.theme["text"],
                                      highlightbackground=self.theme["accent_dk"],
                                      highlightcolor=self.theme["accent_dk"])
                elif role == "bubble_frame":
                    widget.configure(bg=self.theme["bubble"],
                                      highlightbackground=self.theme["accent_dk"],
                                      highlightcolor=self.theme["accent_dk"])
                elif role == "text":
                    widget.configure(bg=self.theme["panel"], fg=self.theme["text"])
                elif role == "sub_text":
                    widget.configure(bg=self.theme["panel"], fg=self.theme["brown"])
                elif role == "title":
                    widget.configure(bg=self.theme["panel"], fg=self.theme["accent_dk"])
                elif role == "accent_btn":
                    widget.configure(bg=self.theme["accent"], fg="white", activebackground=self.theme["accent_dk"])
                elif role == "sage_btn":
                    widget.configure(bg=self.theme["sage"], fg=self.theme["text"], activebackground=self.theme["sage_dk"])
                elif role == "icon_btn":
                    widget.configure(bg=self.theme["sage"], fg=self.theme["accent_dk"])
            except tk.TclError:
                pass
        self._render_bot()
        self._render_flower()
        self._render_stats()

    # ---------------------------------------------------------- DRAG
    def _start_drag(self, event):
        self._drag = {"x": event.x, "y": event.y}

    def _do_drag(self, event):
        x = self.winfo_x() + (event.x - self._drag["x"])
        y = self.winfo_y() + (event.y - self._drag["y"])
        self.geometry(f"+{x}+{y}")


if __name__ == "__main__":
    app = BloomBot()
    app.mainloop()
