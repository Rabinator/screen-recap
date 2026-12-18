import time
import psutil
import win32gui
import win32process


def get_active_window():
    hwnd = win32gui.GetForegroundWindow()
    title = win32gui.GetWindowText(hwnd)
    _, pid = win32process.GetWindowThreadProcessId(hwnd)
    try:
        process_name = psutil.Process(pid).name()
    except (psutil.NoSuchProcess, psutil.AccessDenied, ValueError):
        process_name = "unknown"
    return process_name, title


if __name__ == "__main__":
    from datetime import datetime
    from database import get_connection, save_session

    conn = get_connection()
    current = get_active_window()
    start = datetime.now()
    print("Tracking läuft... (Strg+C zum Beenden)")

    try:
        while True:
            time.sleep(2)
            new = get_active_window()
            if new != current:
                now = datetime.now()
                save_session(conn, current[0], current[1], start, now)
                print(f"Gespeichert: {current[0]} ({(now - start).seconds}s)")
                current, start = new, now
    except KeyboardInterrupt:
        save_session(conn, current[0], current[1], start, datetime.now())
        conn.close()
        print("Beendet.")