import cv2
import numpy as np
import pygame
import os
import subprocess
import time
from constants import *

class AlertModel:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()

    def override_system_volume(self, volume=20):
        # Comando para Arch/Hyprland (Wireplumber/Pipewire)
        try:
            # subprocess.run(["pactl", "set-mute", "@DEFAULT_AUDIO_SINK@", "0"])
            subprocess.run(["pactl", "set-sink-volume", "@DEFAULT_SINK@", f"{volume}%"])
        except Exception:
            pass # Fallback silencioso

    def play_sound(self, state):
        if state == (WARNING or CAM_COVERED) and not pygame.mixer.music.get_busy():
            self.override_system_volume(50)
            warning_sound = os.path.expanduser("~/repos/sanchez_protocol/assets/warning.mp3")
            pygame.mixer.music.load(warning_sound)
            pygame.mixer.music.play()

        elif state == ALARM and not pygame.mixer.music.get_busy():
            self.override_system_volume(50)
            alarm_sound = os.path.expanduser("~/repos/sanchez_protocol/assets/alarm.mp3")
            pygame.mixer.music.load(alarm_sound)
            pygame.mixer.music.play()

        elif state == THANK_YOU:
            pygame.mixer.music.stop()

    def mute_temporarily(self, seconds=15):
        self.alarm_muted_until = time.time() + seconds
        pygame.mixer.music.stop()

    def send_remote_notification(self, msg):
        # Pode usar ntfy.sh para receber no celular
        # subprocess.run(["curl", "-d", msg, "ntfy.sh/seu_topico_sanchez_secreto"])
        print(f"[NOTIFICAÇÃO ENVIADA]: {msg}")
        pass




