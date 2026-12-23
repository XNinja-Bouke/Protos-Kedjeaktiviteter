# Mall för Excel/VBA-projekt

Startpunkt för nya kundprojekt. Klicka **Use this template → Create a new repository**
och döp det nya repot till `kund-applikation`, t.ex. `svegro-dagsplanering`.

## Innehåll

| Fil | Syfte |
|---|---|
| `.gitattributes` | VBA-filer lagras som UTF-8 på GitHub men som Windows-1252/CRLF på disk |
| `.gitignore` | Arbetsböcker (kunddata) checkas aldrig in |
| `src/modExportVBA.bas` | Exporterar all VBA-kod från arbetsboken till `src/` |
| `CLAUDE.md` | Beskrivning av applikationen – fyll i TODO-raderna |
| `.claude/skills/vba-git/` | Regler och skript för VBA i Git |

## Kom igång med ett nytt projekt

1. Skapa repot från mallen (privat) och klona det med GitHub Desktop till `C:\GitHub\`.
2. I Excel: importera `src\modExportVBA.bas` i arbetsboken.
3. Ligger arbetsboken på OneDrive/SharePoint: sätt `EXPORT_MAPP` överst i modulen,
   t.ex. `C:\GitHub\kund-applikation\src`.
4. Slå på *Lita på åtkomst till VBA-projektets objektmodell*
   (Arkiv → Alternativ → Säkerhetscenter → Inställningar för makron).
5. Kör `ExporteraVBA`, gör en commit ("Första export") och **Push origin**.
6. Fyll i `CLAUDE.md` – eller be Claude göra ett första utkast utifrån koden.

## Arbetssätt

- `main` = det kunden har. En branch per uppdrag, pull request för granskning.
- Kundönskemål som **issues**, leveranser som **releases** (t.ex. `v1.4`).
- Kontrollera att kundavtalet tillåter att koden ligger i ett privat repo.
