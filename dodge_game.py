import tkinter as tk
import json
import os


class MyGame:

    def __init__(self, root):
        self.root = root
        self.width = 800
        self.height = 600

        self.root.title("포탄피하기")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            root,
            width=self.width,
            height=self.height,
            bg="#1e1e1e",
            highlightthickness=0
        )
        self.canvas.pack()

        self.volume = 50
        self.difficulty = "Normal"
        self.settings_file = "settings.json"
        self.load_settings()

        self.current_screen = "menu"

        self.root.bind("<KeyPress>", self.key_down)
        self.root.bind("<KeyRelease>", self.key_up)

        self.draw_menu()

    def load_settings(self):
        if not os.path.exists(self.settings_file):
            return
        try:
            with open(self.settings_file, "r", encoding="utf-8") as f:
                settings = json.load(f)
            volume = settings.get("volume", 50)
            if isinstance(volume, int) and 0 <= volume <= 100:
                self.volume = volume
            difficulty = settings.get("difficulty", "Normal")
            if difficulty in ("Easy", "Normal", "Hard", "Extreme"):
                self.difficulty = difficulty
        except Exception:
            self.volume = 50
            self.difficulty = "Normal"

    def save_settings(self, event=None):
        settings = {
            "volume": self.volume,
            "difficulty": self.difficulty
        }
        try:
            with open(self.settings_file, "w", encoding="utf-8") as f:
                json.dump(settings, f, ensure_ascii=False, indent=4)
        except Exception:
            pass
        self.draw_menu()

    def key_down(self, event):
        pass

    def key_up(self, event):
        pass

    def draw_background(self):
        self.canvas.create_rectangle(
            0, 0, self.width, self.height,
            fill="#1e1e1e", outline=""
        )

    def text(self, x, y, content, color="#cccccc", size=14, **kwargs):
        self.canvas.create_text(
            x, y,
            text=content,
            fill=color,
            font=("Consolas", size),
            **kwargs
        )

    def button(self, x, y, label, command, w=120, h=24):
        rect = self.canvas.create_rectangle(
            x - w, y - h, x + w, y + h,
            fill="#2b2b2b", outline="#555555", width=1
        )
        txt = self.canvas.create_text(
            x, y, text=label, fill="#bbbbbb", font=("Consolas", 14)
        )

        def enter(e):
            self.canvas.itemconfig(rect, fill="#3a3a3a")
            self.canvas.itemconfig(txt, fill="#ffffff")

        def leave(e):
            self.canvas.itemconfig(rect, fill="#2b2b2b")
            self.canvas.itemconfig(txt, fill="#bbbbbb")

        for item in (rect, txt):
            self.canvas.tag_bind(item, "<Button-1>", command)
            self.canvas.tag_bind(item, "<Enter>", enter)
            self.canvas.tag_bind(item, "<Leave>", leave)

    def small_button(self, x, y, label, command):
        rect = self.canvas.create_rectangle(
            x - 18, y - 16, x + 18, y + 16,
            fill="#2b2b2b", outline="#555555", width=1
        )
        txt = self.canvas.create_text(
            x, y, text=label, fill="#bbbbbb", font=("Consolas", 14)
        )

        def enter(e):
            self.canvas.itemconfig(rect, fill="#3a3a3a")
            self.canvas.itemconfig(txt, fill="#ffffff")

        def leave(e):
            self.canvas.itemconfig(rect, fill="#2b2b2b")
            self.canvas.itemconfig(txt, fill="#bbbbbb")

        for item in (rect, txt):
            self.canvas.tag_bind(item, "<Button-1>", command)
            self.canvas.tag_bind(item, "<Enter>", enter)
            self.canvas.tag_bind(item, "<Leave>", leave)

    def draw_menu(self, event=None):
        self.current_screen = "menu"
        self.canvas.delete("all")
        self.draw_background()

        self.text(400, 140, "포탄피하기", "#dddddd", 32)
        self.text(400, 180, "DODGE THE CANNONBALLS", "#777777", 11)

        self.button(400, 280, "GAME START", self.start_game)
        self.button(400, 350, "SETTINGS", self.open_settings)

        self.text(
            400, 560,
            f"VOL {self.volume}%   |   DIFFICULTY {self.difficulty}",
            "#666666", 11
        )

    def open_settings(self, event=None):
        self.current_screen = "settings"
        self.canvas.delete("all")
        self.draw_background()

        self.text(400, 50, "SETTINGS", "#dddddd", 24)

        # VOLUME
        self.text(80, 110, "VOLUME", "#888888", 13, anchor="w")

        self.canvas.create_rectangle(80, 130, 480, 148, fill="#2b2b2b", outline="#444444")
        self.volume_bar = self.canvas.create_rectangle(
            80, 130, 80 + self.volume * 4.0, 148,
            fill="#777777", outline=""
        )

        self.small_button(520, 139, "-", self.volume_down)
        self.small_button(570, 139, "+", self.volume_up)

        self.canvas.create_rectangle(620, 124, 700, 154, fill="#2b2b2b", outline="#555555")
        self.volume_label = self.canvas.create_text(
            660, 139, text=f"{self.volume}%", fill="#bbbbbb", font=("Consolas", 13)
        )

        # DIFFICULTY
        self.text(80, 200, "DIFFICULTY", "#888888", 13, anchor="w")

        diffs = [
            ("Easy", "느린 속도 / 적은 포탄"),
            ("Normal", "보통 속도 / 보통 포탄"),
            ("Hard", "빠른 속도 / 많은 포탄"),
            ("Extreme", "매우 빠른 / 극한 포탄"),
        ]

        for i, (name, desc) in enumerate(diffs):
            y = 240 + i * 42
            selected = (name == self.difficulty)
            fill = "#3a3a3a" if selected else "#2b2b2b"
            outline = "#888888" if selected else "#444444"
            text_color = "#ffffff" if selected else "#aaaaaa"

            rect = self.canvas.create_rectangle(
                100, y - 14, 700, y + 14,
                fill=fill, outline=outline, width=1
            )
            name_txt = self.canvas.create_text(
                130, y, text=name, fill=text_color,
                font=("Consolas", 13), anchor="w"
            )
            desc_txt = self.canvas.create_text(
                280, y, text=desc, fill="#777777",
                font=("Consolas", 11), anchor="w"
            )

            for item in (rect, name_txt, desc_txt):
                self.canvas.tag_bind(
                    item, "<Button-1>",
                    lambda e, d=name: self.change_difficulty(d)
                )

        self.button(400, 470, "SAVE & RETURN", self.save_settings)

    def volume_up(self, event=None):
        self.volume = min(100, self.volume + 10)
        self.update_volume_bar()

    def volume_down(self, event=None):
        self.volume = max(0, self.volume - 10)
        self.update_volume_bar()

    def update_volume_bar(self):
        if self.volume_bar:
            self.canvas.coords(self.volume_bar, 80, 130, 80 + self.volume * 4.0, 148)
        if self.volume_label:
            self.canvas.itemconfig(self.volume_label, text=f"{self.volume}%")

    def change_difficulty(self, diff):
        self.difficulty = diff
        self.open_settings()

    def start_game(self, event=None):
        self.current_screen = "start"
        self.canvas.delete("all")
        self.draw_background()

        self.canvas.create_rectangle(
            200, 180, 600, 380,
            fill="#252525", outline="#444444", width=1
        )

        self.text(400, 230, "GAME START", "#dddddd", 22)
        self.text(400, 280, f"VOLUME  {self.volume}%", "#888888", 13)
        self.text(400, 310, f"DIFFICULTY  {self.difficulty}", "#888888", 13)
        self.text(400, 350, "게임 로직이 연결되지 않았습니다", "#666666", 12)

        self.button(400, 460, "MAIN MENU", lambda e=None: self.draw_menu())


if __name__ == "__main__":
    root = tk.Tk()
    game = MyGame(root)
    root.mainloop()
