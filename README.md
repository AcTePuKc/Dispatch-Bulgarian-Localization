# Dispatch Bulgarian Localization

Working Bulgarian localization workspace for Dispatch.

The original scripts, documentation, and Bulgarian localization contributions
are licensed under [CC BY-NC 4.0](LICENSE.md). This does not license the game
or any of its original assets.

Keep machine-specific paths in an ignored local config file, not in this
README.

This workspace keeps the newer mod workflow:

- `source/` contains original extracted `.locres` files.
- `working/` contains editable Bulgarian JSON/CSV files.
- `output/` contains rebuilt translated `.locres` files.
- `pak-staging/` contains the UnrealPak staging tree.
- `pak-output/` contains the generated `.pak`.

Dispatch uses encrypted UE pak chunks for the shipped game content. This
workspace intentionally builds an old-style `.pak` localization override only;
do not use IO Store, `.utoc`/`.ucas`, or retoc for this project.

## Current priority

The Bulgarian translation for Season 1 (Episodes 101–108, Shared, and
OtherContent) is complete and available in the first public beta release.

The remaining work is quality assurance: checking the translated strings
in-game across story branches, confirming terminology and character voices,
and recording any known fallback-to-English cases. These checks do not mean
that the translation itself is unfinished.

## Translation decisions and FAQ

Use [working/translation-faq.md](working/translation-faq.md) as the running
record of context-dependent translation decisions, terminology choices,
character voice notes, and questions that need to remain consistent across
episodes. Add an entry there whenever a translation is settled because of
scene context, audio, a reference language, or a discussion with other
translators.

## Main commands

Import the old translation into this workspace:

```powershell
python .\tools\import_existing_dispatch.py --config .\config\Dispatch.local.psd1
```

Build all `.locres` outputs:

```powershell
.\tools\build-dispatch-locres.ps1 -ConfigPath .\config\Dispatch.config.psd1
```

Build the `.pak` without deploying:

```powershell
.\tools\build-dispatch-pak.ps1 -ConfigPath .\config\Dispatch.config.psd1 -DeployToGame $false
```

Refresh the official localization snapshot from the installed game. This
requires the AES key in the ignored `config/Dispatch.local.psd1` file:

```powershell
.\tools\extract-dispatch-localization.ps1
```

For local contributor setup, copy `config/Dispatch.local.example.psd1` to
`config/Dispatch.local.psd1` and change only your local game path. Add your own
AES key only if you need to extract localization data. The local file is
ignored and must never be committed. Users installing a released `.pak` do not
need this file or an AES key.

Build combined reference tables after extracting official localization files:

```powershell
python .\tools\build_reference_table.py `
  --working .\working\102.bg.json `
  --csv-dir .\reference\official-csv\102 `
  --po .\reference\official-extract\Dispatch\Content\Localization\102\en\102.po `
  --output-csv .\reference\102.references.csv `
  --output-json .\reference\102.references.json `
  --cultures ru es fr it pt-BR de
```

Run a quick QA report for episode 102:

```powershell
python .\tools\qa_dispatch_episode.py --input .\working\102.bg.json --output .\working\102.qa.md
```

Build a reference-assisted gender/register context report:

```powershell
python .\tools\build_gender_context.py `
  --input .\working\102.bg.json `
  --references .\reference\102.references.json `
  --output .\working\102.gender-context.md `
  --context 2
```

## Editing rules

- Edit `working/<target>.bg.json`.
- Preserve `key`, `source`, placeholders, tags, carets, line breaks, and escaped sequences.
- For Dispatch, keep the shipped folder override as `ru` unless the game exposes Bulgarian as a selectable culture.
- Treat in-game QA findings as follow-up corrections to the completed Season 1
  translation.
