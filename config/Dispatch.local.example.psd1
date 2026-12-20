@{
    # Copy this file to Dispatch.local.psd1 for local extraction/build work.
    # Dispatch.local.psd1 is ignored and must never be committed.
    GameName = "Dispatch"
    PackageName = "Dispatch_BG_P"
    CultureFolder = "ru"
    CultureCode = "ru-RU"
    Targets = @(
        "101", "102", "103", "104", "105", "106", "107", "108",
        "OtherContent", "Shared"
    )
    SourceRoot = ""
    ExistingTranslationRoot = ""
    GamePaksDir = "C:\\Path\\To\\Dispatch\\Dispatch\\Content\\Paks"
    UnrealLocresPath = ".\\tools\\UnrealLocres.exe"
    UnrealPakPath = ".\\tools\\UnrealPak.exe"
    PythonExe = "python"

    # Supply your own key locally if you use the extraction tool.
    AesKey = ""
}
