from pycaw.pycaw import AudioUtilities

AUDIO_ACTIVE = 1  # Windows-Code für "spielt gerade Ton ab"


def get_playing_processes():
    playing = set()
    for session in AudioUtilities.GetAllSessions():
        if session.Process and session.State == AUDIO_ACTIVE:
            playing.add(session.Process.name())
    return playing


if __name__ == "__main__":
    import time
    while True:
        print(get_playing_processes())
        time.sleep(2)