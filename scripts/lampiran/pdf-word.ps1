# Buat PDF pratinjau dari berkas Word. Pakai: pwsh pdf-word.ps1 <folder unduhan> <folder pdf>
param([string]$Sumber, [string]$Pdf, [string]$Pola = '*')
New-Item -ItemType Directory -Force $Pdf | Out-Null
$w = New-Object -ComObject Word.Application
$w.Visible = $false; $w.DisplayAlerts = 0
try {
  foreach ($f in Get-ChildItem $Sumber -Filter "$Pola.docx") {
    $d = $w.Documents.Open($f.FullName, $false, $true)
    $d.ExportAsFixedFormat((Join-Path $Pdf ($f.BaseName + '.pdf')), 17)
    $d.Close(0)
  }
} finally { $w.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($w) }
