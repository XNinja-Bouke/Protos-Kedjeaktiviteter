---
name: vba-git
description: Hantera Excel-VBA-kod (.bas, .cls, .frm, .frx) i Git och GitHub så att å, ä och ö alltid lagras som UTF-8 på GitHub men skrivs ut som Windows-1252 med CRLF på disk, som VBA-editorn kräver. Använd när ett nytt VBA-repo sätts upp, när VBA-filer läggs till, redigeras eller committas, när svenska tecken visas som � på GitHub, eller när VBA-kod ska exporteras från en arbetsbok till Git.
---

# VBA i Git – alltid UTF-8 på GitHub

VBA-editorn läser och skriver bara **Windows-1252** (ANSI) med **CRLF**. GitHub visar
**UTF-8**. Git löser det med `working-tree-encoding`: filerna lagras som UTF-8 i Git
och skrivs ut som Windows-1252/CRLF på disk.

**Regel:** VBA-filer lagras *alltid* som UTF-8 i Git och *alltid* som Windows-1252/CRLF
på disk. Ändra aldrig detta, och föreslå aldrig Windows-inställningen
"Beta: Använd Unicode UTF-8" – den förstör å, ä och ö i VBA-editorn.

## 1. Nytt repo (eller repo som saknar inställningen)

1. Kopiera `mallar/gitattributes` till repots rot som `.gitattributes` och
   `mallar/gitignore` som `.gitignore` (den stoppar arbetsböcker med kunddata).
   Finns filerna redan: lägg till raderna som saknas.
2. Kopiera `mallar/modExportVBA.bas` till `src/` – byte för byte (`cp`), aldrig via ett
   verktyg som skriver UTF-8.
3. Finns det redan VBA-filer i Git: `git add --renormalize .` och sedan `git add .gitattributes`.
   Alla VBA-filer visas då som ändrade en gång – på disk är de oförändrade.
4. Kör kontrollen (avsnitt 4) innan du committar.

Användaren gör sedan en gång i Excel: importera `modExportVBA.bas`, sätt `EXPORT_MAPP`
om arbetsboken ligger på OneDrive/SharePoint, slå på
"Lita på åtkomst till VBA-projektets objektmodell" och kör `ExporteraVBA`.

## 2. Redigera VBA-filer

Filerna på disk är Windows-1252 med CRLF. Verktyg som Edit/Write läser och skriver
UTF-8 och vägrar eller förstör sådana filer. Använd i stället:

```bash
python3 -I .claude/skills/vba-git/skript/vbaedit.py src/Modul.bas /sökväg/till/andringar.py
```

där `andringar.py` (lägg den i scratchpad, inte i repot) innehåller
`E = [("gammal text", "ny text"), ...]` med vanliga `\n`. Varje gammal text måste
finnas exakt en gång.

- **Läsa** en fil: `iconv -f CP1252 -t UTF-8 src/Modul.bas | tr -d '\r'`
- **Ny fil:** skriv den som UTF-8 i scratchpad och konvertera:
  `sed 's/$/\r/' ny.bas | iconv -f UTF-8 -t CP1252 > src/Ny.bas`
- `.frx` är binär och följer alltid med sin `.frm` – ändra den aldrig.

## 3. Committa

- Ändra aldrig `.gitattributes` så att VBA-filer blir `-text` eller förlorar
  `working-tree-encoding=CP1252`.
- `git diff` visar UTF-8 och ska ha korrekta å, ä och ö. Ser du `�` i diffen har en fil
  sparats med fel kodning – rätta innan commit.

## 4. Kontrollera

Kör från repots rot före varje commit som rör VBA-filer:

```bash
python3 -I .claude/skills/vba-git/skript/kontrollera.py
```

Den kontrollerar att attributen är satta, att Git lagrar UTF-8 utan CR, att filerna på
disk är Windows-1252/CRLF och att en ny utcheckning blir byte för byte lika. Committa
inte om den skriver `FEL`.

## 5. Import tillbaka till Excel

Säg till användaren: ta bort den gamla modulen i VBA-editorn och importera filen från
`src/` (Arkiv → Importera fil). Formulär kräver både `.frm` och `.frx`. Bladmoduler och
`ThisWorkbook` (`.cls` av dokumenttyp) kan inte importeras – där klistras koden in.
Testa alltid på en kopia av arbetsboken.
