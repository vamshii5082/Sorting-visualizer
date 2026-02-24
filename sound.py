# sound.py
import os
import pygame

# Initialize mixer once
if not pygame.mixer.get_init():
    pygame.mixer.init(frequency=44100, size=-16, channels=2)

BASE_DIR = os.path.dirname(__file__)
SOUND_DIR = os.path.join(BASE_DIR, "piano-mp3")

SWAP_PATH = os.path.join(SOUND_DIR, "piano_middle_c.mp3")
COMPARE_PATH = os.path.join(SOUND_DIR, "piano_e.mp3")
COMPLETE_PATH = os.path.join(SOUND_DIR, "piano_g.mp3")

# Load sounds safely
def load(path):
    try:
        return pygame.mixer.Sound(path)
    except Exception as e:
        print("Sound load error:", path, e)
        return None

swap_sound = load(SWAP_PATH)
compare_sound = load(COMPARE_PATH)
complete_sound = load(COMPLETE_PATH)

def play_swap():
    if swap_sound:
        swap_sound.play()

def play_compare():
    if compare_sound:
        compare_sound.play()

def play_complete():
    if complete_sound:
        complete_sound.play()