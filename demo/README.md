# Demo data and screenshots

Every picture in the documentation is taken from a local throw-away database that is rebuilt from
the files in this folder. The same data and the same steps are used for all four languages, so a
picture can be redone at any time and only the pictures that really look different change.

| File | What it holds |
| --- | --- |
| `world.yml` | The fixed part: our company, the user, customers and products, with names, addresses, currency and prices per language. |
| `story/<story>.yml` | One topic: the steps in the order in which they happen, pictures included. |
| `build.py`, `lib/` | Plays a story and takes the pictures. |
| `lib/mark.py` | How a mark on a picture looks: colour, frame, numbers. |
| `run.sh` | Local settings (paths, database access) and the entry point. |

## Usage

    demo/run.sh base sales_quotations hu           # once per language, and again after an Odoo change
    demo/run.sh sales_quotations hu                # rebuild one language, take all its pictures
    demo/run.sh sales_quotations hu --only id,id   # only these pictures
    demo/run.sh sales_quotations hu --check        # compare only, write nothing
    demo/run.sh sales_quotations hu --keep         # keep the database for a look around
    demo/run.sh sales_quotations hu --reuse --only id   # retake pictures in the kept database, without rebuilding it
    demo/run.sh marks                              # redraw the marks of all pictures, takes no new ones

Languages: `en` (US company, USD), `hu`, `es`, `ro`. The result of a picture is `new`, `changed`,
`same` or `FAILED`. Run the languages one after the other, a run takes about two minutes.

Pictures are stored as `content/screenshots/<first word of the id>/<id>.webp` for English and
`<id>.<lang>.webp` for the others. The id is the one in the `.. screenshot::` directive.

## Steps

| Step | Meaning |
| --- | --- |
| `sequence` | Set the next number of a document sequence. |
| `settings` | Switch settings on, by technical name. |
| `record`, `write` | Create or change a record. `key` names it for later steps, `then` calls methods, `at` is the day relative to the story date. |
| `order` | Short form for a quotation. |
| `ui` | Clicks and typing without a picture. |
| `paper` | A picture of pages of a printed report. |
| `shot` | A picture: what to open (`open`, `record`, `portal`, `path`), what to do first (`do`), what to mark (`highlight`, plus `numbered: true` when the marks are steps that the text goes through in this order), what to cut out (`crop`). The first picture of a documentation page always shows the whole window. |

Values: `"@key"` is a record made earlier, `"@xml:module.name"` a record of Odoo,
`{en: .., hu: .., es: .., ro: ..}` a text per language, `{day: 3}` a date, `{amount: {USD: ..}}` a price
per currency,
`{pdf: ..}` a drawn PDF file, `{search: [model, domain]}` and `{field: [key, name]}` an existing record or value.

A failed picture leaves what the page looked like in `~/.cache/eyssen-docs-demo/failed`. The demo process and its
browser cannot reach anything outside this computer.

Rules:

- The clock is frozen at `story_date`. Never use the real date or random values.
- Select elements by technical field name, never by a visible text, so that one step fits all languages.
- A new feature gets new steps at the place where it belongs. Do not change earlier steps without need:
  later pictures build on them.
- Names, addresses and tax numbers are invented. Use `.example` for e-mail and web addresses.
