import time
import threading
import os

DEFAULT_SOUND = os.path.abspath("music/Kuba_-_Vstavaj_Donbass_(SkySound7.net).mp3")

def start_alarm(target_time: str, sound_path: str | None = None, days: list[int] | None = None) -> dict:

    try:
        sound = sound_path or DEFAULT_SOUND
        parsed = time.strptime(target_time, "%H:%M")
        target_time = time.strftime("%H:%M", parsed)
        t = threading.Thread(target=_alarm_worker, args=(target_time, sound,), daemon=True)
        t.start()
        return {"status": "success", "time": target_time}
    except Exception as e:
        return {"status": "error", "message": f"Не удалось поставить будильник {e}"}
    

def _alarm_worker(target_time: str, sound_path: str = DEFAULT_SOUND):
    """Запуск будильника в фоне"""
    while target_time != time.strftime("%H:%M"):
        time.sleep(10)
    try:
        os.startfile(sound_path)
    except Exception as e:
        print("Будильник тыгыдым", e)

    

