import psutil

WATCHED_PROCESSES = {
    "hamachi-2.exe": "Hamachi",
    "tailscaled.exe": "Tailscale",
    "Discord.exe": "Discord",
    "steam.exe": "Steam",
    "upc.exe": "Ubisoft Connect",
    "EpicGamesLauncher.exe": "Epic Games",
    "Battle.net.exe": "Battle.net",
    "EADesktop.exe": "EA App"
}


def get_background_processes():
    running = set()
    for proc in psutil.process_iter(["name"]):
        name = proc.info["name"]
        if name in WATCHED_PROCESSES:
            running.add(WATCHED_PROCESSES[name])
    return running


if __name__ == "__main__":
    print(get_background_processes())