# Your Wallet the Day After Payday: One Honest Line.
#
# The wallet speaks in first person. Drafts that only said "I'm broke"
# were generic; the brief rewards one exact detail, so the final line
# names the purchase ($180 sneakers bought "on sale"), the exact
# remainder ($4.17), the maxed transit card, and rent leaving Friday.
# The closer gives rent a landlord's confidence, which is the joke.
# Revision after running it: kept the line at 136 characters, well
# under the 200 cap, so every specific detail stays readable.

import os

LINE = ("Payday me bought $180 sneakers 'on sale'; today I'm down to "
        "$4.17, a maxed transit card, and rent leaving Friday like "
        "it owns the place.")

assert 1 <= len(LINE) <= 200, len(LINE)
assert LINE.strip() == LINE and "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
