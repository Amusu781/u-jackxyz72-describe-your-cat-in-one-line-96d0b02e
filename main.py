import os
import shutil

LINE = "She's never slept in the £300 velvet bed; she sleeps in the box it came in, then on my laptop mid-call, as if I work for her."

os.makedirs("/output", exist_ok=True)
for name in os.listdir("/output"):
    path = os.path.join("/output", name)
    if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
    else:
        os.remove(path)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
