<!-- vyshnia-logo -->
<h5 align="center"><samp>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;,-.&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;,'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;/&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;.--'.-'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;.&nbsp;&nbsp;\&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;'&nbsp;.&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`---'&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<br>
&nbsp;.-~~~~~~~~~~~~~~~~~~~~~-.<br>
&nbsp;(&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;~&nbsp;&nbsp;)<br>
&nbsp;`-.__.-~~-.__.-~~-.__.--'<br>
&nbsp;|&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;|<br>
&nbsp;|=======================|<br>
&nbsp;|&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;*&nbsp;&nbsp;.&nbsp;&nbsp;|<br>
&nbsp;|_______________________|
</samp></h5>

# Śiva-sūtras · Епістемічне дослідження

**Автор · Author:** [AHAPXICT](https://github.com/juv4uk)

Фундаментальне дослідження системи **Śiva-sūtras** (граматика Паніні) і водночас **експериментальна модель формального знання** — як відрізняти доведене від припущеного.

Ми діємо як **дослідники, а не знавці**. Негативний результат (спростування гіпотези) — теж розширення карти знань.

---

## Почни звідси

1. **[RESEARCH_MAP.md](RESEARCH_MAP.md)** — актуальний статус усіх ключових тверджень (що доведено / відкрито / спростовано)
2. Нижче — два напрямки і структура репо

### За 30 секунд

| Напрямок | Що вже є |
|----------|----------|
| **А. Математика 42-класової моделі** | $M_{min} = 14$ доведено в моделі; канонічний клас без колізій імен |
| **Б. Epistemic Pipeline** | Система вчиться казати «я не знаю»; `Reproducibility ≠ Authenticity` |
| **В. Звуки у 14 бітах (UPC14)** | Усі 305 поєднань pratyāhāra збіглися з другою реалізацією; 860 із 860 випадків sandhi кінцевих змичних і 861 пара savarṇa — без розбіжностей |

Числа рядка «В» взято із [записів перевірок](prototype/UPC14-v2.md); там само названо, чого ще не перевірено.

Повний статус — у таблиці [RESEARCH_MAP.md](RESEARCH_MAP.md).

---

## Два проєкти в одному

### А. Математична модель Śiva-sūtras
Комбінаторика і топологія 42 класів Паніні.
- Глобальний мінімум маркерів **14**
- Канонічна структура — єдина, що уникає колізії імен (у межах моделі)

### Б. Epistemic Pipeline (сліпа реконструкція)
Щоб уникнути циклічної аргументації, пайплайн має виводити класи «наосліп» з тексту і жорстко маркувати брак доказів (`UNRESOLVED-BY-EVIDENCE`).

---

## Структура

```text
ksetra/        — поле фактів і джерел
hypotheses/    — припущення (ранні — заморожені)
experiments/   — атаки на припущення (+ historical_archive/)
journal/       — незмінний літопис знання
tests/         — машинні інваріанти
docs/          — методологія, claims-export, coordination
```

Правила для агентів: `.agents/rules/` · [AGENTS.md](AGENTS.md)

---

## Координація

`shiva-sutras` — upstream-епістемічний авторитет: експортує claims (ID, статус, evidence, scope), **не** архітектурні поради downstream (напр. `my-lisp-panini`).  
Контракт: `docs/epistemic-coordination.md` · реєстр: `docs/claims-export.yaml`

---

## Права та ВОЛЬНОСТІ · сторонні корпуси

Авторський код, документація й дослідницькі напрацювання поширюються під [ВОЛЬНОСТЯМИ](LICENSE). Сторонні тексти, словники та корпуси **не перелiцензовуються**: їхнє походження й окремі умови збережено в [NOTICE-third-party.md](NOTICE-third-party.md) та локальних NOTICE-файлах.

Текст ВОЛЬНОСТЕЙ — коротке людяне формулювання свободи вивчати, змінювати й творити нове, не перетворюючи отриману свободу на владу над наступниками. Їхні переваги — зрозумілість, взаємність, рівність автора й отримувача та орієнтир на більше можливостей і меншу залежність. Усе сказано в самому LICENSE.

Повна політика й правила для агентів: [LICENSING-POLICY.md](https://github.com/juv4uk/pravda/blob/master/docs/LICENSING-POLICY.md).


## Ліцензія та походження

**Авторство.** Авторська робота в цьому репозиторії є виключно роботою AHAPXICT. Автор не дозволяє применшувати його внесок у розвиток наук і технологій або приписувати його роботу машині чи іншій людині.

**Authorship.** The authored work in this repository is solely the work of AHAPXICT. The author does not permit belittling this contribution to science and technology, or attributing the work to a machine or to another person.

**Виправлення історичної атрибуції:** AI-моделі та програмні агенти не мають суб'єктності й не можуть бути авторами або співавторами. Власник відкликав машинні трейлери, але старі повідомлення комітів поки не переписані. Деталі наведено в [заяві власника для цього репозиторію](docs/AUTHORSHIP-ATTRIBUTION-CORRECTION-2026-12-23.md) та [центральному реєстрі корекцій](https://github.com/juv4uk/pravda/blob/master/docs/AUTHORSHIP-CORRECTIONS-2026-12-23.md).

Авторська робота AHAPXICT у цьому репозиторії — під **ВОЛЬНОСТЯМИ** ([LICENSE](LICENSE)). Чужі роботи, upstream, форки, vendor, submodule, SDK, залежності, дані, моделі, firmware та медіа зберігають власні ліцензії, права, attribution і NOTICE. Кореневий LICENSE не перелицензовує автоматично все дерево.

Переваги ВОЛЬНОСТЕЙ: свобода користування, вивчення, зміни й творення нового; взаємність волі; симетрія автора й користувача; недопущення влади над наступником; орієнтир на більше можливостей і меншу залежність; лаконічність і людська зрозумілість. Усе сказано в самому LICENSE.

Не називай ВОЛЬНОСТІ MIT/GPL/Apache, copyleft, public domain, OSI-approved або стандартним SPDX ID. Не домислюй патентні права, warranties, liability, termination, sublicensing, source disclosure, share-alike чи галузеві заборони. Не переносити VEPL/HFL-чернетки в чинні умови. Не змінюй LICENSE без прямого рішення власника.

Авторські програми й пояснення відокремлюються від сторонніх академічних текстів, корпусів, словників і датасетів. Дотримуйся локального NOTICE та джерельних умов.

Повні правила для агентів, переваг і provenance: [політика ВОЛЬНОСТЕЙ](https://github.com/juv4uk/pravda/blob/master/docs/LICENSING-POLICY.md).
