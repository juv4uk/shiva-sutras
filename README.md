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

## Ліцензія · ВОЛЬНІСТЬ і сторонні корпуси

Авторський код, документація й дослідницькі напрацювання поширюються під [ВОЛЬНІСТЮ](LICENSE). Сторонні тексти, словники та корпуси **не перелiцензовуються**: їхнє походження й окремі умови збережено в [NOTICE-third-party.md](NOTICE-third-party.md) та локальних NOTICE-файлах.

ВОЛЬНІСТЬ — короткий людяний принцип свободи вивчати, змінювати й творити нове, не перетворюючи отриману свободу на владу над наступниками. Її переваги — зрозумілість, взаємність, рівність автора й отримувача та орієнтир на більше можливостей і меншу залежність. Це пояснює задум, але не додає юридичних умов поза п'ятьма реченнями.

Повна політика й правила для агентів: [VOLNOST-POLICY.md](https://github.com/juv4uk/pravda/blob/master/VOLNOST-POLICY.md).
