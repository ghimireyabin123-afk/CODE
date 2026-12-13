import math
import tkinter as tk
from tkinter import filedialog


class PhotoCarouselApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Happy Birthday - Rotating Photo Carousel")
        self.root.geometry("600x520")
        self.root.resizable(False, False)

        # Default photo cards (bina external image pani placeholder dekhine gari)
        self.cards = [
            {"text": "Happy Birthday! 🎂", "color": "#ff9999", "img": None},
            {"text": "Best Memories 📸", "color": "#99ccff", "img": None},
            {"text": "Celebrate Life 🎉", "color": "#99ff99", "img": None},
            {"text": "Wish You Joy ✨", "color": "#ffcc99", "img": None},
            {"text": "Smile Always 😊", "color": "#cc99ff", "img": None},
            {"text": "Special Day 🎈", "color": "#ff99cc", "img": None},
        ]

        self.angle = 0.0
        self.rotation_speed = 0.02  # Speed
        self.running = True
        self.orbit_rx = 220  # Horizontal radius
        self.orbit_ry = 60  # Vertical tilt (3D effect)
        self.center_x = 300
        self.center_y = 230

        # Title
        self.title_label = tk.Label(
            self.root,
            text="🎉 HAPPY BIRTHDAY CAROUSEL 🎉",
            font=("Courier", 18, "bold"),
        )
        self.title_label.pack(pady=10)

        # Canvas for 3D Carousel
        self.canvas = tk.Canvas(self.root, width=600, height=360, bg="#ffffff")
        self.canvas.pack()

        # Controls Frame
        self.controls = tk.Frame(self.root)
        self.controls.pack(pady=10)

        self.btn_direction = tk.Button(
            self.controls,
            text="⇄ Reverse",
            font=("Courier", 10),
            command=self.reverse_direction,
        )
        self.btn_direction.pack(side=tk.LEFT, padx=5)

        self.btn_pause = tk.Button(
            self.controls,
            text="Pause/Play",
            font=("Courier", 10),
            command=self.toggle_pause,
        )
        self.btn_pause.pack(side=tk.LEFT, padx=5)

        self.btn_speed = tk.Button(
            self.controls,
            text="⚡ Speed Up",
            font=("Courier", 10),
            command=self.speed_up,
        )
        self.btn_speed.pack(side=tk.LEFT, padx=5)

        self.btn_add = tk.Button(
            self.controls,
            text="➕ Add Real Photo",
            font=("Courier", 10),
            command=self.add_real_photo,
        )
        self.btn_add.pack(side=tk.LEFT, padx=5)

        self.hint_label = tk.Label(
            self.root,
            text="Note: Mouse le 'Add Real Photo' thichera aafno computer ko photo thapna pani milchha!",
            font=("Courier", 9),
            fg="#555555",
        )
        self.hint_label.pack()

        self.update_carousel()

    def reverse_direction(self):
        self.rotation_speed = -self.rotation_speed

    def toggle_pause(self):
        self.running = not self.running

    def speed_up(self):
        if abs(self.rotation_speed) < 0.08:
            self.rotation_speed *= 1.5

    def add_real_photo(self):
        # User ko photo chhanne
        file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.gif")]
        )
        if file_path:
            try:
                # PIL bina standard tkinter PhotoImage use garne
                img = tk.PhotoImage(file=file_path)
                # Resize placeholder logic
                self.cards.append(
                    {"text": "My Photo ❤️", "color": "#ffffff", "img": img}
                )
            except Exception:
                # Photo incompatible bhaye warning
                pass

    def update_carousel(self):
        if self.running:
            self.angle += self.rotation_speed

        self.canvas.delete("all")

        # Center pole / Birthday stand decoration
        self.canvas.create_rectangle(
            self.center_x - 6,
            self.center_y - 140,
            self.center_x + 6,
            self.center_y + 90,
            fill="#dddddd",
            outline="#999999",
        )
        self.canvas.create_oval(
            self.center_x - 18,
            self.center_y - 155,
            self.center_x + 18,
            self.center_y - 125,
            fill="#ffcc00",
            outline="#cc9900",
        )
        self.canvas.create_text(
            self.center_x,
            self.center_y - 140,
            text="🎂",
            font=("Arial", 16),
        )

        num_cards = len(self.cards)

        # Depth mapping: Back items agadi koshis garna sorted by Z (sin of angle)
        drawn_items = []
        for i, card in enumerate(self.cards):
            card_angle = self.angle + (i * (2 * math.pi / num_cards))

            # 3D Coordinates
            x = self.center_x + self.orbit_rx * math.cos(card_angle)
            y = self.center_y + self.orbit_ry * math.sin(card_angle)

            # Z depth (-1 back to +1 front)
            z = math.sin(card_angle)

            # Perspective scale based on Z
            scale = 0.65 + 0.35 * z  # Front items thulo, back items sano
            card_w = int(105 * scale)
            card_h = int(135 * scale)

            drawn_items.append((z, x, y, card, card_w, card_h))

        # Sort by depth (back elements pahila draw garne, front elements mathi)
        drawn_items.sort(key=lambda item: item[0])

        for z, x, y, card, cw, ch in drawn_items:
            x1, y1 = x - cw / 2, y - ch / 2
            x2, y2 = x + cw / 2, y + ch / 2

            # Connect string to center pole
            self.canvas.create_line(
                self.center_x,
                self.center_y - 40,
                x,
                y1,
                fill="#bbbbbb",
                dash=(2, 2),
            )

            # Card border & background
            self.canvas.create_rectangle(
                x1, y1, x2, y2, fill=card["color"], outline="#444444", width=2
            )

            # Internal photo frame
            pad = max(3, int(cw * 0.08))
            if card["img"]:
                # Photo rendering
                try:
                    self.canvas.create_image(x, y - 10, image=card["img"])
                except Exception:
                    pass
            else:
                # Decorative placeholder graphic
                self.canvas.create_rectangle(
                    x1 + pad,
                    y1 + pad,
                    x2 - pad,
                    y2 - pad - 20,
                    fill="#ffffff",
                    outline="#999999",
                )
                self.canvas.create_text(
                    x,
                    y - 10,
                    text="🎁\n🎂\n✨",
                    font=("Arial", int(14 * cw / 105)),
                    justify="center",
                )

            # Caption bar
            self.canvas.create_text(
                x,
                y2 - pad - 6,
                text=card["text"],
                font=("Courier", max(7, int(9 * (cw / 105))), "bold"),
                fill="#222222",
            )

        self.root.after(25, self.update_carousel)


if __name__ == "__main__":
    root = tk.Tk()
    app = PhotoCarouselApp(root)
    root.mainloop()