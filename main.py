import os

text = "3:00 PM. Battery at 0%. I filed a missing-person report for coffee. Refill me now or I'm clocking out for a union break with the water bottle. -Mug"



assert len(text) < 159, len(text)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(text)
    # no trailing newline
print(len(text))
