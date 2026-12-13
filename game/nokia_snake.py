import random
import tkinter as tk

WIDTH = 360
HEIGHT = 280
CELL_SIZE = 20
SPEED_MS = 120

snake = []
direction = "Right"
next_direction = "Right"
food = (0, 0)
score = 0
game_over = False
loop_id = None


def place_food():
    global food
    cols = WIDTH // CELL_SIZE
    rows = HEIGHT // CELL_SIZE
    while True:
        fx = random.randint(0, cols - 1) * CELL_SIZE
        fy = random.randint(0, rows - 1) * CELL_SIZE
        if (fx, fy) not in snake:
            food = (fx, fy)
            break


def update_status():
    status_var.set(f"Score: {score}    [2/4/6/8 or Arrows: Move | R: Restart]")


def reset_game(event=None):
    global snake, direction, next_direction, score, game_over, loop_id
    if loop_id is not None:
        root.after_cancel(loop_id)
        loop_id = None

    start_x = (WIDTH // 2 // CELL_SIZE) * CELL_SIZE
    start_y = (HEIGHT // 2 // CELL_SIZE) * CELL_SIZE
    snake = [
        (start_x, start_y),
        (start_x - CELL_SIZE, start_y),
        (start_x - 2 * CELL_SIZE, start_y),
    ]
    direction = "Right"
    next_direction = "Right"
    score = 0
    game_over = False
    place_food()
    update_status()
    draw()
    game_loop()


def change_direction(new_dir):
    global next_direction
    opposites = {
        "Up": "Down",
        "Down": "Up",
        "Left": "Right",
        "Right": "Left",
    }
    # Sidhai ulto direction ma ghumna nahune (e.g. Left bata sidhai Right)
    if new_dir != opposites.get(direction):
        next_direction = new_dir


def move_snake():
    global score, game_over, direction
    direction = next_direction

    head_x, head_y = snake[0]
    if direction == "Up":
        new_head = (head_x, head_y - CELL_SIZE)
    elif direction == "Down":
        new_head = (head_x, head_y + CELL_SIZE)
    elif direction == "Left":
        new_head = (head_x - CELL_SIZE, head_y)
    else:
        new_head = (head_x + CELL_SIZE, head_y)

    nx, ny = new_head

    # Wall ya aafnai body sanga thokkiye game over
    hit_wall = nx < 0 or nx >= WIDTH or ny < 0 or ny >= HEIGHT
    hit_self = new_head in snake[:-1] if new_head != food else new_head in snake

    if hit_wall or hit_self:
        game_over = True
        return

    snake.insert(0, new_head)

    if new_head == food:
        score += 10
        place_food()
    else:
        snake.pop()

    update_status()


def draw():
    canvas.delete("all")

    # Outer border
    canvas.create_rectangle(1, 1, WIDTH - 1, HEIGHT - 1, width=2)

    # Food (Outlined square with inner dot)
    fx, fy = food
    canvas.create_rectangle(fx + 2, fy + 2, fx + CELL_SIZE - 2, fy + CELL_SIZE - 2, width=2)
    canvas.create_rectangle(fx + 7, fy + 7, fx + CELL_SIZE - 7, fy + CELL_SIZE - 7, fill="black")

    # Snake segments (Head solid black, body outlined)
    for index, (sx, sy) in enumerate(snake):
        if index == 0:
            canvas.create_rectangle(sx + 1, sy + 1, sx + CELL_SIZE - 1, sy + CELL_SIZE - 1, fill="black")
        else:
            canvas.create_rectangle(sx + 2, sy + 2, sx + CELL_SIZE - 2, sy + CELL_SIZE - 2, width=2)

    if game_over:
        canvas.create_text(
            WIDTH // 2,
            HEIGHT // 2 - 12,
            text="GAME OVER",
            font=("Courier", 20, "bold")
        )
        canvas.create_text(
            WIDTH // 2,
            HEIGHT // 2 + 14,
            text=f"Final Score: {score}  |  Press 'R'",
            font=("Courier", 11)
        )


def game_loop():
    global loop_id
    if not game_over:
        move_snake()
        draw()
        loop_id = root.after(SPEED_MS, game_loop)
    else:
        draw()


# Main Window
root = tk.Tk()
root.title("Snake - Classic")
root.resizable(False, False)

status_var = tk.StringVar()
status_label = tk.Label(root, textvariable=status_var, font=("Courier", 10))
status_label.pack(pady=5)

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT)
canvas.pack(padx=10, pady=(0, 10))

# Controls: Arrow keys + Keypad 2/4/6/8
root.bind("<Up>", lambda e: change_direction("Up"))
root.bind("<Down>", lambda e: change_direction("Down"))
root.bind("<Left>", lambda e: change_direction("Left"))
root.bind("<Right>", lambda e: change_direction("Right"))

root.bind("2", lambda e: change_direction("Up"))
root.bind("8", lambda e: change_direction("Down"))
root.bind("4", lambda e: change_direction("Left"))
root.bind("6", lambda e: change_direction("Right"))

root.bind("r", reset_game)
root.bind("R", reset_game)

reset_game()
root.mainloop()