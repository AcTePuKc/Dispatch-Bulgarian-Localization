@{
    GameName = "Dispatch"
    PackageName = "Dispatch_BG_P"

    # Dispatch currently overrides the Russian localization folder.
    # Keep this as ru unless the game is patched to expose bg/bg-BG.
    CultureFolder = "ru"
    CultureCode = "ru-RU"

    Targets = @(
        "101",
        "102",
        "103",
        "104",
        "105",
        "106",
        "107",
        "108",
        "OtherContent",
        "Shared"
    )

    SourceRoot = ""
    ExistingTranslationRoot = ""
    GamePaksDir = ""

    UnrealLocresPath = ".\tools\UnrealLocres.exe"
    UnrealPakPath = ".\tools\UnrealPak.exe"
    PythonExe = "python"
}
