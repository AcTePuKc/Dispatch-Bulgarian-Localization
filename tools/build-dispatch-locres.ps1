param(
    [string]$ConfigPath = ".\config\Dispatch.config.psd1",
    [ValidateSet("auto", "csv", "json")]
    [string]$TranslationFormat = "json",
    [string]$WorkspaceRoot = "",
    [string]$CultureFolder = ""
)

$ErrorActionPreference = "Stop"

if ([string]::IsNullOrWhiteSpace($WorkspaceRoot)) {
    $WorkspaceRoot = Split-Path -Parent (Split-Path -Parent $PSCommandPath)
}

$ConfigPath = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($ConfigPath)
$config = Import-PowerShellDataFile -LiteralPath $ConfigPath
$buildScript = Join-Path $WorkspaceRoot "build-locres.ps1"
if ([string]::IsNullOrWhiteSpace($CultureFolder)) {
    $CultureFolder = [string]$config.CultureFolder
}

foreach ($target in $config.Targets) {
    $source = Join-Path $WorkspaceRoot ("source\{0}.en.locres" -f $target)
    $json = Join-Path $WorkspaceRoot ("working\{0}.bg.json" -f $target)
    $csv = Join-Path $WorkspaceRoot ("working\{0}.bg.csv" -f $target)
    $po = Join-Path $WorkspaceRoot ("working\{0}.bg.po" -f $target)
    $output = Join-Path $WorkspaceRoot ("output\{0}.{1}.locres" -f $target, $CultureFolder)

    & $buildScript `
        -WorkspaceRoot $WorkspaceRoot `
        -ConfigPath $ConfigPath `
        -LocalizationTargetName $target `
        -CultureTag $CultureFolder `
        -SourceLocresPath $source `
        -TranslationJsonPath $json `
        -TranslationCsvPath $csv `
        -TranslationPoPath $po `
        -OutputLocresPath $output `
        -TranslationFormat $TranslationFormat
}
