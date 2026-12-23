Attribute VB_Name = "modExportVBA"
Option Explicit



' --------------------------------------------------------
' DESCRIPTION
' Exporterar all VBA-kod (moduler, klasser, formulär, bladkod)
' till mappen "src" bredvid arbetsboken, så att den kan läggas i Git.
'
' KRÄVS EN GÅNG:
' Arkiv > Alternativ > Säkerhetscenter > Inställningar för Säkerhetscenter >
' Inställningar för makron > bocka i "Lita på åtkomst till VBA-projektets objektmodell"
'
' Ligger arbetsboken på OneDrive/SharePoint (sökväg börjar med https),
' fyll i EXPORT_MAPP nedan med en lokal mapp, t.ex. "C:\Git\dagsplanering\src".
' --------------------------------------------------------

Private Const EXPORT_MAPP As String = ""

Public Sub ExporteraVBA()

    Dim folder As String
    Dim comp As Object
    Dim ext As String
    Dim n As Long

    ' ---- Välj mapp ----------------------------------------------------
    If EXPORT_MAPP <> "" Then
        folder = EXPORT_MAPP
    ElseIf LCase$(Left$(ThisWorkbook.Path, 4)) = "http" Then
        MsgBox "Arbetsboken ligger i molnet. Fyll i EXPORT_MAPP i modExportVBA.", vbExclamation
        Exit Sub
    Else
        folder = ThisWorkbook.Path & "\src"
    End If

    If Dir(folder, vbDirectory) = "" Then MkDir folder

    ' ---- Rensa gamla exportfiler (så borttagna moduler försvinner) ----
    On Error Resume Next
    Kill folder & "\*.bas"
    Kill folder & "\*.cls"
    Kill folder & "\*.frm"
    Kill folder & "\*.frx"
    On Error GoTo 0

    ' ---- Exportera ----------------------------------------------------
    For Each comp In ThisWorkbook.VBProject.VBComponents

        Select Case comp.Type
            Case 1:   ext = ".bas"   ' standardmodul
            Case 2:   ext = ".cls"   ' klassmodul
            Case 3:   ext = ".frm"   ' UserForm (+ .frx skapas automatiskt)
            Case 100: ext = ".cls"   ' blad / ThisWorkbook
            Case Else: ext = ""
        End Select

        If ext <> "" Then
            ' hoppa över blad utan kod
            If Not (comp.Type = 100 And comp.CodeModule.CountOfLines <= 2) Then
                comp.Export folder & "\" & comp.Name & ext
                n = n + 1
            End If
        End If

    Next comp

    MsgBox n & " moduler exporterade till:" & vbCrLf & folder, vbInformation, "Export VBA"

End Sub
