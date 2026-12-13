"""Write the game character's one-line Yelp review to /output/entry.txt."""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 He has died to the same spike trap 41 times and now "
    "calls it 'our spot' \u2014 I respawn, he sighs, we return like it's a "
    "couples' retreat. Would not be controlled again."
)

assert 1 <= len(LINE) <= 199, len(LINE)
assert "\n" not in LINE
assert "spike trap" in LINE and "respawn" in LINE
assert LINE.startswith("\u2605\u2606\u2606\u2606\u2606")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
