import time


# States
IDLE = "IDLE"
WARNING = "WARNING"
THANK_YOU = "THANK_YOU"
ALARM = "ALARM"
CAM_COVERED = "CAM_COVERED"
SHUT_DOWN = "SHUT_DOWN"

class StateModel:
    def __init__(self):
        print("started state machine")

    def define_state(self, data, prev_state, auth_state):
        state = prev_state
        auth_state = auth_state

        # 1. Verifica Desativação
        if auth_state == "deactivated":
            state = SHUT_DOWN
            time.sleep(2)
            return state


        # 2. Analisa ameaças
        known_present = any(f["name"] != "Desconhecido" for f in data["faces"])
        unknown_faces = [f for f in data["faces"] if f["name"] == "Desconhecido"]
        
        is_threat = len(unknown_faces) > 0 and not known_present
        current_distance = min([f["distance"] for f in unknown_faces]) if is_threat else 999

        if data["covered"]:
            if state != CAM_COVERED:
                state = CAM_COVERED
                state_timer = time.time()
            
            if time.time() - state_timer < 5:
                pass
                # alert.play_sound("warning")
            else:
                state = ALARM
                
        elif state == CAM_COVERED and not data["covered"]:
            state = IDLE

        elif is_threat:
            if state == IDLE or state == THANK_YOU:
                state = WARNING
                last_distance = current_distance
                state_timer = time.time()
            
            elif state == WARNING:
                
                # Se persistir por 5 segundos ou se aproximar mais de 15cm repentinamente
                if (time.time() - state_timer > 5) or (current_distance < last_distance - 15):
                    state = ALARM
                
                # Se a pessoa recuou (distância aumentou 30cm, simulando 2 passos)
                elif current_distance > last_distance + 30:
                    state = THANK_YOU
                    state_timer = time.time()

            elif state == ALARM:
                pass

        else: # Sem ameaças
            if state == THANK_YOU:
                if time.time() - state_timer > 3: # Exibe por 3 segundos
                    state = IDLE
            elif state != ALARM: # Uma vez no alarme, só sai com senha
                state = IDLE

        return state
