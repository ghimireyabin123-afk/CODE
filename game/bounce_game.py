import tkinter as tk

WIDTH = 420
HEIGHT = 260
FLOOR_Y = HEIGHT - 30
BALL_R = 11

GRAVITY = 1.1
JUMP_VELOCITY = -12.5
MOVE_SPEED = 6

ball_x = 60.0
ball_y = float(FLOOR_Y - BALL_R)
vx = 0.0
vy = 0.0
score = 0
game_over = False
won = False
loop_id = None

# Platforms: (x1, y1, x2, y2)
platforms = [
    (0, FLOOR_Y, WIDTH, HEIGHT),
    (110, 175, 195, 190),
    (235, 130, 320, 145),
]

# Spikes on floor: (x1, x2, y_base, tip_y)
spikes = [
    (145, 165, FLOOR_Y, FLOOR_Y - 16),
    (295, 315, FLOOR_Y, FLOOR_Y - 16),
]

# Goal ring at top-right: (cx, cy, radius)
goal_ring = (365, 85, 18)

keys_pressed = set()


def reset_game(event=None):
    global ball_x, ball_y, vx, vy, score, game_over, won, loop_id
    if loop_id is not None:
        root.after_cancel(loop_id)
        loop_id = None

    ball_x = 60.0
    ball_y = float(FLOOR_Y - BALL_R)
    vx = 0.0
    vy = 0.0
    score = 0
    game_over = False
    won = False
    keys_pressed.clear()
    update_status()
    draw()
    game_loop()


def update_status():
    status_var.set(f"Score: {score}    [4/6 or Left/Right: Move | 2/Up/Space: Jump | R: Restart]")


def on_key_press(event):
    key = event.keysym
    keys_pressed.add(key)

    if key in ("Up", "2", "space"):
        jump()
    elif key in ("r", "R"):
        reset_game()


def on_key_release(event):
    keys_pressed.discard(event.keysym)


def is_on_ground():
    # Ball ko pindh kunai platform mathi chha ki chhaina check garne
    for x1, y1, x2, _ in platforms:
        if x1 - 4 <= ball_x <= x2 + 4:
            if abs((ball_y + BALL_R) - y1) <= 4 and vy >= 0:
                return True
    return False


def jump():
    global vy
    if not game_over and not won and is_on_ground():
        vy = JUMP_VELOCITY


def circle_rect_hit(cx, cy, r, rx1, ry1, rx2, ry2):
    closest_x = max(rx1, min(cx, rx2))
    closest_y = max(ry1, min(cy, ry2))
    dx = cx - closest_x
    dy = cy - closest_y
    return (dx * dx + dy * dy) < (r * r)


def circle_triangle_hit(cx, cy, r, x1, x2, y_base, tip_y):
    # Spike lai bounding box + tip distance bata check garne
    mid_x = (x1 + x2) / 2.0
    if not circle_rect_hit(cx, cy, r, x1 + 2, tip_y + 2, x2 - 2, y_base):
        return False
    dist_tip = ((cx - mid_x) ** 2 + (cy - tip_y) ** 2) ** 0.5
    return dist_tip < (r + 6)


def update_physics():
    global ball_x, ball_y, vx, vy, score, game_over, won

    # Horizontal movement (Left/Right + Keypad 4/6)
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

    # Gravity
    vy += GRAVITY
    ball_y += vy

    # Platform collisions (top landing)
    for x1, y1, x2, y2 in platforms:
        if x1 <= ball_x <= x2:
            if (prev_y + BALL_R) <= y1 + 4 and (ball_y + BALL_R) >= y1 and vy > 0:
                ball_y = y1 - BALL_R
                vy = 0.0

    # Spike collision -> Game Over
    for sx1, sx2, s_base, s_tip in spikes:
        if circle_triangle_hit(ball_x, ball_y, BALL_R, sx1, sx2, s_base, s_tip):
            game_over = True
            update_status()
            return

    # Goal ring check -> Win
    gx, gy, gr = goal_ring
    dist_goal = ((ball_x - gx) ** 2 + (ball_y - gy) ** 2) ** 0.5
    if dist_goal <= gr + BALL_R - 3:
        won = True
        score += 100

    update_status()


def draw():
    canvas.delete("all")

    # Border
    canvas.create_rectangle(1, 1, WIDTH - 1, HEIGHT - 1, width=2)

    # Platforms
    for x1, y1, x2, y2 in platforms:
        canvas.create_rectangle(x1, y1, x2, y2, fill="black")

    # Spikes
    for sx1, sx2, s_base, s_tip in spikes:
        mid_x = (sx1 + sx2) / 2.0
        canvas.create_polygon(sx1, s_base, mid_x, s_tip, sx2, s_base, fill="black")

    # Goal Ring (Double circle)
    gx, gy, gr = goal_ring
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
            text="Press 'R' to Restart",
            font=("Courier", 11)
        )
    elif won:
        canvas.create_text(
            WIDTH // 2, HEIGHT // 2 - 12,
            text="LEVEL CLEAR!",
            font=("Courier", 18, "bold")
        )
        canvas.create_text(
            WIDTH // 2, HEIGHT // 2 + 14,
            text=f"Score: {score}  |  Press 'R' to Replay",
            font=("Courier", 11)
        )


def game_loop():
    global loop_id
    if not game_over and not won:
        update_physics()
        draw()
        loop_id = root.after(25, game_loop)
    else:
        draw()


# Main Window
root = tk.Tk()
root.title("Bounce - Classic")
root.resizable(False, False)

status_var = tk.StringVar()
status_label = tk.Label(root, textvariable=status_var, font=("Courier", 9))
status_label.pack(pady=5)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT)
canvas.pack(padx=10, pady=(0, 10))

root.bind("<KeyPress>", on_key_press)
root.bind("<KeyRelease>", on_key_release)

reset_game()
root.mainloop()