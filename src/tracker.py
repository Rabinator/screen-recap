import time
import psutil
import win32api
import win32gui
import win32process


IDLE_THRESHOLD = 300  # Sekunden ohne Eingabe = abwesend


def get_process_name(pid):
    try:
        return psutil.Process(pid).name()
    except (psutil.NoSuchProcess, psutil.AccessDenied, ValueError):
        return "unknown"


def get_active_window():
    hwnd = win32gui.GetForegroundWindow()
    title = win32gui.GetWindowText(hwnd)
    _, pid = win32process.GetWindowThreadProcessId(hwnd)
    process_name = get_process_name(pid)

    # Store-Apps: echtes Programm im Unterfenster suchen
    if process_name == "ApplicationFrameHost.exe":
        children = []
        win32gui.EnumChildWindows(hwnd, lambda child, _: children.append(child), None)
        for child in children:
            _, child_pid = win32process.GetWindowThreadProcessId(child)
            if child_pid != pid:
                process_name = get_process_name(child_pid)
                break

    return process_name, title


def get_idle_seconds():
    last_input = win32api.GetLastInputInfo()
    return (win32api.GetTickCount() - last_input) / 1000


def get_current_state():
    process_name, title = get_active_window()
    if get_idle_seconds() >= IDLE_THRESHOLD:
        is_idle = 1
    else:
        is_idle = 0
    return (process_name, title, is_idle)


if __name__ == "__main__":
    from datetime import datetime
    from database import get_connection, save_window_session, save_audio_session, save_background_session
    from audio import get_playing_processes
    from background import get_background_processes

    conn = get_connection()
    current = get_current_state()
    start = datetime.now()
    print("Tracking läuft... (Strg+C zum Beenden)")

    audio_start = {}
    background_start = {}

    try:
        while True:
            time.sleep(2)
            now = datetime.now()
            playing = get_playing_processes()
            background = get_background_processes()

            for name in playing - set(audio_start):
                audio_start[name] = now

            for name in set(audio_start) - playing:
                save_audio_session(conn, name, audio_start[name], now)
                print(f"Audio gespeichert: {name}")
                del audio_start[name]

            for name in background - set(background_start):
                background_start[name] = now

            for name in set(background_start) - background:
                save_background_session(conn, name, background_start[name], now)
                print(f"Background gespeichert: {name}")
                del background_start[name]

            new = get_current_state()
            if new != current:
                save_window_session(conn, current[0], current[1], start, now, current[2])
                if current[2] == 1:
                    afk = "(AFK)"
                else:
                    afk = ""
                print(f"Gespeichert: {current[0]} ({(now - start).seconds}s) {afk}")
                current, start = new, now
    except KeyboardInterrupt:
        save_window_session(conn, current[0], current[1], start, datetime.now(), current[2])
        for name in audio_start:
            save_audio_session(conn, name, audio_start[name], datetime.now())
        for name in background_start:
            save_background_session(conn, name, background_start[name], datetime.now())
        conn.close()
        print("Beendet.")