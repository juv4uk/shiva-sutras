# NOTICE — сторонні дані та матеріали в shiva-sutras

**Оновлено:** 2026-12-23 · **Відповідальний:** owner (Сакші/Vyasa
лише фіксують provenance)

Цей репозиторій містить сторонні дані. Їхні ліцензії НЕ належать нам;
кожен блок нижче фіксує джерело й умови. Загальна матриця екосистеми:
`/home/agents/ecosystem/docs/policy/LICENSE-MATRIX.md`

---

## 1. Санскритський корпус (Layer 1 + Layer 2)

- **Джерело:** github.com/drdhaval2785/sanskritworld_texts
  (дамп текстів з www.sanskritworld.in, д-р Дхавал Патель)
- **Оригінальні джерела:** sanskritdocuments.org · GRETIL ·
  Gaudiya Grantha Mandira
- **Умови:** scholarly use only, некомерційно; терміни як на
  оригінальних сайтах. Повний текст: `ksetra/sanskritworld_texts/NOTICE.md`
- **Наше використання:** дослідження Aṣṭādhyāyī / панінian grammar —
  відповідає умовам.

## 2. ВЕСУМ — словник української мови (extensions, планується)

- **Джерело:** github.com/brown-uk/dict_uk (ВЕСУМ 6.8.x)
- **Ліцензія:** **GPLv3** — автори проєкту brown-uk.
- **Правила використання в цьому репо:**
  - локальне дослідження, конвертація, порівняння з панінian
    морфологією — дозволено, з атрибуцією;
  - похідні датасети тримати тут (GPL-сумісне місце), НЕ переносити
    в інші сховища екосистеми;
  - при дистрибуції похідного — GPLv3 успадковується.
- **Статус:** репо склонено на диск; у git ще не введено.

## 3. EPE dataset — форма яєць (використовується в WSM-24)

- **Джерело:** datadryad.org/dataset/doi:10.5061/dryad.f4qrfj719
  «Egg-shape data of six species of poultry», Shi et al. 2023
  (стаття: Plants 14:3398, MDPI).
- **Файли:** EPE.csv (параметри EPE), edge_data.zip (2221 контур).
- **Ліцензія:** ⚠️ ПЕРЕВІРИТИ на сторінці датасету (Dryad типово
  CC0/CC-BY; стаття MDPI — open access). До публікації похідних
  результатів — зафіксувати точну ліцензію тут.

## 4. Sarvam AI / FlagEmbedding BGE-M3 (сервіси, не дані)

- Sarvam AI — хмарний API (умови див. sarvam.ai); використання:
  лінгвістичний другий свідок.
- BGE-M3 (FlagEmbedding, MIT) — локальні ембеддинги корпусу;
  ембеддинги наших текстів — наші дані.

## 5. Звірочні таблиці для UPC14

Лежать у [`docs/upc14-oracles-converted`](docs/upc14-oracles-converted) і в `prototype/oracles`; джерело й коміт названо також на початку кожного файла.

| Джерело | Що взято | Коміт | Умови |
|---|---|---|---|
| [ambuda-org/vidyut](https://github.com/ambuda-org/vidyut) | Наслідки правил sandhi | `8da2f90b` | MIT, за README авторів; окремого файла з умовами вони не подали |
| [CharlesCNorton/paninian-verified](https://github.com/CharlesCNorton/paninian-verified) | Відповідності приголосних | `9d2e3efa` | MIT, Copyright (c) 2025 CharlesCNorton |
| [ashtadhyayi-com/data](https://github.com/ashtadhyayi-com/data) | Лише факти: назва pratyāhāra та її звуки | `5744762f` | Не вказано; тексту не скопійовано |

## 6. GRETIL: Kāśikāvṛtti та Aṣṭādhyāyī

- **Де:** `external_data/`, а також уривки в `ksetra/astadhyayi/sources/KASIKA-*.yaml`.
- **Kāśikāvṛtti:** видання А. Шарми, Osmania University, Hyderabad, 1969–1985; оцифрувала Mari Minamino, Кіото.
- **Адреси, відбитки й дати:** [`external_data/gretil_raw/manifest.json`](external_data/gretil_raw/manifest.json).
- **Умови, словами GRETIL:** «for reference purposes only»; права — як у вихідного файла. Дозволу на вільне поширення це не дає, тож ВОЛЬНОСТІ на ці тексти не поширюються.

### Текст дозволу MIT

Стосується творів, позначених вище як MIT, разом із названими там рядками прав.

```text
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## Правило для агентів

Додаючи будь-який сторонній файл у цей репозиторій — спершу допиши
блок у цей NOTICE (джерело, автори, умови), потім коміть дані.
Дані без запису тут = порушення provenance-контракту репозиторію.

## Межа дії ВОЛЬНОСТЕЙ

Кореневий [LICENSE](LICENSE) стосується авторської роботи. Академічні тексти, корпуси, словники, датасети та матеріали зовнішніх джерел зберігають власні ліцензії, attribution та notices. Не став `LicenseRef-VOLNOSTI` на сторонні дані лише тому, що вони лежать у цьому репозиторії.

Повна політика авторства та походження: [LICENSING-POLICY.md](https://github.com/juv4uk/pravda/blob/master/docs/LICENSING-POLICY.md).
