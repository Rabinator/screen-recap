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
    while True:
        print(get_active_window())
        time.sleep(2)