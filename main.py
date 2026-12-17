import os

LINE = "2030 headline: Despite a decade of smart everything, the most reliable notification is still Mom — unmuted since birth — asking if you've eaten."
assert len(LINE) <= 160, len(LINE)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
