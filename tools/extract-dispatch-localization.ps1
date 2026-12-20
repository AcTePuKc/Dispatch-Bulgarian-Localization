param(
    [string]$ConfigPath = ".\config\Dispatch.local.psd1",
    [string]$OutputRoot = ".\reference\official-extract-current",
    [string]$GamePaksDir = "",
    [string]$AesKey = "",
    [switch]$Force
)

$ErrorActionPreference = "Stop"

$workspaceRoot = Split-Path -Parent (Split-Path -Parent $PSCommandPath)
$configPath = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath(
    (Join-Path $workspaceRoot $ConfigPath)
)
$config = Import-PowerShellDataFile -LiteralPath $configPath

if ([string]::IsNullOrWhiteSpace($GamePaksDir)) {
    $GamePaksDir = [string]$config.GamePaksDir
}
if ([string]::IsNullOrWhiteSpace($AesKey)) {
    $AesKey = [string]$config.AesKey
}
if ([string]::IsNullOrWhiteSpace($GamePaksDir)) {
    throw "GamePaksDir is missing from the local config."
}
if ([string]::IsNullOrWhiteSpace($AesKey)) {
    throw "AesKey is missing from the local config."
}

$repak = Join-Path $workspaceRoot "tools\repak\repak.exe"
$outputPath = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath(
    (Join-Path $workspaceRoot $OutputRoot)
)
$pakNames = @(
    "pakchunk0-WindowsNoEditor.pak",
    "pakchunk2-WindowsNoEditor.pak",
    "pakchunk4-WindowsNoEditor.pak",
    "pakchunk6-WindowsNoEditor.pak",
    "pakchunk8-WindowsNoEditor.pak",
    "pakchunk10-WindowsNoEditor.pak",
    "pakchunk12-WindowsNoEditor.pak",
    "pakchunk14-WindowsNoEditor.pak",
    "pakchunk16-WindowsNoEditor.pak"
)

if (-not (Test-Path -LiteralPath $repak)) {
    throw "repak.exe not found: $repak"
}
if ((Test-Path -LiteralPath $outputPath) -and -not $Force) {
    throw "Output already exists: $outputPath. Use -Force only for an intentional refresh."
}
if (Test-Path -LiteralPath $outputPath) {
    Remove-Item -LiteralPath $outputPath -Recurse -Force
}
New-Item -ItemType Directory -Path $outputPath | Out-Null

foreach ($pakName in $pakNames) {
    $pakPath = Join-Path $GamePaksDir $pakName
    if (-not (Test-Path -LiteralPath $pakPath)) {
        throw "Required pak is missing: $pakPath"
    }

    Write-Host "Extracting $pakName"
    & $repak -a $AesKey unpack $pakPath -o $outputPath -s ../../../ -f -i "Dispatch/Content/Localization" -q
    if ($LASTEXITCODE -ne 0) {
        throw "repak failed for $pakName with exit code $LASTEXITCODE"
    }
}

Write-Host "Localization extraction complete: $outputPath"
