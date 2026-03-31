import pygame
import os, sys
import random

# global variables
score = 0
collided = False
scroll_speed = 0
obstacle_speed = 5
position_y = 460
position_x = 220
frame_counter = 0
pass_count = 0
velocity_y = 0
scroll_increment = 3
game_state = "menu"


# functions
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)


def check_collision(player_hitbox, obstacles):
    for obs in obstacles:
        obs_rect = obs["img"].get_rect(topleft=(obs["x"], obs["y"]))
        obs_hitbox = obs_rect.inflate(-20, -20)
        if player_hitbox.colliderect(obs_hitbox):
            return True
    return False


def check_difficulty(score):
    if score <= 300:
        return 5, 3
    elif score <= 600:
        return 7, 4
    elif score <= 900:
        return 9, 5
    else:
        return 12, 6


def reset_game():
    global score, collided, scroll_speed, obstacle_speed, position_y, position_x, frame_counter, pass_count, velocity_y, scroll_increment, game_state
    score = 0
    collided = False
    scroll_speed = 0
    obstacle_speed = 5
    position_y = 460
    position_x = 220
    frame_counter = 0
    pass_count = 0
    velocity_y = 0
    scroll_increment = 3
    game_state = "playing"


def load_high_score():
    try:
        with open("high_score.txt", "r") as f:
            return int(f.read().strip())
    except FileNotFoundError:
        return 0


def save_high_score(new_score):
    with open("high_score.txt", "w") as f:
        f.write(str(new_score))


def update_high_score(current_score, high_score):
    if current_score > high_score:
        save_high_score(current_score)
        return current_score
    return high_score


def main():
    pygame.init()
    pygame.mixer.init()

    global scroll_speed, score, collided, obstacle_speed, position_y, position_x, frame_counter, pass_count, velocity_y, scroll_increment, game_state

    screen = pygame.display.set_mode((1280, 720))
    # varaible declarations
    # images
    bg_image_1 = pygame.transform.scale(
        pygame.image.load(resource_path("assets/bg1.png")), (1500, 720)
    )

    running_image = pygame.image.load(
        resource_path("assets/running1.png")
    ).convert_alpha()
    running_image_2 = pygame.image.load(
        resource_path("assets/running2.png")
    ).convert_alpha()
    running_image_3 = pygame.image.load(
        resource_path("assets/running3.png")
    ).convert_alpha()
    jumping_image = pygame.image.load(
        resource_path("assets/jumping1.png")
    ).convert_alpha()
    dead_image = pygame.image.load(resource_path("assets/dead.png")).convert_alpha()
    tucked_image = pygame.image.load(resource_path("assets/tucked.png")).convert_alpha()

    obstacle_image_1 = pygame.transform.scale(
        pygame.image.load(resource_path("assets/spikes.png")), (80, 100)
    )

    obstacle_image_2 = pygame.transform.scale(
        pygame.image.load(resource_path("assets/fire.png")), (80, 100)
    )

    obstacle_image_3 = pygame.transform.scale(
        pygame.image.load(resource_path("assets/blade.png")), (80, 100)
    )

    musicOnImg = pygame.transform.scale(
        pygame.image.load(resource_path("assets/musicOn.png")).convert_alpha(), (80, 60)
    )

    musicOffImg = pygame.transform.scale(
        pygame.image.load(resource_path("assets/musicOff.png")).convert_alpha(),
        (80, 60),
    )

    # resize images
    new_size = (120, 170)
    running_image_resized = pygame.transform.scale(running_image, new_size)
    running_image_resized_2 = pygame.transform.scale(running_image_2, new_size)
    running_image_resized_3 = pygame.transform.scale(running_image_3, new_size)
    jumping_image_resized = pygame.transform.scale(jumping_image, new_size)
    dead_image_resized = pygame.transform.scale(dead_image, new_size)
    tucked_image_resized = pygame.transform.scale(tucked_image, new_size)

    active_image = running_image_resized

    # sounds
    death_sound = pygame.mixer.Sound(resource_path("assets/sounds/deathSound.mp3"))
    jump_sound = pygame.mixer.Sound(resource_path("assets/sounds/jumpSound.mp3"))
    menuSound = pygame.mixer.Sound(resource_path("assets/sounds/menuMusic.mp3"))

    # background image movement
    background = [bg_image_1, bg_image_1]
    background_width = bg_image_1.get_width()

    # gravity and falling
    ground_level = 460
    gravity = 1

    # obstacles and collision
    obstacles = [
        # Easy start - just spikes with good spacing (first 3)
        {"x": 1280 + 400, "y": 525, "img": obstacle_image_1},
        {"x": 1280 + 900, "y": 525, "img": obstacle_image_1},
        {"x": 1280 + 1400, "y": 525, "img": obstacle_image_1},
        # Introduce fire (next 2)
        {"x": 1280 + 1900, "y": 525, "img": obstacle_image_2},
        {"x": 1280 + 2400, "y": 525, "img": obstacle_image_2},
        # Mix ground obstacles (3 mixed)
        {"x": 1280 + 2900, "y": 525, "img": obstacle_image_1},
        {"x": 1280 + 3300, "y": 525, "img": obstacle_image_2},
        {"x": 1280 + 3700, "y": 525, "img": obstacle_image_1},
        # First flying blade introduction (1 alone so player can learn)
        {"x": 1280 + 4200, "y": 410, "img": obstacle_image_3},
        # Back to ground obstacles (2)
        {"x": 1280 + 4700, "y": 525, "img": obstacle_image_2},
        {"x": 1280 + 5100, "y": 525, "img": obstacle_image_1},
        # Challenge: ground + flying combo
        {"x": 1280 + 5600, "y": 525, "img": obstacle_image_1},
        {"x": 1280 + 5900, "y": 410, "img": obstacle_image_3},
        # More variety
        {"x": 1280 + 6400, "y": 525, "img": obstacle_image_2},
        {"x": 1280 + 6800, "y": 410, "img": obstacle_image_3},
        {"x": 1280 + 7200, "y": 525, "img": obstacle_image_1},
        # Close pairs (harder)
        {"x": 1280 + 7700, "y": 525, "img": obstacle_image_2},
        {"x": 1280 + 7950, "y": 525, "img": obstacle_image_1},
        # Flying + ground challenge
        {"x": 1280 + 8400, "y": 410, "img": obstacle_image_3},
        {"x": 1280 + 8700, "y": 525, "img": obstacle_image_2},
    ]

    initial_obstacle_positions = [obs["x"] for obs in obstacles]
    # scoring and death screen
    my_font = pygame.font.SysFont("Times New Roman", 30)
    high_score = load_high_score()

    # sounds
    main_channel = pygame.mixer.Channel(0)  # menu and main music
    sfx_channel = pygame.mixer.Channel(1)  # for jump and death sounds
    main_channel.set_volume(0.4)
    sfx_channel.set_volume(0.2)
    death_sound = pygame.mixer.Sound(resource_path("assets/sounds/deathSound.mp3"))
    jump_sound = pygame.mixer.Sound(resource_path("assets/sounds/jumpSound.mp3"))
    menuSound = pygame.mixer.Sound(resource_path("assets/sounds/menuMusic.mp3"))
    menu_sound_playing = False
    previous_game_state = "menu"
    menu_states = ["menu", "settings"]
    muted = False
    clock = pygame.time.Clock()

    # mouse click
    click_handled = False

    running = True

    while running:

        # Reset click flag when mouse released
        mouse_pressed_check = pygame.mouse.get_pressed()
        if not mouse_pressed_check[0]:
            click_handled = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w or event.key == pygame.K_UP:
                    if collided == False:
                        sfx_channel.play(jump_sound)
                        if position_y >= ground_level:
                            velocity_y = -18

        # draw background first
        for i in range(len(background)):
            screen.blit(background[i], (scroll_speed + (i * background_width), 0))

        if game_state != previous_game_state and not (
            previous_game_state in menu_states and game_state in menu_states
        ):
            main_channel.stop()
            menu_sound_playing = False
        previous_game_state = game_state

        # game state check
        if game_state == "menu":
            # start menu
            panel_width = 500
            panel_height = 400
            panel_x = (1280 - panel_width) // 2  # Center horizontally
            panel_y = (720 - panel_height) // 2  # Center vertically

            # Draw panel background with border
            pygame.draw.rect(
                screen, (20, 15, 40), (panel_x, panel_y, panel_width, panel_height)
            )
            pygame.draw.rect(
                screen, (0, 255, 255), (panel_x, panel_y, panel_width, panel_height), 5
            )

            # Button dimensions
            button_width = 200
            button_height = 50
            button_x = (1280 - button_width) // 2

            game_name_font = pygame.font.SysFont("Times New Roman", 60, bold=True)
            game_name = game_name_font.render("NINJA RUNNER", True, (255, 50, 80))
            game_name_rect = game_name.get_rect(center=(640, panel_y + 80))
            screen.blit(game_name, game_name_rect)

            # Start button
            start_button_y = panel_y + 150
            pygame.draw.rect(
                screen,
                (0, 200, 200),
                (button_x, start_button_y, button_width, button_height),
            )
            pygame.draw.rect(
                screen,
                (0, 255, 255),
                (button_x, start_button_y, button_width, button_height),
                3,
            )

            start_font = pygame.font.SysFont("Times New Roman", 30)
            start_text = start_font.render("START", True, (255, 255, 255))
            start_text_rect = start_text.get_rect(center=(640, start_button_y + 25))
            screen.blit(start_text, start_text_rect)

            # Settings button
            setting_button_y = panel_y + 220

            pygame.draw.rect(
                screen,
                (0, 200, 200),
                (button_x, setting_button_y, button_width, button_height),
            )
            pygame.draw.rect(
                screen,
                (0, 255, 255),
                (button_x, setting_button_y, button_width, button_height),
                3,
            )

            setting_font = pygame.font.SysFont("Times New Roman", 30)
            setting_text = setting_font.render("SETTINGS", True, (255, 255, 255))
            setting_text_rect = setting_text.get_rect(
                center=(640, setting_button_y + 25)
            )
            screen.blit(setting_text, setting_text_rect)

            # Quit button
            quit_button_y = panel_y + 290

            pygame.draw.rect(
                screen,
                (100, 50, 80),
                (button_x, quit_button_y, button_width, button_height),
            )
            pygame.draw.rect(
                screen,
                (255, 100, 150),
                (button_x, quit_button_y, button_width, button_height),
                3,
            )

            quit_font = pygame.font.SysFont("Times New Roman", 30)
            quit_text = quit_font.render("QUIT", True, (255, 255, 255))
            quit_text_rect = quit_text.get_rect(center=(640, quit_button_y + 25))
            screen.blit(quit_text, quit_text_rect)

            # Mouse interaction
            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()

            # Music Icon placement
            musicOnImg_rect = musicOnImg.get_rect(topleft=(panel_x, panel_y))
            musicOffImg_rect = musicOffImg.get_rect(topleft=(panel_x, panel_y))

            if mouse_pressed[0] and not click_handled:
                if start_text_rect.collidepoint(mouse_pos):
                    game_state = "playing"
                    click_handled = True
                elif quit_text_rect.collidepoint(mouse_pos):
                    pygame.quit()
                    sys.exit()
                elif setting_text_rect.collidepoint(mouse_pos):
                    game_state = "settings"
                    click_handled = True

                elif musicOnImg_rect.collidepoint(mouse_pos) and not muted:
                    main_channel.pause()
                    muted = True
                    click_handled = True
                elif musicOffImg_rect.collidepoint(mouse_pos) and muted:
                    main_channel.unpause()
                    muted = False
                    click_handled = True

            # Sound
            if not menu_sound_playing:
                main_channel.play(menuSound, loops=-1)
                menu_sound_playing = True

            if not muted:
                screen.blit(musicOnImg, musicOnImg_rect)
            else:
                screen.blit(musicOffImg, musicOffImg_rect)

        elif game_state == "playing":

            frame_counter += 0.9
            pressed_keys = pygame.key.get_pressed()

            #  Update Physics ONLY if not dead
            if not collided:
                scroll_speed -= scroll_increment
                if scroll_speed <= -background_width:
                    scroll_speed = 0

                velocity_y += gravity
                position_y += velocity_y
                score += 1

            if position_y >= ground_level:
                if not (pressed_keys[pygame.K_s] or pressed_keys[pygame.K_DOWN]):
                    position_y = ground_level
                else:
                    pass  # Crouched position
                velocity_y = 0

            # Create Hitboxes based on the CURRENT position
            player_rect = active_image.get_rect(topleft=(position_x, position_y))
            player_hitbox = player_rect.inflate(-85, -40)
            player_hitbox.centerx = player_rect.centerx + 5
            player_hitbox.bottom = player_rect.bottom - 15

            # Determine the player's state/image FIRST
            if collided:
                active_image = dead_image_resized
                scroll_speed = 0
                obstacle_speed = 0
                position_y = ground_level
                game_state = "dead"
            elif position_y < ground_level:
                active_image = jumping_image_resized
            elif pressed_keys[pygame.K_s] or pressed_keys[pygame.K_DOWN]:
                active_image = tucked_image_resized
                position_y = ground_level + 20
            else:
                cycle = (frame_counter // 10) % 3
                if cycle == 0:
                    active_image = running_image_resized
                elif cycle == 1:
                    active_image = running_image_resized_2
                else:
                    active_image = running_image_resized_3

            # Obstacle logic and drawing
            for obs in obstacles:
                if not collided:  # Stop them from moving if we hit something
                    obs["x"] -= obstacle_speed
                if obs["x"] < position_x and not collided:
                    pass_count += 1
                    if pass_count == 1:
                        score += 10
                    else:
                        pass_count = 0

                # Respawn logic
                if obs["x"] <= -obs["img"].get_width():
                    obs["x"] = background_width + random.randint(0, 1100)
                    furthest_x = max(o["x"] for o in obstacles)
                    obs["x"] = furthest_x + random.randint(400, 800)
                screen.blit(obs["img"], (obs["x"], obs["y"]))

            # Check collision
            if not collided and check_collision(player_hitbox, obstacles):
                main_channel.stop()  # stop music
                sfx_channel.play(death_sound)
                collided = True

            # Difficulty scaling
            obstacle_speed, scroll_increment = check_difficulty(score // 30)

            screen.blit(active_image, (position_x, position_y))
            score_text = my_font.render(f"Score: {score//30}", True, (255, 255, 255))
            screen.blit(score_text, (10, 10))

        elif game_state == "dead":
            # high score checking
            current_score = score // 30
            high_score = update_high_score(current_score, high_score)

            # for keeping the obstacle after being dead
            for obs in obstacles:
                screen.blit(obs["img"], (obs["x"], obs["y"]))

            # Death screen panel
            panel_width = 500
            panel_height = 450
            panel_x = (1280 - panel_width) // 2
            panel_y = (720 - panel_height) // 2

            # Draw panel background with border
            pygame.draw.rect(
                screen, (20, 15, 40), (panel_x, panel_y, panel_width, panel_height)
            )
            pygame.draw.rect(
                screen, (0, 255, 255), (panel_x, panel_y, panel_width, panel_height), 5
            )

            # Game Over text (bigger font)
            game_over_font = pygame.font.SysFont("Times New Roman", 60, bold=True)
            dead_text = game_over_font.render("GAME OVER", True, (255, 50, 80))
            dead_text_rect = dead_text.get_rect(center=(640, panel_y + 70))
            screen.blit(dead_text, dead_text_rect)

            # Score text
            score_font = pygame.font.SysFont("Times New Roman", 35)
            score_text = score_font.render(f"Score: {score//30}", True, (255, 255, 255))
            score_text_rect = score_text.get_rect(center=(640, panel_y + 150))
            screen.blit(score_text, score_text_rect)

            # High score text
            high_score_font = pygame.font.SysFont("Times New Roman", 35)
            high_score_text = high_score_font.render(
                f"High Score: {high_score}", True, (0, 255, 255)
            )
            high_score_text_rect = high_score_text.get_rect(center=(640, panel_y + 195))
            screen.blit(high_score_text, high_score_text_rect)

            # Restart button
            restart_button_width = 200
            restart_button_height = 50
            restart_button_x = (1280 - restart_button_width) // 2
            restart_button_y = panel_y + 260

            pygame.draw.rect(
                screen,
                (0, 200, 200),
                (
                    restart_button_x,
                    restart_button_y,
                    restart_button_width,
                    restart_button_height,
                ),
            )
            pygame.draw.rect(
                screen,
                (0, 255, 255),
                (
                    restart_button_x,
                    restart_button_y,
                    restart_button_width,
                    restart_button_height,
                ),
                3,
            )

            restart_font = pygame.font.SysFont("Times New Roman", 30)
            restart_text = restart_font.render("RESTART", True, (255, 255, 255))
            restart_text_rect = restart_text.get_rect(
                center=(640, restart_button_y + 25)
            )
            screen.blit(restart_text, restart_text_rect)

            # Quit button
            quit_button_y = panel_y + 330

            pygame.draw.rect(
                screen,
                (100, 50, 80),
                (
                    restart_button_x,
                    quit_button_y,
                    restart_button_width,
                    restart_button_height,
                ),
            )
            pygame.draw.rect(
                screen,
                (255, 100, 150),
                (
                    restart_button_x,
                    quit_button_y,
                    restart_button_width,
                    restart_button_height,
                ),
                3,
            )

            quit_text = restart_font.render("QUIT", True, (255, 255, 255))
            quit_text_rect = quit_text.get_rect(center=(640, quit_button_y + 25))
            screen.blit(quit_text, quit_text_rect)

            # Button clicked functionality
            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()

            if mouse_pressed[0] and not click_handled:
                if restart_text_rect.collidepoint(mouse_pos):
                    reset_game()
                    for i, obs in enumerate(obstacles):
                        obs["x"] = initial_obstacle_positions[i]
                    click_handled = True
                elif quit_text_rect.collidepoint(mouse_pos):
                    pygame.quit()
                    sys.exit()
            screen.blit(active_image, (position_x, position_y))

        elif game_state == "settings":
            # Semi-transparent overlay
            overlay = pygame.Surface((1280, 720))
            overlay.set_alpha(180)
            overlay.fill((10, 5, 20))
            screen.blit(overlay, (0, 0))

            # Settings panel
            panel_width = 600
            panel_height = 500
            panel_x = (1280 - panel_width) // 2
            panel_y = (720 - panel_height) // 2

            # Panel background with border
            pygame.draw.rect(
                screen, (20, 15, 40), (panel_x, panel_y, panel_width, panel_height)
            )
            pygame.draw.rect(
                screen, (0, 255, 255), (panel_x, panel_y, panel_width, panel_height), 5
            )

            # Title
            title_font = pygame.font.SysFont("Times New Roman", 50, bold=True)
            title_text = title_font.render("SETTINGS", True, (0, 255, 255))
            title_rect = title_text.get_rect(center=(640, panel_y + 50))
            screen.blit(title_text, title_rect)

            # Controls section
            controls_font = pygame.font.SysFont("Times New Roman", 35, bold=True)
            controls_title = controls_font.render("CONTROLS", True, (255, 200, 100))
            controls_rect = controls_title.get_rect(center=(640, panel_y + 120))
            screen.blit(controls_title, controls_rect)

            # Control instructions
            instruction_font = pygame.font.SysFont("Times New Roman", 28)

            jump_text = instruction_font.render(
                "Jump: W or UP ARROW", True, (255, 255, 255)
            )
            jump_rect = jump_text.get_rect(center=(640, panel_y + 180))
            screen.blit(jump_text, jump_rect)

            duck_text = instruction_font.render(
                "Duck: S or DOWN ARROW", True, (255, 255, 255)
            )
            duck_rect = duck_text.get_rect(center=(640, panel_y + 220))
            screen.blit(duck_text, duck_rect)

            # Tips section
            tips_font = pygame.font.SysFont("Times New Roman", 30, bold=True)
            tips_title = tips_font.render("TIP", True, (100, 255, 150))
            tips_rect = tips_title.get_rect(center=(640, panel_y + 280))
            screen.blit(tips_title, tips_rect)

            tip_font = pygame.font.SysFont("Times New Roman", 24)
            tip_text = tip_font.render(
                "Jump over ground obstacles, duck under flying ones!",
                True,
                (200, 200, 200),
            )
            tip_rect = tip_text.get_rect(center=(640, panel_y + 320))
            screen.blit(tip_text, tip_rect)

            # Back button
            back_button_width = 150
            back_button_height = 45
            back_button_x = (1280 - back_button_width) // 2
            back_button_y = panel_y + 420

            pygame.draw.rect(
                screen,
                (0, 200, 200),
                (back_button_x, back_button_y, back_button_width, back_button_height),
            )
            pygame.draw.rect(
                screen,
                (0, 255, 255),
                (back_button_x, back_button_y, back_button_width, back_button_height),
                3,
            )

            back_font = pygame.font.SysFont("Times New Roman", 28)
            back_text = back_font.render("BACK", True, (255, 255, 255))
            back_text_rect = back_text.get_rect(center=(640, back_button_y + 22))
            screen.blit(back_text, back_text_rect)

            # Mouse interaction
            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()

            if mouse_pressed[0] and back_text_rect.collidepoint(mouse_pos):
                game_state = "menu"

        pygame.display.flip()

        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
