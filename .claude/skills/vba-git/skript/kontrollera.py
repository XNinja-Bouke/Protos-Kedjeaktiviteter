"""Kontrollera att VBA-filerna i ett Git-repo lagras som UTF-8 och checkas ut
som Windows-1252 med CRLF.

Körs från repots rot:
    python3 -I .claude/skills/vba-git/skript/kontrollera.py

Kontrollerar för varje .bas/.cls/.frm som Git känner till:
  1. att .gitattributes ger working-tree-encoding=CP1252 och eol=crlf
  2. att innehållet i Git (indexet) är giltig UTF-8 utan CR
  3. att filen på disk är Windows-1252 med CRLF
  4. att en ny utcheckning blir byte för byte lika med filen på disk
"""
import os
import subprocess
import sys
import tempfile

def git(*args, data=None):
    return subprocess.run(["git", *args], input=data, capture_output=True, check=True).stdout

files = [f for f in git("ls-files", "-z").decode().split("\0")
         if f.lower().endswith((".bas", ".cls", ".frm"))]
if not files:
    sys.exit("Inga VBA-filer hittades i Git.")

fel = []
attrs = git("check-attr", "working-tree-encoding", "eol", "--", *files).decode()
for line in attrs.splitlines():
    path, attr, value = [p.strip() for p in line.split(":", 2)]
    want = {"working-tree-encoding": "cp1252", "eol": "crlf"}[attr]
    if value.lower() != want:
        fel.append(f"{path}: {attr} är '{value}', ska vara '{want}'")

with tempfile.TemporaryDirectory() as tmp:
    git("checkout-index", "-f", f"--prefix={tmp}/", "--", *files)
    for f in files:
        blob = git("show", f":{f}")
        try:
            blob.decode("utf-8")
        except UnicodeDecodeError:
            fel.append(f"{f}: lagras inte som UTF-8 i Git")
        if b"\r" in blob:
            fel.append(f"{f}: lagras med CR i Git")
        if os.path.exists(f):
            disk = open(f, "rb").read()
            try:
                disk.decode("cp1252")
            except UnicodeDecodeError:
                fel.append(f"{f}: filen på disk är inte Windows-1252")
            if disk.replace(b"\r\n", b"").count(b"\n"):
                fel.append(f"{f}: filen på disk har radslut utan CR")
            if open(os.path.join(tmp, f), "rb").read() != disk:
                fel.append(f"{f}: ny utcheckning skiljer sig från filen på disk")

if fel:
    print("FEL:")
    print("\n".join("  " + r for r in fel))
    sys.exit(1)
print(f"OK – {len(files)} VBA-filer lagras som UTF-8 och checkas ut som Windows-1252/CRLF.")
