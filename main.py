import os
LINE = "Restart in 10:00 to fix the update button. It will close your 47 tabs, lose that one unsaved doc, and ignore 'Remind me later' — that button was only ever decorative."
os.makedirs("/output", exist_ok=True) if os.access("/", os.W_OK) else None
try:
    with open("/output/entry.txt", "w") as f:
        f.write(LINE + "\n")
except OSError:
    with open("entry.txt", "w") as f:
        f.write(LINE + "\n")
print(LINE)
