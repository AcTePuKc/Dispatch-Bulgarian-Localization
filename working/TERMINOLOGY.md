# Dispatch Bulgarian Terminology

## Title and roles

- Dispatch -> Диспечер
- dispatcher -> диспечер
- hero -> герой
- villain -> злодей
- mission / job / task -> задача, мисия според контекста
- performance -> представяне
- citizen -> гражданин
- security -> охрана

## Canon and names

Treat the reviewed Bulgarian in episodes 101 and 102 as canonical unless the user explicitly asks to change it.

If a later episode or extracted file disagrees with that canon, align the new text to the established form below instead of inventing a fresh variant.

Verified forms:

- Bone Zone -> Кокалеста Зона
- Vanderstenk -> Вандерстенк
- Vanderstenker -> Вандерстенкър
- Vanderstink -> Вандерстинк
- Vanderstank -> Вандерстанк
- VAND-GO -> ВАНД-ГО
- SDN -> СДМ
- SDN-T -> СДМ-Т
- VANDCO / VAND-CO -> ВАНДКО
- Phoenix Program -> Програма Феникс
- Mecha Man -> Меха Мен
- Blonde Blazer -> Блонд Блейзър
- Sonar -> Сонар
- Invisigal -> Инвизигъл
- Malevola -> Малевола
- Waterboy -> Уотърбой
- Phenomaman -> Феномамен
- Mandy -> Манди
- Thumbstick -> Тъмбстик
- Astral Pulse -> Астрал Пулс
- Astral Pulse — енергийният източник/ядро на бронята „Меха Мен“; в контекст може да се споменава накратко като „Пулса“.
- Astral Pulses -> Астрал Пулсове
- Coop (прякор) -> Куп; женски персонаж
- Coupé -> Купе
- Brainteaser -> Брейнтийзър
- Flambae -> Фламбе
- Proto Pulse -> Прото Пулс; при членуване: Прото Пулса
- Victor Vazlav -> Виктор Вазлав
- Vazlav -> Вазлав

Do not reintroduce these drift forms:

- Mecha Man -> Меха Мен (not Мехамен, Мека Мен, or Меха Човек)
- Invisigal -> Инвизигъл (not Инвизигал)
- Blonde Blazer -> Блонд Блейзър (not Блонди Блейзър)

## Character-name audit

These are proper names, not descriptive phrases. Keep the canonical form in
dialogue, subtitles, menus, mission titles, and choice summaries:

- Waterboy -> Уотърбой (not „Момчето на водата“ or „момче за всичко“)
- Invisigal -> Инвизигъл (not Инвизигал or Невидива)
- Lightningstruck -> Лайтнингстрък (not Молниеносец)
- Punch Up -> Пънч Ъп (not Пънч-ъп, Панч Ъп, or Пънч-Ъп)
- Mecha Man -> Меха Мен (not Меча Ман, Мехамен, Мека Мен, or Меха Човек)

`Б. Блейзър` is retained only where the source itself uses the abbreviated
name `B. Blazer`; it is not a competing spelling of `Блонд Блейзър`.

Intentional source mistakes stay in the specific dialogue line when the
character is mispronouncing or improvising a name. They do not become the
canonical spelling in character labels, menus, mission titles, or other UI.

Current project choice:

- Life Trade -> Размяна на живот (use this consistently for the Malevola ability;
  do not alternate with „Жизнен обмен“ or „Жизнена размяна“)
- Gigaburger -> Гигабургер
- Sour Patch Kids -> Саур Пач Кидс
- Peen Teens -> Пишльовци
- Beef -> Биф
- Waterboy -> Уотърбой
- Wetwipeboy -> Мокрокърпичко
- Normie -> простосмъртен; мн.ч. Простосмъртните
- narc -> доносник
- Nordstrom Rack -> Нордстром Рак
- Chad -> Чад
- Punch Up -> Пънч Ъп
- Stormguards -> Стражите на бурята
- Yachtie/Yachties -> яхтсмен/яхтсмените
- Freegoes -> Свободняците
- Volta Virtu -> Волта Вирту
- Deadly Dozen -> Смъртоносната дузина

Brand names that stay unchanged unless the user asks otherwise:

- McDonald's-style transliterated brands use Bulgarian sound-alike forms.

Brand and venue transliterations:

- YouTopia -> Ютопия
- Radio Shack -> Радио Шак
- Geek Squad -> Гийк Скуад
- Tokyo Dream Sushi -> Токио Дрийм Суши
- Hot Topic -> Хот Топик
- Comic Pug -> Комикс Пъг
- Nostalgia Alley -> Алея Носталгия
- BrandtTech -> БрандТек
- Ferrari -> Ферари
- UCT -> Калифорнийският университет в Торънс; кратко: КУТ
- Brainteaser-themed labels and outcomes use Brainteaser -> Брейнтийзър, not a descriptive translation.
- Flambae stays transliterated as Фламбе.
- Sour Patch Kids stays transliterated as Саур Пач Кидс.

Visible organization, public-service, and brand handles are localized consistently:

- @SDN-T -> @СДМ-Т
- @SDNTipline -> @СДМ-Сигнали
- @TorrTurts -> @ТорънсКостенурки
- @TorrancePD -> @ПолицияТорънс
- @VANDCO -> @ВАНДКО
- @WestCoBank -> @УестКоБанк
- @bonezone -> @КокалестаЗона
- @gigaburger -> @Гигабургер

Personal usernames stay unchanged (for example, @Hernandez2414 or @kimmart).

Notes:

- Use the translated acronym form in prose and UI labels.
- Keep the `@` form, but translate it when it identifies an in-world organization, public service, or brand; preserve personal usernames.
- Use transliterated brand names consistently when they already read like spoken names in Bulgarian.
- Dispatch plural forms that need runtime inflection should use ICU plural syntax with `one`, `few`, `many`, and `other`.
- For the "Last record" minute string, the working form is `Последният запис е преди {NumMinutes} {NumMinutes}|plural(one=минута, few=минути, many=минути, other=минути).`

## Style

Detailed subtitle and interjection rules are in
`docs/bulgarian-subtitle-style.md`.
Character-specific tone and register are tracked in
`working/character-voice-map.md`.

- Default player-facing address: informal singular where possible.
- Avoid unnecessary formal `Вие` in UI and tutorial text.
- For unknown speaker/player gender, prefer neutral Bulgarian constructions.
- Dialogue should sound natural and character-specific, not literal English.
- Keep profanity intensity close to the original, but avoid clumsy literal phrasing.

## Episode 102 QA focus

- Repair wrong masculine/feminine/neuter forms in dialogue.
- Check whether the speaker is male/female before changing participles and adjectives.
- Use Russian or another official localization only as context, not as a source for Bulgarian calques.
- When terminology differs across files, prefer the already reviewed wording from 101/102 over a new guess.
- If a later file contains a different spelling for a verified term, treat it as drift and align it back to the canonical form.
