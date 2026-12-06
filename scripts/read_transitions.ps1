param(
    [Parameter(Mandatory = $true)][string]$Src
)

$ErrorActionPreference = 'Stop'

$srcPath = (Resolve-Path $Src).Path
$ppt = New-Object -ComObject PowerPoint.Application
$ppt.Visible = -1
$pres = $ppt.Presentations.Open($srcPath, $true, $false, $false)

try {
    foreach ($slide in $pres.Slides) {
        $tr = $slide.SlideShowTransition
        $count = $slide.TimeLine.MainSequence.Count
        Write-Output ("p{0:D2} effect={1} duration={2} animations={3}" -f `
            $slide.SlideIndex, $tr.EntryEffect, $tr.Duration, $count)
    }
}
finally {
    $pres.Close()
    $ppt.Quit()
}
