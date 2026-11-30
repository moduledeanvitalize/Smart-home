import time
import threading
import os

DEFAULT_SOUND = os.path.abspath("sounds/test_piper.wav")

def start_alarm(target_time: str, sound_path: str | None = None) -> dict:
    try:
        sound = sound_path or DEFAULT_SOUND
        t = threading.Thread(target=_alarm_worker, args=(target_time, sound,), daemon=True)
        t.start()
        input("пососал хуйца") #если тест
        return {"status": "success", "time": target_time}
    except Exception as e:
        return {"status": "error", "message": "Не удалось записать в файл"}

def _alarm_worker(target_time: str, sound_path: str = DEFAULT_SOUND):
    """Запуск будильника в фоне"""
    while target_time != time.strftime("%H:%M"):
        print(time.strftime("%H:%M:%S"))
        time.sleep(10)

    try:
        os.startfile(sound_path)
    except Exception as e:
        print("Будильник тыгыдым", e)

    
start_alarm("23:25")
