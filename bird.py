import os
from pygame import *
from settings import *
from sounds import play_wing  # <--- Додали імпорт


class Bird:

    def __init__(self):
        self.rect = Rect(
            150,
            WINDOW_SIZE[1] // 2 - PLAYER_HEIGHT // 2,
            PLAYER_WIDTH,
            PLAYER_HEIGHT,
        )
        self.vel_y = 0

        bird_path = os.path.join("img", "image_0.png")
        self.base_image = image.load(bird_path)
        self.base_image = transform.scale(
            self.base_image, (PLAYER_WIDTH, PLAYER_HEIGHT)
        ).convert_alpha()

        self.image = self.base_image
        self.rotated_rect = self.rect

    def jump(self):
        self.vel_y = JUMP_POWER
        play_wing()  # <--- Програємо звук при стрибку

    def update(self, is_playing):
        if is_playing:
            self.vel_y += GRAVITY
            self.rect.y += int(self.vel_y)

        angle = -self.vel_y * BIRD_ANGLE_FACTOR
        angle = max(-90, min(angle, 45))

        self.image = transform.rotate(self.base_image, angle)
        self.rotated_rect = self.image.get_rect(center=self.rect.center)

    def draw(self, window):
        window.blit(self.image, self.rotated_rect)

    def reset(self):
        self.rect.y = WINDOW_SIZE[1] // 2 - PLAYER_HEIGHT // 2
        self.vel_y = 0