import math
import random
import tkinter as tk
from tkinter import ttk


class AutoMatchGraphicsApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("ЛПР №12 — Базова графіка | ІС «AutoMatch» (Покупка автомобілів)")
        self.root.geometry("760x520")
        self.root.resizable(False, False)

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=8, pady=(8, 4))

        self.setup_tab1_pixel_pen()
        self.setup_tab2_shapes()
        self.setup_tab3_line_styles()
        self.setup_tab4_sinusoids()
        self.setup_tab5_animation()
        self.setup_tab6_pen_brush()
        self.setup_tab7_automatch_extra()

        btn_exit = ttk.Button(self.root, text="Вихід", command=self.root.destroy)
        btn_exit.pack(pady=(2, 8))

    # 1. Сторінка «Малювання пікселем і пером»
    def setup_tab1_pixel_pen(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Малювання пікселем і пером")

        self.canvas1 = tk.Canvas(tab, width=420, height=340, bg="white", relief=tk.SUNKEN, bd=1)
        self.canvas1.place(x=20, y=20)
        self.last_pt1 = (210, 170)
        self.canvas1.bind("<Button-1>", self.on_canvas1_click)

        ttk.Button(tab, text="Піксель", width=18, command=self.draw_astroid_pixels).place(x=480, y=30)
        ttk.Button(tab, text="Перо", width=18, command=self.draw_astroid_pen).place(x=480, y=75)

        group = ttk.LabelFrame(tab, text="Миша малює")
        group.place(x=480, y=130, width=160, height=90)

        self.mouse_mode1 = tk.IntVar(value=0)
        ttk.Radiobutton(group, text="Точки", variable=self.mouse_mode1, value=0).pack(anchor=tk.W, padx=10, pady=4)
        ttk.Radiobutton(group, text="Відрізки", variable=self.mouse_mode1, value=1).pack(anchor=tk.W, padx=10, pady=4)

        ttk.Button(tab, text="Очищення", width=18, command=self.clear_canvas1).place(x=480, y=245)

    def draw_astroid_pixels(self):
        a = 110
        cx, cy = 210, 170
        for i in range(0, 181, 3):
            t = 2 * math.pi * i / 180
            px = int(a * (math.cos(t) ** 3))
            py = int(a * (math.sin(t) ** 3))
            self.canvas1.create_oval(
                cx + px - 1, cy + py - 1, cx + px + 1, cy + py + 1,
                outline="blue", fill="blue"
            )

    def draw_astroid_pen(self):
        a = 110
        cx, cy = 210, 170
        prev_x, prev_y = cx, cy
        for i in range(181):
            t = 2 * math.pi * i / 180
            px = int(a * (math.cos(t) ** 3))
            py = int(a * (math.sin(t) ** 3))
            curr_x, curr_y = cx + px, cy + py
            self.canvas1.create_line(prev_x, prev_y, curr_x, curr_y, fill="red")
            prev_x, prev_y = curr_x, curr_y

    def on_canvas1_click(self, event):
        if self.mouse_mode1.get() == 0:
            self.canvas1.create_oval(
                event.x - 2, event.y - 2, event.x + 2, event.y + 2,
                outline="blue", fill="blue"
            )
        else:
            self.canvas1.create_line(self.last_pt1[0], self.last_pt1[1], event.x, event.y, fill="red")
            self.last_pt1 = (event.x, event.y)

    def clear_canvas1(self):
        self.canvas1.delete("all")
        self.last_pt1 = (210, 170)

    # 2. Сторінка «Фігури»
    def setup_tab2_shapes(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Фігури")

        self.canvas2 = tk.Canvas(tab, width=520, height=260, bg="white", relief=tk.SUNKEN, bd=1)
        self.canvas2.pack(pady=20)

        ttk.Button(tab, text="Показати", width=18, command=self.draw_shapes).pack(pady=5)

    def draw_round_rect(self, canvas, x1, y1, x2, y2, r=15):
        points = [
            x1 + r, y1,
            x2 - r, y1,
            x2, y1,
            x2, y1 + r,
            x2, y2 - r,
            x2, y2,
            x2 - r, y2,
            x1 + r, y2,
            x1, y2,
            x1, y2 - r,
            x1, y1 + r,
            x1, y1,
        ]
        return canvas.create_polygon(points, smooth=True, outline="black", fill="")

    def draw_shapes(self):
        self.canvas2.delete("all")
        font_bold = ("Arial", 9, "bold")

        # 1. Arc
        self.canvas2.create_arc(30, 20, 110, 100, start=0, extent=180, style=tk.ARC, width=1.5)
        self.canvas2.create_text(70, 75, text="Arc", font=font_bold)

        # 2. Chord
        self.canvas2.create_arc(150, 20, 230, 100, start=0, extent=180, style=tk.CHORD, fill="", width=1.5)
        self.canvas2.create_text(190, 75, text="Chord", font=font_bold)

        # 3. Ellipse
        self.canvas2.create_oval(270, 25, 360, 70, width=1.5)
        self.canvas2.create_text(315, 85, text="Ellipse", font=font_bold)

        # 4. Pie
        self.canvas2.create_arc(395, 20, 485, 110, start=35, extent=110, style=tk.PIESLICE, fill="", width=1.5)
        self.canvas2.create_text(440, 85, text="Pie", font=font_bold)

        # 5. Polygon
        poly_pts = [45, 175, 58, 145, 70, 160, 82, 145, 95, 175]
        self.canvas2.create_polygon(poly_pts, outline="black", fill="", width=1.5)
        self.canvas2.create_text(70, 195, text="Polygon", font=font_bold)

        # 6. Polyline
        line_pts = [165, 175, 178, 145, 190, 160, 202, 145, 215, 175]
        self.canvas2.create_line(line_pts, fill="black", width=1.5)
        self.canvas2.create_text(190, 195, text="Polyline", font=font_bold)

        # 7. Rectangle
        self.canvas2.create_rectangle(285, 135, 345, 180, width=1.5)
        self.canvas2.create_text(315, 195, text="Rectangle", font=font_bold)

        # 8. RoundRect
        self.draw_round_rect(self.canvas2, 410, 135, 470, 180, r=18)
        self.canvas2.create_text(440, 195, text="RoundRect", font=font_bold)

    # 3. Сторінка «Стилі ліній»
    def setup_tab3_line_styles(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Стилі ліній")

        frame = ttk.Frame(tab)
        frame.pack(pady=25)

        labels_frame = ttk.Frame(frame)
        labels_frame.pack(side=tk.LEFT, padx=10)

        styles = [
            "psSolid",
            "psDash",
            "psDot",
            "psDashDot",
            "psDashDotDot",
            "psClear",
            "psInsideFrame",
        ]
        for st in styles:
            ttk.Label(labels_frame, text=st, font=("Arial", 9, "bold")).pack(anchor=tk.W, pady=5)

        self.canvas3 = tk.Canvas(frame, width=380, height=210, bg="white", relief=tk.SUNKEN, bd=1)
        self.canvas3.pack(side=tk.LEFT)

        ttk.Button(tab, text="Показати", width=18, command=self.draw_line_styles).pack(pady=10)

    def draw_line_styles(self):
        self.canvas3.delete("all")
        dash_patterns = [
            (),                   # psSolid
            (10, 5),              # psDash
            (2, 4),               # psDot
            (10, 4, 2, 4),        # psDashDot
            (10, 3, 2, 3, 2, 3),  # psDashDotDot
            None,                 # psClear
            (),                   # psInsideFrame
        ]
        for idx, pattern in enumerate(dash_patterns):
            y = 18 + idx * 29
            if pattern is None:
                continue
            width = 2 if idx == 6 else 1
            self.canvas3.create_line(15, y, 365, y, dash=pattern, width=width, fill="black")

    # 4. Сторінка «Синусоїди»
    def setup_tab4_sinusoids(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Синусоїди")

        headers = ttk.Frame(tab)
        headers.pack(pady=(15, 5))
        ttk.Label(headers, text="Пікселі", font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=115)
        ttk.Label(headers, text="Пером", font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=115)

        canvases = ttk.Frame(tab)
        canvases.pack()

        self.canvas4_pix = tk.Canvas(canvases, width=280, height=230, bg="white", relief=tk.SUNKEN, bd=1)
        self.canvas4_pix.pack(side=tk.LEFT, padx=15)

        self.canvas4_pen = tk.Canvas(canvases, width=280, height=230, bg="white", relief=tk.SUNKEN, bd=1)
        self.canvas4_pen.pack(side=tk.LEFT, padx=15)

        ttk.Button(tab, text="Намалювати", width=18, command=self.draw_sinusoids).pack(pady=15)

    def draw_sinusoids(self):
        self.canvas4_pix.delete("all")
        self.canvas4_pen.delete("all")

        w, h = 280, 230
        prev_x, prev_y = 0, h // 2

        for px in range(w + 1):
            x = px * 4 * math.pi / w
            y = math.sin(x)
            py = int(h - (y + 1) * (h - 20) / 2 - 10)

            if px % 4 == 0:
                self.canvas4_pix.create_oval(px - 1, py - 1, px + 1, py + 1, outline="black", fill="black")

            if px > 0:
                self.canvas4_pen.create_line(prev_x, prev_y, px, py, fill="black")
            prev_x, prev_y = px, py

    # 5. Сторінка «Мультиплікація»
    def setup_tab5_animation(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Мультиплікація")

        self.canvas5 = tk.Canvas(tab, width=460, height=240, bg="white", relief=tk.SUNKEN, bd=1)
        self.canvas5.pack(pady=20)

        self.anim_running = False
        self.num = 0
        self.H = 30
        self.xpos = 2 * self.H
        self.ypos = 175
        self.hmen = 30
        self.rhead = 10
        self.rhead2 = self.rhead // 2
        self.revers = 1
        self.L = int(self.H * 1.41)

        self.draw_character()
        ttk.Button(tab, text="Пуск / Стоп", width=18, command=self.toggle_animation).pack(pady=10)

    def draw_character(self):
        self.canvas5.delete("all")
        self.canvas5.create_line(0, self.ypos + 3, 460, self.ypos + 3, width=4, fill="black")

        x = self.xpos
        y = self.ypos
        h = self.H
        r = self.rhead
        r2 = self.rhead2
        rev = self.revers

        if self.num == 0:
            yhead = y - h - self.hmen
            self.canvas5.create_line(x - h, y, x, y - h, fill="black")
            self.canvas5.create_line(x, y - h, x + h, y, fill="black")
            self.canvas5.create_line(x, y - h, x, yhead, fill="black")
            self.canvas5.create_line(x + rev * h, yhead - h, x, yhead + 4, fill="black")
            self.canvas5.create_oval(x + rev * h - r2, yhead - h - r2, x + rev * h + r2, yhead - h + r2)
            self.canvas5.create_line(x, yhead + 4, x + rev * h, yhead + h, fill="black")
            self.canvas5.create_oval(x + rev * h - r2, yhead + h - r2, x + rev * h + r2, yhead + h + r2)
            self.canvas5.create_oval(x - r, yhead - 2 * r, x + r, yhead)
            self.canvas5.create_rectangle(x - r - 2, yhead - 2 * r - 4, x + r + 2, yhead - 2 * r - 1, fill="gray")
        else:
            yhead = y - self.L - self.hmen
            self.canvas5.create_line(x, y, x, yhead, fill="black")
            self.canvas5.create_line(x, yhead + 4, x + rev * self.L, yhead + 4, fill="black")
            self.canvas5.create_oval(
                x + rev * self.L - r2, yhead + 4 - r2, x + rev * self.L + r2, yhead + 4 + r2
            )
            self.canvas5.create_oval(x - r, yhead - 2 * r, x + r, yhead)
            self.canvas5.create_rectangle(x - h // 2, yhead - 2 * r - 4, x + h // 2, yhead - 2 * r - 1, fill="gray")

    def toggle_animation(self):
        self.anim_running = not self.anim_running
        if self.anim_running:
            self.step_animation()

    def step_animation(self):
        if not self.anim_running:
            return
        if self.xpos >= 460 - self.H or self.xpos <= self.H:
            self.revers = -self.revers
        self.xpos += self.revers * self.H
        self.num = 1 - self.num
        self.draw_character()
        self.root.after(400, self.step_animation)

    # 6. Сторінка «Перо і пензель»
    def setup_tab6_pen_brush(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Перо і пензель")

        self.canvas6 = tk.Canvas(tab, width=380, height=310, bg="white", relief=tk.SUNKEN, bd=1)
        self.canvas6.place(x=25, y=20)
        self.canvas6.bind("<Button-1>", self.on_canvas6_click)

        ttk.Button(tab, text="Очищення", width=16, command=self.clear_canvas6).place(x=155, y=345)

        g_act = ttk.LabelFrame(tab, text="Дії")
        g_act.place(x=440, y=15, width=210, height=115)
        self.act_var = tk.IntVar(value=0)
        for idx, text in enumerate(["Прямокутник", "Еліпс", "Текст (AutoMatch)", "Заливка"]):
            ttk.Radiobutton(g_act, text=text, variable=self.act_var, value=idx).pack(anchor=tk.W, padx=10)

        g_brush = ttk.LabelFrame(tab, text="Стилі кистей")
        g_brush.place(x=440, y=140, width=210, height=115)
        self.brush_var = tk.IntVar(value=0)
        for idx, text in enumerate(["bsSolid", "bsCross", "bsDiagCross", "bsVertical"]):
            ttk.Radiobutton(g_brush, text=text, variable=self.brush_var, value=idx).pack(anchor=tk.W, padx=10)

        g_pen = ttk.LabelFrame(tab, text="Режими пера")
        g_pen.place(x=440, y=265, width=210, height=95)
        self.pen_var = tk.IntVar(value=0)
        for idx, text in enumerate(["pmCopy", "pmXor", "pmNotXor"]):
            ttk.Radiobutton(g_pen, text=text, variable=self.pen_var, value=idx).pack(anchor=tk.W, padx=10)

    def on_canvas6_click(self, event):
        sx = random.randint(25, 95)
        sy = random.randint(25, 95)

        color = f"#{random.randint(20, 120):02x}{random.randint(130, 230):02x}{random.randint(40, 140):02x}"
        pen_colors = ["black", "#d9534f", "#0275d8"]
        outline_col = pen_colors[self.pen_var.get()]

        stipples = ["", "gray50", "gray25", "gray75"]
        stipple = stipples[self.brush_var.get()]

        action = self.act_var.get()
        if action == 0:
            self.canvas6.create_rectangle(
                event.x, event.y, event.x + sx, event.y + sy,
                fill=color, stipple=stipple, outline=outline_col, width=2
            )
        elif action == 1:
            self.canvas6.create_oval(
                event.x, event.y, event.x + sx, event.y + sy,
                fill=color, stipple=stipple, outline=outline_col, width=2
            )
        elif action == 2:
            self.canvas6.create_text(
                event.x, event.y,
                text="AutoMatch — купівля авто",
                fill=outline_col, font=("Arial", 10, "bold"), anchor=tk.NW
            )
        elif action == 3:
            bg_red = f"#{random.randint(190, 255):02x}{random.randint(70, 120):02x}{random.randint(70, 120):02x}"
            self.canvas6.configure(bg=bg_red)

    def clear_canvas6(self):
        self.canvas6.delete("all")
        self.canvas6.configure(bg="white")

    # 7. Додаткове завдання
    def setup_tab7_automatch_extra(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="AutoMatch: Графік і креслення")

        self.canvas7 = tk.Canvas(tab, width=700, height=340, bg="white", relief=tk.SUNKEN, bd=1)
        self.canvas7.pack(pady=15)

        ttk.Button(
            tab, text="Побудувати графік і креслення AutoMatch", width=36,
            command=self.draw_automatch_models
        ).pack(pady=5)

    def draw_automatch_models(self):
        self.canvas7.delete("all")

        # Ліва частина: Графік знецінення авто P(t) = 25000 * e^(-0.15t)
        ox, oy = 60, 280
        w_ax, h_ax = 250, 210

        self.canvas7.create_text(
            185, 25, text="AutoMatch: Динаміка ціни авто P(t)", font=("Arial", 10, "bold"), fill="#1a365d"
        )
        self.canvas7.create_line(ox, oy, ox + w_ax, oy, arrow=tk.LAST, width=2)
        self.canvas7.create_line(ox, oy, ox, oy - h_ax, arrow=tk.LAST, width=2)
        self.canvas7.create_text(ox + w_ax - 10, oy + 15, text="t (років)", font=("Arial", 8))
        self.canvas7.create_text(ox - 20, oy - h_ax - 10, text="Ціна ($)", font=("Arial", 8))

        for yr in range(0, 11, 2):
            gx = ox + int(yr * (w_ax - 20) / 10)
            self.canvas7.create_line(gx, oy, gx, oy - h_ax + 15, fill="#e2e8f0", dash=(2, 2))
            self.canvas7.create_text(gx, oy + 12, text=str(yr), font=("Arial", 8))

        for price in range(5000, 26000, 5000):
            gy = oy - int((price / 25000) * (h_ax - 20))
            self.canvas7.create_line(ox, gy, ox + w_ax - 15, gy, fill="#e2e8f0", dash=(2, 2))
            self.canvas7.create_text(ox - 22, gy, text=f"{price // 1000}k", font=("Arial", 8))

        pts = []
        for step in range(101):
            t = step * 10 / 100.0
            p = 25000 * math.exp(-0.15 * t)
            px = ox + int(t * (w_ax - 20) / 10)
            py = oy - int((p / 25000) * (h_ax - 20))
            pts.extend([px, py])
        self.canvas7.create_line(pts, fill="#2b6cb0", width=2.5)

        # Права частина: Креслення кузова седана (габаритна схема)
        bx, by = 360, 220
        self.canvas7.create_text(
            520, 25, text="Креслення профілю кузова (Седан)", font=("Arial", 10, "bold"), fill="#1a365d"
        )

        body_pts = [
            bx + 15, by,
            bx + 15, by - 35,
            bx + 70, by - 45,
            bx + 125, by - 85,
            bx + 235, by - 85,
            bx + 285, by - 45,
            bx + 315, by - 38,
            bx + 315, by,
        ]
        self.canvas7.create_polygon(body_pts, outline="black", fill="#ebf8ff", width=2)

        win_pts = [
            bx + 85, by - 45,
            bx + 130, by - 78,
            bx + 228, by - 78,
            bx + 270, by - 45,
        ]
        self.canvas7.create_polygon(win_pts, outline="black", fill="#bee3f8", width=1.5)
        self.canvas7.create_line(bx + 180, by - 78, bx + 180, by - 45, width=1.5)

        for wx in (bx + 75, bx + 255):
            self.canvas7.create_oval(wx - 28, by - 28, wx + 28, by + 28, fill="#2d3748", outline="black", width=2)
            self.canvas7.create_oval(wx - 15, by - 15, wx + 15, by + 15, fill="#cbd5e0", outline="black", width=1.5)

        self.canvas7.create_line(bx + 75, by + 35, bx + 75, by + 55, dash=(2, 2))
        self.canvas7.create_line(bx + 255, by + 35, bx + 255, by + 55, dash=(2, 2))
        self.canvas7.create_line(bx + 75, by + 48, bx + 255, by + 48, arrow=tk.BOTH)
        self.canvas7.create_text(bx + 165, by + 39, text="База: 2700 мм", font=("Arial", 8, "bold"))

        self.canvas7.create_line(bx + 15, by + 10, bx + 15, by + 80, dash=(2, 2))
        self.canvas7.create_line(bx + 315, by + 10, bx + 315, by + 80, dash=(2, 2))
        self.canvas7.create_line(bx + 15, by + 72, bx + 315, by + 72, arrow=tk.BOTH)
        self.canvas7.create_text(bx + 165, by + 63, text="Довжина L = 4650 мм", font=("Arial", 8, "bold"))


if __name__ == "__main__":
    root = tk.Tk()
    app = AutoMatchGraphicsApp(root)
    root.mainloop()