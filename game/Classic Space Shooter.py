import random
import tkinter as tk

WIDTH = 420
HEIGHT = 260
PLAYER_SPEED = 14
BULLET_SPEED = 12
ENEMY_SPEED = 4

player_y = HEIGHT // 2
bullets = []
enemies = []
score = 0
lives = 3
game_over = False


def reset_game(event=None):
    global player_y, bullets, enemies, score, lives, game_over
    player_y = HEIGHT // 2
    bullets = []
    enemies = []
    score = 0
    lives = 3
    game_over = False
    update_status()
    draw()
    game_loop()


def update_status():
    status_var.set(f"Score: {score}    Lives: {lives}    [Up/Down: Move | Space: Shoot | R: Restart]")


def move_up(event=None):
    global player_y
    if not game_over and player_y > 25:
        player_y -= PLAYER_SPEED


def move_down(event=None):
    global player_y
    if not game_over and player_y < HEIGHT - 25:
        player_y += PLAYER_SPEED


def shoot(event=None):
    if not game_over:
        # Spaceship ko mukh bata goli nikalne
        bullets.append([55, player_y])


def spawn_enemy():
    if random.random() < 0.05:
        ey = random.randint(25, HEIGHT - 25)
        enemies.append([WIDTH - 10, ey])


def update_objects():
    global score, lives, game_over

    # Bullets aghi badhaune
    for b in bullets:
        b[0] += BULLET_SPEED
    bullets[:] = [b for b in bullets if b[0] < WIDTH]

    # Enemies baya tira sarni
    for e in enemies:
        e[0] -= ENEMY_SPEED

    # Bullet ra Enemy thokkiyeko check garne
    remaining_bullets = []
    for b in bullets:
        hit = False
        for e in enemies:
            if abs(b[0] - e[0]) < 14 and abs(b[1] - e[1]) < 14:
                enemies.remove(e)
                score += 10
                hit = True
                break
        if not hit:
            remaining_bullets.append(b)
    bullets[:] = remaining_bullets

    # Enemy player sanga thokkiye ya screen katesi
    remaining_enemies = []
    for e in enemies:
        if abs(e[0] - 35) < 18 and abs(e[1] - player_y) < 16:
            lives -= 1
        elif e[0] < 0:
            lives -= 1
        else:
            remaining_enemies.append(e)
    enemies[:] = remaining_enemies

    if lives <= 0:
        lives = 0
        game_over = True

    update_status()


def draw():
    canvas.delete("all")

    # Border line
    canvas.create_rectangle(2, 2, WIDTH - 2, HEIGHT - 2, width=2)

    # Player Spaceship (Triangle)
    canvas.create_polygon(
        20, player_y - 10,
        20, player_y + 10,
        50, player_y,
        outline="black",
        fill="black"
    )

    # Bullets
    for bx, by in bullets:
        canvas.create_rectangle(bx, by - 2, bx + 8, by + 2, fill="black")

    # Enemies (Retro blocky alien)
    for ex, ey in enemies:
        canvas.create_rectangle(ex - 10, ey - 10, ex + 10, ey + 10, width=2)
        canvas.create_line(ex - 10, ey - 10, ex + 10, ey + 10)
        canvas.create_line(ex - 10, ey + 10, ex + 10, ey - 10)

    if game_over:
        canvas.create_text(
            WIDTH // 2, HEIGHT // 2 - 10,
            text="GAME OVER",
            font=("Courier", 20, "bold")
        )
        canvas.create_text(
            WIDTH // 2, HEIGHT // 2 + 18,
            text="Press 'R' to Play Again",
            font=("Courier", 11)
        )


def game_loop():
    if not game_over:
        spawn_enemy()
        update_objects()
        draw()
        root.after(40, game_loop)
    else:
        draw()


# Main Window
root = tk.Tk()
root.title("Space Impact - Classic")
root.resizable(False, False)

status_var = tk.StringVar()
status_label = tk.Label(root, textvariable=status_var, font=("Courier", 10))
status_label.pack(pady=5)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT)
canvas.pack(padx=10, pady=(0, 10))

# Controls (Arrow keys + Keypad 2/8/5)
root.bind("<Up>", move_up)
root.bind("<Down>", move_down)
root.bind("2", move_up)
root.bind("8", move_down)
root.bind("<space>", shoot)
root.bind("5", shoot)
root.bind("r", reset_game)
root.bind("R", reset_game)

reset_game()
root.mainloop()