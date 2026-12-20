# Bulgarian subtitle style guide

Project rules for reviewing Dispatch dialogue. These rules are a working
standard for consistency and natural Bulgarian; they do not replace an
in-game check when timing, character delivery, or branching changes the best
choice.

## Review order

For every questionable line:

1. Read the English source and the previous and following lines.
2. Identify the speaker, addressee, emotional intention, and branch context.
3. Check the established terminology and nearby Bulgarian wording.
4. Use official reference languages only as clues for meaning or gender.
5. Prefer natural Bulgarian over word-for-word structure.
6. Re-read the changed line together with its neighbours before rebuilding.

This is a local context review: a small wording change can affect agreement,
tone, punctuation, or the way a subtitle line leads into the next one.

## Interjections and short reactions

Do not translate an interjection by spelling similarity alone. Choose it from
the intended reaction and the character's voice.

| English source | Possible Bulgarian forms | Use when |
|---|---|---|
| `Huh?` | `А?`, `Какво?`, `Хм?` | `А?` for hearing/surprise; `Какво?` for a clear request to repeat; `Хм?` for puzzled hesitation |
| `Huh.` | `А?`, `Хм.`, `Ъм...` | Read the scene before choosing; a period can still represent a puzzled reaction, not necessarily a question |
| `Hmm...` / `Hm...` | `Хм...`, `Ммм...` | Thinking, doubt, or consideration |
| `Oh.` / `Oh!` | `Ох.`, `О!`, `О, ...` | `Ох` for realization or distress; `О` for a neutral realization; keep a strong exclamation only when the delivery warrants it |
| `Oh, ...` | `О, ...` / `Ох, ...` | Use a comma when the interjection introduces the rest of the sentence |
| `Ugh.` | `Уф.`, `Ох.`, `Пф.` | Fatigue, annoyance, or disgust respectively |
| `Ah.` / `Ah!` | `Аха.`, `А!`, `А, ...` | Recognition, sudden understanding, or emphasis |
| `Hey!` | `Хей!`, `Ей!` | Keep the character's register; do not normalize every call to the same form |

These are starting options, not automatic substitutions. `Аx.` is invalid
project output because it mixes Cyrillic `А` with Latin `x`; the correct
Bulgarian form must be selected from context and written entirely in Cyrillic.

## Punctuation and subtitle segmentation

- Preserve source `|` separators while reviewing. They are runtime subtitle
  segments, not ordinary prose punctuation.
- Do not add or remove `|` globally. Change it only after checking the source,
  neighbouring lines, and an in-game result.
- Use Bulgarian punctuation after an interjection: `Ох, стига.` rather than
  `Ох стига.` when the sentence continues.
- Use an ellipsis for hesitation or an unfinished thought, not as a universal
  replacement for pauses.
- Use an em dash or the project's established dash style for interruption only
  when the source and surrounding lines show an interruption.
- Do not copy a dangling English `--` mechanically. At the end of a Bulgarian
  subtitle, use `...` when the thought trails off; use `—` for a clear
  interruption in the middle of a sentence, normally with spaces around it
  (`Това — това нещо ли е?`). Use the ordinary hyphen `-` inside abbreviations
  (`г-н`, `г-жа`) and for stuttering or a deliberately cut-off word
  (`н-не`, `опасн-`); do not use an em dash there. For stuttering, write the
  actual Bulgarian hesitation rather than leaving an English-style double
  dash. Keep `--` only for a deliberate graphic/system effect.
- Keep caret emphasis, placeholders, markup, and keys byte-for-byte compatible
  with the build format.

## Quotation marks

- In Bulgarian target text, use Bulgarian quotation marks: opening `„` and
  closing `“` (`„така“`).
- This applies to quoted words, titles, nicknames, and quoted names inside a
  subtitle, including when the quoted text is English.
- Straight `"` is reserved for technical/code-like text or a deliberate source
  exception. Do not replace it blindly because escaped JSON quotes and nested
  quotations require separate handling.

## Gender and address

- Check who is speaking and who is being addressed before changing a gendered
  adjective or participle.
- Use neutral Bulgarian wording when the context does not establish gender.
- Prefer informal singular address in dialogue unless the scene clearly calls
  for formality.
- Do not infer Bulgarian gender mechanically from Russian, Spanish, French,
  Italian, Portuguese, or Macedonian; use those translations as corroborating
  evidence only.

## Naturalness and calques

- Preserve the joke, intent, aggression, and character voice rather than the
  English word order.
- Avoid English-shaped phrases when Bulgarian has a normal conversational form.
- Keep profanity at a similar intensity, but prefer idiomatic Bulgarian
  profanity over literal nonsense.
- For names and brands, follow `working/TERMINOLOGY.md` and keep one spelling
  consistently across the episode.

## Character and glyph hygiene

- Bulgarian words must not contain accidental Latin look-alike characters.
- Run the mixed-script scan after each correction batch.
- Treat usernames, acronyms, brands, placeholders, and intentional English
  terms as explicit exceptions and review them manually.
- Check both JSON and CSV/PO representations when a target is changed so the
  working formats do not drift.

## Team and assignment terminology

The English verb `cut` is context-dependent and must not be translated
mechanically as „изключвам“:

- `cut from a job` / `cut from an assignment` → „отстранявам от задача“ or
  „махам от задачата“;
- `cut from the Z-Team` → „отстранявам от Z-отбора“ or „махам от отбора“;
- `fire` / `fired from the company` → „уволнявам“ / „уволнен“.

Use „уволнявам“ only when the source explicitly means losing employment with
SDN. The episode storyline normally concerns removing or retaining heroes in
the Z-Team, not dismissing them from the company.

## Review status labels

Use these labels in local review notes:

- `confirmed` — meaning and form are clear from source and scene;
- `context-needed` — neighbouring lines or gameplay branch are required;
- `style` — technically correct, but needs more natural Bulgarian;
- `gender` — agreement or addressee must be verified;
- `format` — separator, markup, placeholder, or glyph issue;
- `keep` — checked and intentionally left unchanged.
