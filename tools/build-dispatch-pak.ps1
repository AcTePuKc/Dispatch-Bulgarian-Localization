param(
    [string]$ConfigPath = ".\config\Dispatch.config.psd1",
    [ValidateSet("auto", "csv", "json", "po")]
    [string]$TranslationFormat = "auto",
    [string]$WorkspaceRoot = "",
    [bool]$DeployToGame = $true,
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

$packageName = [string]$config.PackageName
$cultureFolder = [string]$config.CultureFolder
$stagingRoot = Join-Path $WorkspaceRoot ("pak-staging\{0}" -f $packageName)
$outputDir = Join-Path $WorkspaceRoot "pak-output"
$pakPath = Join-Path $outputDir ("{0}.pak" -f $packageName)
$responseFile = Join-Path $WorkspaceRoot ("tools\filelist-{0}.txt" -f $packageName)
$unrealPak = [string]$config.UnrealPakPath

& (Join-Path $WorkspaceRoot "tools\build-dispatch-locres.ps1") `
    -ConfigPath $ConfigPath `
    -TranslationFormat $TranslationFormat `
    -WorkspaceRoot $WorkspaceRoot

if (Test-Path -LiteralPath $stagingRoot) {
    Remove-Item -LiteralPath $stagingRoot -Recurse -Force
}

New-Item -ItemType Directory -Force -Path $outputDir | Out-Null
$responseLines = New-Object System.Collections.Generic.List[string]

foreach ($target in $config.Targets) {
    $sourceLocres = Join-Path $WorkspaceRoot ("output\{0}.{1}.locres" -f $target, $cultureFolder)
    $stagingDir = Join-Path $stagingRoot ("Dispatch\Content\Localization\{0}\{1}" -f $target, $cultureFolder)
    $stagingLocres = Join-Path $stagingDir ("{0}.locres" -f $target)
    New-Item -ItemType Directory -Force -Path $stagingDir | Out-Null
    Copy-Item -LiteralPath $sourceLocres -Destination $stagingLocres -Force

    $responseLines.Add(('"{0}" "../../../Dispatch/Content/Localization/{1}/{2}/{1}.locres"' -f $stagingLocres, $target, $cultureFolder))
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
    Copy-Item -LiteralPath $pakPath -Destination (Join-Path $GamePaksDir ("{0}.pak" -f $packageName)) -Force
}

Write-Host ("Built Dispatch pak: {0}" -f $pakPath)
