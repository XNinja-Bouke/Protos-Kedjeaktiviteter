"""Redigera en VBA-fil (.bas/.cls/.frm) utan att förstöra teckenkodningen.

Filen läses som Windows-1252 med CRLF, ändringarna görs och filen skrivs
tillbaka i samma format. Varje "gammal" text måste finnas exakt en gång.

Användning:
    python3 -I vbaedit.py FIL ANDRINGAR.py

ANDRINGAR.py definierar en lista E = [("gammal text", "ny text"), ...]
med vanliga radbrytningar (\\n) – skriptet sköter CRLF.
"""
import sys

path, editfile = sys.argv[1], sys.argv[2]
ns = {}
exec(open(editfile, encoding="utf-8").read(), ns)

text = open(path, "rb").read().decode("cp1252").replace("\r\n", "\n")
for old, new in ns["E"]:
    n = text.count(old)
    if n != 1:
        sys.exit(f"{path}: {n} träffar (ska vara 1) för:\n{old}")
    text = text.replace(old, new)

open(path, "wb").write(text.replace("\n", "\r\n").encode("cp1252"))
print("ok", path)
