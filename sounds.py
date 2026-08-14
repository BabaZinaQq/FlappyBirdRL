import os
from pygame import mixer

mixer.init()

try:
    snd_wing = mixer.Sound(os.path.join("sounds", "sfx_wing.mp3"))
    snd_die = mixer.Sound(os.path.join("sounds", "sfx_die.mp3"))
    snd_point = mixer.Sound(os.path.join("sounds", "sfx_point.mp3"))
except Exception:
    snd_wing = snd_die = snd_point = None

def set_volume(level):
    if snd_wing:
        snd_wing.set_volume(level)
    if snd_die:
        snd_die.set_volume(level)
    if snd_point:
        snd_point.set_volume(level)

def play_wing():
    if snd_wing:
        snd_wing.play()

def play_die():
    if snd_die:
        snd_die.play()

def play_point():
    if snd_point:
        snd_point.play()