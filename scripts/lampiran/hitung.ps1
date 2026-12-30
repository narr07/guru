# Hitung rumus dengan Excel dan buat PDF pratinjau. Pakai: pwsh hitung.ps1 <folder unduhan> <folder pdf>
param([string]$Sumber, [string]$Pdf, [string]$Pola = '*')
New-Item -ItemType Directory -Force $Pdf | Out-Null
$x = New-Object -ComObject Excel.Application
$x.Visible = $false; $x.DisplayAlerts = $false
try {
  foreach ($f in Get-ChildItem $Sumber -Filter "$Pola.xlsx") {
    $b = $x.Workbooks.Open($f.FullName)
    $x.CalculateFull()
    $salah = 0; $rumus = 0
    foreach ($s in $b.Worksheets) {
      foreach ($c in $s.UsedRange.Cells) { if ($c.HasFormula) { $rumus++; if ($c.Text -like '#*') { $salah++; "$($f.Name) $($s.Name) $($c.Address()) $($c.Text)" } } }
    }
    $b.RemovePersonalInformation = $true
    $b.Worksheets.Item(1).Activate()
    $b.Save()
    $b.ExportAsFixedFormat(0, (Join-Path $Pdf ($f.BaseName + '.pdf')))
    $b.Close($false)
    "$($f.Name): $rumus rumus, $salah galat"
  }
} finally { $x.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($x) }
