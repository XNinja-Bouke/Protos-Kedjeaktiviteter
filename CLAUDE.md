# <Applikation> – om applikationen

> Läses automatiskt av Claude i början av varje session.
> Rader märkta **TODO** är okända – fyll i/rätta.

## Översikt

- **Kund:** TODO
- **Syfte:** TODO – vad applikationen gör och vem som använder den.
- Excel/VBA-applikation (.xlsm). Arbetsboken checkas **inte** in (kunddata) – bara VBA-koden i `src/`.
- Koden exporteras med `ExporteraVBA` (modul `modExportVBA`).

## Blad (kodnamn)

| Kodnamn | Innehåll | Viktiga tabeller / kolumner |
|---|---|---|
| TODO | | |

Namngivna celler:

| Namn | Innehåll |
|---|---|
| TODO | |

## Formulär

| Formulär | Öppnas från | Syfte |
|---|---|---|
| TODO | | |

## Affärsregler

TODO – regler som bara kunden/utvecklaren vet (t.ex. vad en gråmarkerad rad betyder).

## Moduler

| Modul | Innehåll |
|---|---|
| `modExportVBA` | `ExporteraVBA` – exporterar all kod till `src/` |

Knappmakron heter `ClickEvent_<Namn>`.

## Kodkonventioner

- Kommentarer och meddelanden på **svenska**.
- Rubrikblock överst i varje procedur:
  ```vb
  ' --------------------------------------------------------
  ' DESCRIPTION
  ' ...
  '---------------------------------------------------------
  ```
- VBA-filerna lagras som **UTF-8** i Git men som **Windows-1252/CRLF** på disk.
  Följ skillen `vba-git` (`.claude/skills/vba-git/`) och kör `kontrollera.py` före commit.
- `Option Explicit` i alla moduler.
- Läs tabeller via `ListColumns("namn")`, inte fasta kolumnnummer.
- Läs stora tabeller till en array/Dictionary en gång.
- Efter `TurnOffFunctionality`: felhantering som alltid kör `TurnOnFunctionality`.
- Använd aldrig `End` för att avbryta – returnera True/False.
- Massändringar: fråga om bekräftelse först, visa sammanfattning efteråt.

## Känd teknisk skuld

- TODO

## Arbetssätt

- Claude kan inte köra Excel – all kod testas av utvecklaren på en **kopia**.
- En branch per uppdrag, pull request till `main`, release vid leverans.
- Ändringar görs i `src/` och importeras i VBA-editorn
  (ta bort gammal modul först; formulär kräver både `.frm` och `.frx`).
