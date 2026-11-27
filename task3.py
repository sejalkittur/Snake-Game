import tkinter as tk
import random

# Game settings
WIDTH = 600
HEIGHT = 400
SPEED = 100
SIZE = 20

# Colors
BG_COLOR = "#1E272E"
SNAKE_COLOR = "#2ECC71"
FOOD_COLOR = "#E74C3C"
TEXT_COLOR = "white"

# Main window
root = tk.Tk()
root.title("Snake Game")
root.geometry("600x450")
root.resizable(False, False)
root.configure(bg=BG_COLOR)

# Score
score = 0
direction = "Right"
game_over = False

# Canvas
canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg=BG_COLOR,
    highlightthickness=0
)
canvas.pack(pady=5)

score_label = tk.Label(
    root,
    text="Score: 0",
    font=("Arial", 16, "bold"),
    bg=BG_COLOR,
    fg=TEXT_COLOR
)
score_label.pack()

# Snake body
snake = [(100, 100), (80, 100), (60, 100)]

# Food position
food = (
    random.randrange(0, WIDTH, SIZE),
    random.randrange(0, HEIGHT, SIZE)
)

def draw_game():
    canvas.delete("all")

    # Draw snake
    for x, y in snake:
        canvas.create_rectangle(
            x, y, x + SIZE, y + SIZE,
            fill=SNAKE_COLOR,
            outline=BG_COLOR
        )

    # Draw food
    canvas.create_oval(
        food[0], food[1],
        food[0] + SIZE, food[1] + SIZE,
        fill=FOOD_COLOR,
        outline=""
    )

def change_direction(new_direction):
    global direction

    opposite = {
        "Up": "Down",
        "Down": "Up",
        "Left": "Right",
        "Right": "Left"
    }

    if new_direction != opposite[direction]:
        direction = new_direction

def move_snake():
    global food, score, game_over

    if game_over:
        return

    head_x, head_y = snake[0]

    if direction == "Up":
        head_y -= SIZE
    elif direction == "Down":
        head_y += SIZE
    elif direction == "Left":
        head_x -= SIZE
    elif direction == "Right":
        head_x += SIZE

    new_head = (head_x, head_y)

    # Wall collision
    if (head_x < 0 or head_x >= WIDTH or
        head_y < 0 or head_y >= HEIGHT):
        end_game()
        return

    # Self collision
    if new_head in snake[:-1]:
        end_game()
        return

    snake.insert(0, new_head)

    # Eat food
    if new_head == food:
        score += 10
        score_label.config(text=f"Score: {score}")

        while True:
            food = (
                random.randrange(0, WIDTH, SIZE),
                random.randrange(0, HEIGHT, SIZE)
            )
            if food not in snake:
                break
    else:
        snake.pop()

    draw_game()

    root.after(SPEED, move_snake)

def end_game():
    global game_over
    game_over = True

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2,
        text="GAME OVER!",
        fill=FOOD_COLOR,
        font=("Arial", 30, "bold")
    )

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2 + 45,
        text=f"Final Score: {score}",
        fill=TEXT_COLOR,
        font=("Arial", 18)
    )

def restart_game():
    global snake, food, score, direction, game_over

    snake = [(100, 100), (80, 100), (60, 100)]
    food = (
        random.randrange(0, WIDTH, SIZE),
        random.randrange(0, HEIGHT, SIZE)
    )
    score = 0
    direction = "Right"
    game_over = False

    score_label.config(text="Score: 0")
    draw_game()
    root.after(SPEED, move_snake)

# Keyboard controls
root.bind("<Up>", lambda event: change_direction("Up"))
root.bind("<Down>", lambda event: change_direction("Down"))
root.bind("<Left>", lambda event: change_direction("Left"))
root.bind("<Right>", lambda event: change_direction("Right"))

# Restart button
restart_button = tk.Button(
    root,
    text="Restart Game",
    font=("Arial", 11, "bold"),
    command=restart_game,
    bg="#3498DB",
    fg="white"
)
restart_button.pack(pady=5)

# Start game
draw_game()
root.after(SPEED, move_snake)

root.mainloop()