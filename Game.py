import tkinter as tk
import random

root = tk.Tk()
root.title("2D Шутер — @Connect_Msg")
root.resizable(False, False)
root.focus_force()

WIDTH, HEIGHT = 800, 600
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()
canvas.focus_set()

player_size = 50
player_x = WIDTH // 2 - player_size // 2
player_y = HEIGHT - player_size - 10
player = canvas.create_rectangle(
    player_x, player_y,
    player_x + player_size, player_y + player_size,
    fill="blue", outline="cyan", width=2
)

bullets = []
bullet_size = 10
bullet_speed = 15
enemies = []
enemy_size = 40
enemy_speed = 3
spawn_timer = 0
spawn_delay = 60
score = 0
score_text = canvas.create_text(20, 20, text="Счёт: 0", fill="white", anchor="nw", font=("Arial", 16))

player_speed = 10  

keys = {'a': False, 'd': False}

def key_press(event):
    if event.keysym.lower() in keys:
        keys[event.keysym.lower()] = True

def key_release(event):
    if event.keysym.lower() in keys:
        keys[event.keysym.lower()] = False

def update_player():
    global player_x
    moved = False
    
    if keys['a'] and player_x > 0:
        player_x -= player_speed
        moved = True
    
    if keys['d'] and player_x < WIDTH - player_size:
        player_x += player_speed
        moved = True
    
    if moved:
        canvas.coords(player, player_x, player_y, player_x + player_size, player_y + player_size)

def shoot(event):
    bullet_x = player_x + player_size // 2 - bullet_size // 2
    bullet_y = player_y
    bullet = canvas.create_rectangle(
        bullet_x, bullet_y,
        bullet_x + bullet_size, bullet_y + bullet_size,
        fill="white"
    )
    bullets.append(bullet)

root.bind("<KeyPress-a>", key_press)
root.bind("<KeyRelease-a>", key_release)
root.bind("<KeyPress-d>", key_press)
root.bind("<KeyRelease-d>", key_release)
root.bind("<space>", shoot)

def game_loop():
    global spawn_timer, score
    
    update_player()
    
    spawn_timer += 1
    if spawn_timer >= spawn_delay:
        enemy_x = random.randint(0, WIDTH - enemy_size)
        enemy_y = 0
        enemy = canvas.create_rectangle(
            enemy_x, enemy_y,
            enemy_x + enemy_size, enemy_y + enemy_size,
            fill="red"
        )
        enemies.append(enemy)
        spawn_timer = 0
    
    for bullet in bullets[:]:
        coords = canvas.coords(bullet)
        if coords[1] < 0:
            canvas.delete(bullet)
            bullets.remove(bullet)
        else:
            canvas.move(bullet, 0, -bullet_speed)
    
    for enemy in enemies[:]:
        coords = canvas.coords(enemy)
        if coords[3] > HEIGHT:
            canvas.delete(enemy)
            enemies.remove(enemy)
            score -= 1
            canvas.itemconfig(score_text, text=f"Счёт: {score}")
        else:
            canvas.move(enemy, 0, enemy_speed)
    
    for bullet in bullets[:]:
        bullet_coords = canvas.coords(bullet)
        for enemy in enemies[:]:
            enemy_coords = canvas.coords(enemy)
            if (bullet_coords[0] < enemy_coords[2] and
                bullet_coords[2] > enemy_coords[0] and
                bullet_coords[1] < enemy_coords[3] and
                bullet_coords[3] > enemy_coords[1]):
                canvas.delete(bullet)
                canvas.delete(enemy)
                bullets.remove(bullet)
                enemies.remove(enemy)
                score += 1
                canvas.itemconfig(score_text, text=f"Счёт: {score}")
                break
    
    root.after(16, game_loop)

game_loop()
root.mainloop()
