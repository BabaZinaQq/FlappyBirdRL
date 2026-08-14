import os
from pygame import *
from bird import Bird
from pipe import generate_pipes, update_and_draw_pipes
from settings import *
from sounds import play_die, set_volume

init()
window = display.set_mode(WINDOW_SIZE)
display.set_caption("Flappy Bird")
clock = time.Clock()

bg_path = os.path.join("img", "background.png")
try:
    bg_image = image.load(bg_path).convert()
    bg_image = transform.scale(bg_image, WINDOW_SIZE)
except Exception:
    bg_image = None

bird = Bird()
pies = generate_pipes(150)

title_font = font.Font(None, 120)
main_font = font.Font(None, 100)
sub_font = font.Font(None, 50)
btn_font = font.Font(None, 45)
timer_font = font.Font(None, 200)

score = 0
game_state = "menu"
start_ticks = 0

current_fps = 60
volume_level = 0.5
set_volume(volume_level)

while True:
    mouse_pos = mouse.get_pos()
    mouse_click = False

    for e in event.get():
        if e.type == QUIT:
            quit()

        if e.type == KEYDOWN:
            if e.key == K_SPACE and game_state == "playing":
                bird.jump()
            if e.key == K_ESCAPE:
                quit()

        if e.type == MOUSEBUTTONDOWN and e.button == 1:
            mouse_click = True

    if bg_image:
        window.blit(bg_image, (0, 0))
    else:
        window.fill("sky blue")

    if game_state == "menu":
        title_text = title_font.render("FLAPPY BIRD", 1, "orange")
        title_rect = title_text.get_rect(center=(WINDOW_SIZE[0] // 2, 180))
        window.blit(title_text, title_rect)

        start_color = (
            (100, 220, 100)
            if START_BTN_RECT.collidepoint(mouse_pos)
            else (60, 180, 60)
        )
        draw.rect(window, start_color, START_BTN_RECT, border_radius=15)
        start_text = btn_font.render("Почати гру", 1, "white")
        window.blit(
            start_text, start_text.get_rect(center=START_BTN_RECT.center)
        )

        if START_BTN_RECT.collidepoint(mouse_pos) and mouse_click:
            game_state = "countdown"
            start_ticks = time.get_ticks()

        sett_color = (
            (180, 180, 180)
            if SETTINGS_BTN_RECT.collidepoint(mouse_pos)
            else (140, 140, 140)
        )
        draw.rect(window, sett_color, SETTINGS_BTN_RECT, border_radius=15)
        sett_text = btn_font.render("Налаштування", 1, "white")
        window.blit(
            sett_text, sett_text.get_rect(center=SETTINGS_BTN_RECT.center)
        )

        if SETTINGS_BTN_RECT.collidepoint(mouse_pos) and mouse_click:
            game_state = "settings"

        quit_color = (
            (255, 80, 80)
            if MENU_QUIT_BTN_RECT.collidepoint(mouse_pos)
            else (220, 60, 60)
        )
        draw.rect(window, quit_color, MENU_QUIT_BTN_RECT, border_radius=15)
        quit_text = btn_font.render("Вихід", 1, "white")
        window.blit(
            quit_text, quit_text.get_rect(center=MENU_QUIT_BTN_RECT.center)
        )

        if MENU_QUIT_BTN_RECT.collidepoint(mouse_pos) and mouse_click:
            quit()

    elif game_state == "settings":
        sett_title = title_font.render("НАЛАШТУВАННЯ", 1, "orange")
        window.blit(
            sett_title,
            sett_title.get_rect(center=(WINDOW_SIZE[0] // 2, 140)),
        )

        vol_label = sub_font.render("Гучність:", 1, "black")
        window.blit(vol_label, (WINDOW_SIZE[0] // 2 - 300, 290))

        vol_down_color = (
            (180, 180, 180)
            if VOL_DOWN_BTN.collidepoint(mouse_pos)
            else (140, 140, 140)
        )
        draw.rect(window, vol_down_color, VOL_DOWN_BTN, border_radius=10)
        vol_down_text = sub_font.render("-", 1, "white")
        window.blit(
            vol_down_text, vol_down_text.get_rect(center=VOL_DOWN_BTN.center)
        )

        if VOL_DOWN_BTN.collidepoint(mouse_pos) and mouse_click:
            volume_level = max(0.0, round(volume_level - 0.1, 1))
            set_volume(volume_level)

        vol_val_text = sub_font.render(
            f"{int(volume_level * 100)}%", 1, "black"
        )
        window.blit(
            vol_val_text,
            vol_val_text.get_rect(center=(WINDOW_SIZE[0] // 2 + 150, 305)),
        )

        vol_up_color = (
            (180, 180, 180)
            if VOL_UP_BTN.collidepoint(mouse_pos)
            else (140, 140, 140)
        )
        draw.rect(window, vol_up_color, VOL_UP_BTN, border_radius=10)
        vol_up_text = sub_font.render("+", 1, "white")
        window.blit(
            vol_up_text, vol_up_text.get_rect(center=VOL_UP_BTN.center)
        )

        if VOL_UP_BTN.collidepoint(mouse_pos) and mouse_click:
            volume_level = min(1.0, round(volume_level + 0.1, 1))
            set_volume(volume_level)

        fps_label = sub_font.render("FPS:", 1, "black")
        window.blit(fps_label, (WINDOW_SIZE[0] // 2 - 300, 430))

        fps_options = [(24, FPS_24_BTN), (30, FPS_30_BTN), (60, FPS_60_BTN)]
        for fps_val, btn_rect in fps_options:
            if current_fps == fps_val:
                btn_c = (100, 200, 100)
            elif btn_rect.collidepoint(mouse_pos):
                btn_c = (180, 180, 180)
            else:
                btn_c = (140, 140, 140)

            draw.rect(window, btn_c, btn_rect, border_radius=10)
            f_text = sub_font.render(str(fps_val), 1, "white")
            window.blit(f_text, f_text.get_rect(center=btn_rect.center))

            if btn_rect.collidepoint(mouse_pos) and mouse_click:
                current_fps = fps_val

        back_c = (
            (255, 80, 80)
            if BACK_BTN_RECT.collidepoint(mouse_pos)
            else (220, 60, 60)
        )
        draw.rect(window, back_c, BACK_BTN_RECT, border_radius=12)
        back_t = btn_font.render("Назад", 1, "white")
        window.blit(back_t, back_t.get_rect(center=BACK_BTN_RECT.center))

        if BACK_BTN_RECT.collidepoint(mouse_pos) and mouse_click:
            game_state = "menu"

    elif game_state == "countdown":
        bird.draw(window)

        seconds_passed = (time.get_ticks() - start_ticks) // 1000
        seconds_left = 3 - seconds_passed
        if seconds_left > 0:
            count_text = timer_font.render(str(seconds_left), 1, "orange")
            window.blit(
                count_text,
                count_text.get_rect(
                    center=(WINDOW_SIZE[0] // 2, WINDOW_SIZE[1] // 2 - 50)
                ),
            )
        else:
            game_state = "playing"

    if game_state in ["playing", "lose"]:
        bird.update(game_state == "playing")
        bird.draw(window)

        score = update_and_draw_pipes(
            window, pies, game_state == "playing", score
        )

        if game_state == "playing":
            collision = False
            for pie in pies:
                if bird.rect.colliderect(pie):
                    collision = True
                    break

            if (
                bird.rect.y >= WINDOW_SIZE[1] - PLAYER_HEIGHT
                or bird.rect.y <= 0
            ):
                collision = True

            if collision:
                game_state = "lose"
                play_die()

        score_text = main_font.render(f"{int(score)}", 1, "black")
        window.blit(
            score_text,
            (WINDOW_SIZE[0] // 2 - score_text.get_rect().w // 2, 40),
        )

        if game_state == "lose":
            if bird.rect.y < WINDOW_SIZE[1] - PLAYER_HEIGHT:
                bird.rect.y += 10

            restart_text = sub_font.render(
                "Натисніть R для рестарту", 1, "black"
            )
            window.blit(
                restart_text,
                restart_text.get_rect(center=(WINDOW_SIZE[0] // 2, 450)),
            )

            btn_color = (
                (255, 80, 80)
                if QUIT_BTN_RECT.collidepoint(mouse_pos)
                else (220, 60, 60)
            )
            if QUIT_BTN_RECT.collidepoint(mouse_pos) and mouse_click:
                game_state = "menu"

            draw.rect(window, btn_color, QUIT_BTN_RECT, border_radius=12)
            quit_text = sub_font.render("В меню", 1, "white")
            window.blit(
                quit_text, quit_text.get_rect(center=QUIT_BTN_RECT.center)
            )

    display.update()
    clock.tick(current_fps)

    keys = key.get_pressed()
    if keys[K_r] and game_state == "lose":
        game_state = "countdown"
        start_ticks = time.get_ticks()
        score = 0
        pies = generate_pipes(150)
        bird.reset()