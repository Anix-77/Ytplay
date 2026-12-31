import os
import subprocess

from ytscrape import YouTube

k = None
while True:
    music = input("music name ")
    if music == "q": break
    with YouTube() as yt:
        videos = yt.search(music, max_results=5)
        videos = videos.to_dict()
        for x in videos:
            print(x["title"])
        z = int(input("chose the index number from index 0 to 4 "))
        result = subprocess.run(
            ["yt-dlp", "-g", "-f", "best[ext=mp4]", videos[z]["url"]],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            print("Cannot play")
            continue
        if k and k.poll() == None:
            k.terminate()
        if "nt" in os.name:
            k = subprocess.Popen(
                ["vlc", "--no-video","--intf", "dummy", result.stdout.strip().splitlines()[0]],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                stdin=subprocess.DEVNULL,
            )
        else:
            k = subprocess.Popen(
                ["cvlc", "--no-video", result.stdout.strip().splitlines()[0]],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                stdin=subprocess.DEVNULL,
            )
if k and k.poll() == None:
    k.terminate()
