import argparse
import time
import sys
import pygame
import cv2
from vision_model import VisionModel
from auth_model import AuthModel
from state_model import StateModel
from view import View

# States
IDLE = "IDLE"
WARNING = "WARNING"
THANK_YOU = "THANK_YOU"
ALARM = "ALARM"
CAM_COVERED = "CAM_COVERED"
SHUT_DOWN = "SHUT_DOWN"

class Control:
    def __init__(self):
        parser = argparse.ArgumentParser(description="Protocolo Sanchez de Segurança")
        parser.add_argument("-s", "--silent", action="store_true", help="Ativa sem alarmes sonoros")
        self.args = parser.parse_args()

        self.state = IDLE
        state_timer = time.time()
        last_distance = 999

        self.main_loop()


    def main_loop(self):
        # Models
        vision = VisionModel()
        auth = AuthModel(password="123")
        state_machine = StateModel()
        # View
        view = View(silent_mode=self.args.silent)
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pass # Impede que fechem no 'X' (se houver borda)
                elif event.type == pygame.KEYDOWN:
                    auth.process_key_event(event)       


            # 2. Processa Câmera
            frame, data = vision.process_frame()
            
            # Permite renderizar eventos do pygame para não travar a janela
            pygame.event.pump()


            # 4. Máquina de Estados
            self.state = state_machine.define_state(data, self.state, auth.state)
            view.render_ui(frame, self.state)

            if(self.state == SHUT_DOWN):
                break

        # Limpeza
        vision.cap.release()
        cv2.destroyAllWindows()
        pygame.quit()
        sys.exit(0)

if __name__ == "__main__":
    Control()
