param(
    [Parameter(Mandatory = $true)][string]$Src,
    [double]$Tolerance = 1.5
)

$ErrorActionPreference = 'Stop'

$srcPath = (Resolve-Path $Src).Path
$ppt = New-Object -ComObject PowerPoint.Application
$ppt.Visible = -1
$pres = $ppt.Presentations.Open($srcPath, $true, $false, $false)

try {
    foreach ($slide in $pres.Slides) {
        foreach ($shp in $slide.Shapes) {
            if ($shp.HasTextFrame -eq 0) { continue }
            $tf = $shp.TextFrame2
            if ($tf.HasText -eq 0) { continue }
            $tr = $tf.TextRange
            $txt = $tr.Text.Trim()
            if ($txt.Length -eq 0) { continue }

            $bh = $tr.BoundHeight
            $bw = $tr.BoundWidth
            $h = $shp.Height
            $w = $shp.Width

            if (($bh -gt ($h + $Tolerance)) -or ($bw -gt ($w + $Tolerance))) {
                $short = $txt -replace "`r|`n", ' / '
                if ($short.Length -gt 42) { $short = $short.Substring(0, 42) }
                Write-Output ("p{0:D2} shape={1} box={2:N1}x{3:N1} text={4:N1}x{5:N1} | {6}" -f `
                    $slide.SlideIndex, $shp.Name, $w, $h, $bw, $bh, $short)
            }
        }
    }
}
finally {
    $pres.Close()
    $ppt.Quit()
}
