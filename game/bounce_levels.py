import tkinter as tk

WIDTH = 420
HEIGHT = 260
FLOOR_Y = HEIGHT - 30
BALL_R = 11

GRAVITY = 1.1
JUMP_VELOCITY = -12.5
MOVE_SPEED = 6

# Harek level ko layout:
# start: (x, y)
# platforms: [(x1, y1, x2, y2), ...]
# spikes: [(x1, x2, y_base, tip_y), ...]
# ring: (cx, cy, radius)
LEVELS = [
    {
        "name": "Level 1",
        "start": (60.0, float(FLOOR_Y - BALL_R)),
        "platforms": [
            (0, FLOOR_Y, WIDTH, HEIGHT),
            (110, 175, 195, 190),
            (235, 130, 320, 145),
        ],
        "spikes": [
            (145, 165, FLOOR_Y, FLOOR_Y - 16),
            (295, 315, FLOOR_Y, FLOOR_Y - 16),
        ],
        "ring": (365, 85, 18),
    },
    {
        "name": "Level 2",
        "start": (45.0, float(FLOOR_Y - BALL_R)),
        "platforms": [
            (0, FLOOR_Y, WIDTH, HEIGHT),
            (85, 185, 155, 198),
            (185, 145, 255, 158),
            (280, 105, 345, 118),
        ],
        "spikes": [
            (110, 130, FLOOR_Y, FLOOR_Y - 16),
            (205, 225, FLOOR_Y, FLOOR_Y - 16),
            (305, 325, FLOOR_Y, FLOOR_Y - 16),
        ],
        "ring": (382, 62, 18),
    },
    {
        "name": "Level 3",
        "start": (40.0, float(FLOOR_Y - BALL_R)),
        "platforms": [
            (0, FLOOR_Y, WIDTH, HEIGHT),
            (75, 190, 135, 202),
            (160, 155, 215, 167),
            (125, 110, 180, 122),
            (235, 95, 315, 107),
        ],
        "spikes": [
            (95, 115, FLOOR_Y, FLOOR_Y - 16),
            (175, 195, FLOOR_Y, FLOOR_Y - 16),
            (245, 265, FLOOR_Y, FLOOR_Y - 16),
            (340, 360, FLOOR_Y, FLOOR_Y - 16),
        ],
        "ring": (375, 55, 18),
    },
]

current_level_idx = 0
ball_x = 60.0
ball_y = float(FLOOR_Y - BALL_R)
vx = 0.0
vy = 0.0
score = 0
game_over = False
all_cleared = False
loop_id = None

keys_pressed = set()


def get_level():
    return LEVELS[current_level_idx]


def load_level(level_idx, keep_loop=False):
    global current_level_idx, ball_x, ball_y, vx, vy, game_over, all_cleared, loop_id
    if not keep_loop and loop_id is not None:
        root.after_cancel(loop_id)
        loop_id = None

    current_level_idx = level_idx
    lvl = get_level()
    ball_x, ball_y = lvl["start"]
    vx = 0.0
    vy = 0.0
    game_over = False
    all_cleared = False
    update_status()
    draw()


def restart_all(event=None):
    global score, loop_id
    if loop_id is not None:
        root.after_cancel(loop_id)
        loop_id = None
    score = 0
    keys_pressed.clear()
    load_level(0, keep_loop=True)
    game_loop()


def restart_current_level(event=None):
    global loop_id
    if loop_id is not None:
        root.after_cancel(loop_id)
        loop_id = None
    keys_pressed.clear()
    load_level(current_level_idx, keep_loop=True)
    game_loop()


def update_status():
    lvl_name = get_level()["name"]
    status_var.set(
        f"{lvl_name}/{len(LEVELS)} | Score: {score}  [4/6: Move | 2/Space: Jump | R: Retry | N: Restart All]"
    )


def on_key_press(event):
    key = event.keysym
    keys_pressed.add(key)

    if key in ("Up", "2", "space"):
        jump()
    elif key in ("r", "R"):
        if all_cleared:
            restart_all()
        else:
            restart_current_level()
    elif key in ("n", "N"):
        restart_all()


def on_key_release(event):
    keys_pressed.discard(event.keysym)


def is_on_ground():
    for x1, y1, x2, _ in get_level()["platforms"]:
        if x1 - 4 <= ball_x <= x2 + 4:
            if abs((ball_y + BALL_R) - y1) <= 4 and vy >= 0:
                return True
    return False


def jump():
    global vy
    if not game_over and not all_cleared and is_on_ground():
        vy = JUMP_VELOCITY


def circle_rect_hit(cx, cy, r, rx1, ry1, rx2, ry2):
    closest_x = max(rx1, min(cx, rx2))
    closest_y = max(ry1, min(cy, ry2))
    dx = cx - closest_x
    dy = cy - closest_y
    return (dx * dx + dy * dy) < (r * r)


def circle_triangle_hit(cx, cy, r, x1, x2, y_base, tip_y):
    mid_x = (x1 + x2) / 2.0
    if not circle_rect_hit(cx, cy, r, x1 + 2, tip_y + 2, x2 - 2, y_base):
        return False
    dist_tip = ((cx - mid_x) ** 2 + (cy - tip_y) ** 2) ** 0.5
    return dist_tip < (r + 6)


def update_physics():
    global ball_x, ball_y, vx, vy, score, game_over, all_cleared

    lvl = get_level()

    move_left = ("Left" in keys_pressed) or ("4" in keys_pressed)
    move_right = ("Right" in keys_pressed) or ("6" in keys_pressed)

    if move_left and not move_right:
        vx = -MOVE_SPEED
    elif move_right and not move_left:
        vx = MOVE_SPEED
    else:
        vx = 0.0

    prev_y = ball_y
    ball_x += vx
    ball_x = max(BALL_R + 2, min(WIDTH - BALL_R - 2, ball_x))

    vy += GRAVITY
    ball_y += vy

    for x1, y1, x2, y2 in lvl["platforms"]:
        if x1 <= ball_x <= x2:
            if (prev_y + BALL_R) <= y1 + 4 and (ball_y + BALL_R) >= y1 and vy > 0:
                ball_y = y1 - BALL_R
                vy = 0.0

    for sx1, sx2, s_base, s_tip in lvl["spikes"]:
        if circle_triangle_hit(ball_x, ball_y, BALL_R, sx1, sx2, s_base, s_tip):
            game_over = True
            update_status()
            return

    gx, gy, gr = lvl["ring"]
    dist_goal = ((ball_x - gx) ** 2 + (ball_y - gy) ** 2) ** 0.5
    if dist_goal <= gr + BALL_R - 3:
        score += 100
        if current_level_idx + 1 < len(LEVELS):
            load_level(current_level_idx + 1, keep_loop=True)
        else:
            all_cleared = True
            update_status()


def draw():
    canvas.delete("all")
    lvl = get_level()

    # Outer border
    canvas.create_rectangle(1, 1, WIDTH - 1, HEIGHT - 1, width=2)

    # Level tag inside top-left
    canvas.create_text(42, 16, text=lvl["name"], font=("Courier", 10, "bold"), anchor="w")

    # Platforms
    for x1, y1, x2, y2 in lvl["platforms"]:
        canvas.create_rectangle(x1, y1, x2, y2, fill="black")

    # Spikes
    for sx1, sx2, s_base, s_tip in lvl["spikes"]:
        mid_x = (sx1 + sx2) / 2.0
        canvas.create_polygon(sx1, s_base, mid_x, s_tip, sx2, s_base, fill="black")

    # Goal Ring
    gx, gy, gr = lvl["ring"]
    canvas.create_oval(gx - gr, gy - gr, gx + gr, gy + gr, width=2)
    canvas.create_oval(gx - gr + 5, gy - gr + 5, gx + gr - 5, gy + gr - 5, width=1)

    # Ball
    canvas.create_oval(
        ball_x - BALL_R,
        ball_y - BALL_R,
        ball_x + BALL_R,
        ball_y + BALL_R,
        outline="black",
        width=2,
        fill="white"
    )

    if game_over:
        canvas.create_text(
            WIDTH // 2, HEIGHT // 2 - 12,
            text="GAME OVER (SPIKE!)",
            font=("Courier", 17, "bold")
        )
        canvas.create_text(
            WIDTH // 2, HEIGHT // 2 + 14,
            text="Press 'R' to Retry Level",
            font=("Courier", 11)
        )
    elif all_cleared:
        canvas.create_text(
            WIDTH // 2, HEIGHT // 2 - 14,
            text="ALL 3 LEVELS CLEAR!",
            font=("Courier", 17, "bold")
        )
        canvas.create_text(
            WIDTH // 2, HEIGHT // 2 + 14,
            text=f"Total Score: {score}  |  Press 'R' to Play Again",
            font=("Courier", 10)
        )


def game_loop():
    global loop_id
    if not game_over and not all_cleared:
        update_physics()
        draw()
        loop_id = root.after(25, game_loop)
    else:
        draw()


# Main Window
root = tk.Tk()
root.title("Bounce - 3 Levels")
root.resizable(False, False)

status_var = tk.StringVar()
status_label = tk.Label(root, textvariable=status_var, font=("Courier", 9))
status_label.pack(pady=5)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT)
canvas.pack(padx=10, pady=(0, 10))

root.bind("<KeyPress>", on_key_press)
root.bind("<KeyRelease>", on_key_release)

restart_all()
root.mainloop()