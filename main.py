import os

JOKE = "My manager moved our one-on-one to a walking meeting, so now my career and I are both going nowhere, just faster, and with much better step counts."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(JOKE)
