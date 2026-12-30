import cv2
import numpy as np
import pygame
import os
import subprocess
import time
from constants import *

class View:
    def __init__(self, silent_mode=False):
        pygame.init()
        pygame.mixer.init()
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        self.font_large = pygame.font.SysFont(None, 120)
        self.font_medium = pygame.font.SysFont(None, 80)
        self.silent_mode = silent_mode
        self.alarm_muted_until = 0

    def render_ui(self, frame, state="IDLE", bg_color=(80, 50, 80), text_color=(255, 255, 255)):
        text = ""

        if state == IDLE:
            text = "ESTE NOTEBOOK ESTÁ PROTEGIDO"

        elif state == WARNING:
            text = "AFASTE-SE DO NOTEBOOK"
            bg_color = (10, 80, 80)

        elif state == THANK_YOU:
            text = "OBRIGADO ;)"
            bg_color = (10, 80, 10)

        elif state == ALARM:
            text = "COLOQUE O NOTEBOOK DE VOLTA NO LUGAR E AFASTE-SE!!!!"
            bg_color = (80, 10, 10)

        elif state == CAM_COVERED:
            text = "DESCUBRA A CÂMERA IMEDIATAMENTE"
            bg_color = (10, 80, 80)

        elif state == SHUT_DOWN:
            text = "PROTOCOLO DESARMADO"
            bg_color = (10, 80, 5)

        if state==ALARM and int(time.time() * 10) % 2 == 0:
            bg_color = (135, 0, 0)
            text_color = (255, 255, 0)

        self.screen.fill(bg_color)
        
        # 1. Renderiza a Câmera no centro da tela
        if (state == WARNING or state == CAM_COVERED) and frame is not None:
            # OpenCV usa BGR, Pygame usa RGB
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            # Pygame inverte os eixos X e Y em relação as matrizes do Numpy
            frame_surf = pygame.surfarray.make_surface(np.swapaxes(frame_rgb, 0, 1))

            rect = frame_surf.get_rect(center=self.screen.get_rect().center)
            self.screen.blit(frame_surf, rect)

        # 2. Renderiza o Texto por cima da tela
        img = self.font_large.render(text, True, text_color)
        # Joga o texto lá pro topo (Y=100) para não cobrir o rosto da câmera
        rect = img.get_rect(center=(self.screen.get_rect().centerx, 100))
        self.screen.blit(img, rect)

        pygame.display.flip()
