from pygame import *
from random import randint
from settings import *
from sounds import play_point


def generate_pipes(count, start_x=None):
    pipes = []
    if start_x is None:
        start_x = WINDOW_SIZE[0]

    for _ in range(count):
        height = randint(MIN_PIPE_HEIGHT, MAX_PIPE_HEIGHT)
        top_pipe = Rect(start_x, 0, PIPE_WIDTH, height)
        bottom_pipe = Rect(start_x, height + GAP, PIPE_WIDTH, WINDOW_SIZE[1] - (height + GAP))
        pipes.extend([top_pipe, bottom_pipe])
        start_x += PIPE_DISTANCE
    return pipes


def update_and_draw_pipes(window, pipes, is_playing, score):
    for pie in pipes[:]:
        if is_playing:
            pie.x -= PIPE_SPEED

        draw.rect(window, 'green', pie)

        if pie.x <= -pie.w:
            pipes.remove(pie)
            if pie.y == 0:
                score += 1
                play_point()

    if len(pipes) < 10:
        pipes += generate_pipes(5)

    return score