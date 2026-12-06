param(
    [Parameter(Mandatory = $true)][string]$Src,
    [string]$OutDir = 'render',
    [string]$Prefix = 'slide',
    [int]$Width = 1600,
    [int]$Height = 900
)

$ErrorActionPreference = 'Stop'

$srcPath = (Resolve-Path $Src).Path
$outPath = Join-Path (Get-Location) $OutDir
New-Item -ItemType Directory -Force -Path $outPath | Out-Null

$ppt = New-Object -ComObject PowerPoint.Application
$pres = $ppt.Presentations.Open($srcPath, $true, $false, $false)

try {
    for ($i = 1; $i -le $pres.Slides.Count; $i++) {
        $file = Join-Path $outPath ('{0}-{1:D2}.png' -f $Prefix, $i)
        $pres.Slides.Item($i).Export($file, 'PNG', $Width, $Height)
        Write-Output ("exported " + $file)
    }
}
finally {
    $pres.Close()
    $ppt.Quit()
}
