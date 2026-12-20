param(
    [string]$ConfigPath = ".\config\Dispatch.config.psd1",
    [string]$WorkspaceRoot = "",
    [string]$CultureFolder = "bg",
    [string]$CultureCode = "bg",
    [string]$PackageName = "Dispatch_BG_CultureTest_P",
    [ValidateSet("auto", "csv", "json")]
    [string]$TranslationFormat = "json",
    [bool]$DeployToGame = $false,
    [string]$GamePaksDir = ""
)

$ErrorActionPreference = "Stop"

if ([string]::IsNullOrWhiteSpace($WorkspaceRoot)) {
    $WorkspaceRoot = Split-Path -Parent (Split-Path -Parent $PSCommandPath)
}

$ConfigPath = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($ConfigPath)
$config = Import-PowerShellDataFile -LiteralPath $ConfigPath

if ([string]::IsNullOrWhiteSpace($GamePaksDir)) {
    $GamePaksDir = [string]$config.GamePaksDir
}

$toolsDir = Join-Path $WorkspaceRoot "tools"
$outputDir = Join-Path $WorkspaceRoot "pak-output"
$stagingRoot = Join-Path $WorkspaceRoot ("pak-staging\{0}" -f $PackageName)
$pakPath = Join-Path $outputDir ("{0}.pak" -f $PackageName)
$responseFile = Join-Path $toolsDir ("filelist-{0}.txt" -f $PackageName)
$unrealPak = [string]$config.UnrealPakPath
$locmetaTool = Join-Path $toolsDir "locmeta_tool.py"
$officialLocRoot = Join-Path $WorkspaceRoot "reference\official-extract\Dispatch\Content\Localization"

& (Join-Path $toolsDir "build-dispatch-locres.ps1") `
    -ConfigPath $ConfigPath `
    -TranslationFormat $TranslationFormat `
    -WorkspaceRoot $WorkspaceRoot `
    -CultureFolder $CultureFolder

if (Test-Path -LiteralPath $stagingRoot) {
    Remove-Item -LiteralPath $stagingRoot -Recurse -Force
}

New-Item -ItemType Directory -Force -Path $outputDir | Out-Null
$responseLines = New-Object System.Collections.Generic.List[string]

foreach ($target in $config.Targets) {
    $sourceLocres = Join-Path $WorkspaceRoot ("output\{0}.{1}.locres" -f $target, $CultureFolder)
    $targetRoot = Join-Path $stagingRoot ("Dispatch\Content\Localization\{0}" -f $target)
    $cultureDir = Join-Path $targetRoot $CultureFolder
    $stagingLocres = Join-Path $cultureDir ("{0}.locres" -f $target)
    $stagingLocmeta = Join-Path $targetRoot ("{0}.locmeta" -f $target)
    $officialLocmeta = Join-Path $officialLocRoot ("{0}\{0}.locmeta" -f $target)

    New-Item -ItemType Directory -Force -Path $cultureDir | Out-Null
    Copy-Item -LiteralPath $sourceLocres -Destination $stagingLocres -Force

    if (Test-Path -LiteralPath $officialLocmeta) {
        & python $locmetaTool add-culture --input $officialLocmeta --output $stagingLocmeta --culture $CultureCode
        if ($LASTEXITCODE -ne 0) {
            throw "locmeta generation failed for $target"
        }
        $responseLines.Add(('"{0}" "../../../Dispatch/Content/Localization/{1}/{1}.locmeta"' -f $stagingLocmeta, $target))
    }

    $responseLines.Add(('"{0}" "../../../Dispatch/Content/Localization/{1}/{2}/{1}.locres"' -f $stagingLocres, $target, $CultureFolder))
}

Set-Content -LiteralPath $responseFile -Value $responseLines -Encoding ASCII

if (Test-Path -LiteralPath $pakPath) {
    Remove-Item -LiteralPath $pakPath -Force
}

& $unrealPak $pakPath "-create=$responseFile"
if ($LASTEXITCODE -ne 0) {
    throw "UnrealPak failed with exit code $LASTEXITCODE"
}

if ($DeployToGame) {
    if ([string]::IsNullOrWhiteSpace($GamePaksDir)) {
        throw "DeployToGame is enabled, but GamePaksDir is empty. Pass -GamePaksDir or use -DeployToGame `$false."
    }
    New-Item -ItemType Directory -Force -Path $GamePaksDir | Out-Null
    Copy-Item -LiteralPath $pakPath -Destination (Join-Path $GamePaksDir ("{0}.pak" -f $PackageName)) -Force
}

Write-Host ("Built Dispatch culture test pak: {0}" -f $pakPath)
