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
    demo/run_many.py --langs hu,es,ro --jobs 4     # many stories at the same time (--stories a,b, --skip a,b)
    demo/areas.py                                  # carry the places of the fields over to the interactive pictures

`run_many.py` builds the base databases as well and drops every database afterwards. The result of each run is kept in
the folder given with `--log`; a run that finished without an error leaves a `.done` file there and is not repeated,
so the same command picks up the failed ones. Delete the `.done` file to repeat a run.

`areas.py` is run after new pictures were taken. It writes the places of the fields into
`extensions/odoo_theme/image_regions`, where the picture viewer reads them. Texts written by hand stay as they are.

The browser reaches no address on the internet, except the map tiles of OpenStreetMap (`maps.yml`). They are kept in
`$DEMO_DATA/tiles`, so a map is rebuilt identically. Leaflet itself is read from the folder in `DEMO_LEAFLET`.

Languages: `en` (US company, USD), `hu`, `es`, `ro`. The result of a picture is `new`, `changed`,
`same` or `FAILED`. Run the languages one after the other, a run takes two to ten minutes. At most five runs at the
same time: every database takes a share of the shared memory of the local PostgreSQL server (64 MB in Docker), and
it restarts when that is full. Drop `docdemo_*` databases that are not needed any more.

The schematic pictures (timelines, flows, tables) need no database: `demo/run.sh diagrams [id ...]` draws them from
`demo/diagrams.yml`, which holds their texts in every language.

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
| `paper` | A picture of pages of a printed report: of a `record`, several `records`, or a label layout (`wizard`). With `attachment` the newest PDF on a record; `highlight_box` marks a part of the page in percent. |
| `land` | A company in another country (`country: it`) with its currency and chart of accounts; everything after it happens there. |
| `letter` | A picture of an e-mail as the recipient gets it, of a template or of a text (`text`, `values`, `head`). Nothing is sent. |
| `label` | A picture of a ZPL label of a `record`, drawn by `demo/lib/zpl.py`; `replace` changes its code, `height` its size. |
| `access_point` | A registration at an e-invoicing network that exists only in this database (`type`, `identification`). |
| `shot` | A picture: what to open (`open`, `record`, `portal`, `path`), what to do first (`do`), what to mark (`highlight`, plus `numbered: true` when the marks are steps that the text goes through in this order), what to cut out (`crop`). The first picture of a documentation page always shows the whole window. |

The other short forms (`lead`, `purchase`, `stock`, `deliver`, `invoice`, `move`, `make`, `till`, `attendance`,
`mailing`, `respond`, …) are described where they are written: `step_<name>` in `build.py`.
`record`, `write` and `find` take `sudo: true` where the user may not do it; `find` names a record that the
program made itself, `delete` and `settings` do what they say.

Story-wide keys: `base` (stories with the same base share a prepared database, so run them one after the
other), `modules`, `extensions: [vector]` (the AI modules need it; `run.sh base` enables it in that database), `app` (the menu shown at the top), `later: N` (the clock stands N hours later),
`country: hu` (a page about one country: that company, currency and chart of accounts in every language, only the
language of the screens differs).

Options of a picture:

| Option | Meaning |
| --- | --- |
| `view`, `context`, `domain`, `filter`, `tab`, `setting` | Which view, default filters, records, notebook page or settings box. |
| `do` | `click`, `maybe` (click if it is there), `hover` (as the last step the mouse stays there, for a tooltip), `fill`, `type`, `select`, `upload`, `inside` (in a frame), `go`, `key`, `hold` (a key that stays pressed for the picture), `pause`, `wait`. |
| `answers` | `{model/method or /address: result}`: these questions of the page to the server are answered in the browser, for screens that would call an outside service (`website_catalog.yml`). |
| `mark`, `highlight`, `numbered` | What to frame. |
| `crop`, `pad`, `width`, `height` | `form`, `list`, `kanban`, `modal`, `buttons`, `tab`, `header`, or selectors. |
| `guest`, `portal`, `website`, `debug` | Seen without login, by a customer, on the website, in developer mode. |
| `meanwhile` | A method (`key`, `method`, `args`) that runs `after` some seconds while the page is open: a notification, a message. |
| `hide` | Parts that must not be seen. |

Selectors: `%field` is the widget of a field, `@xml:…` an id, `@name:module.action` the translated name of an
action, `@key.field` a value of our own record; `first:`, `last:` and `in:` (inside the website editor) go in front.

Values: `"@key"` is a record made earlier, `"@xml:module.name"` a record of Odoo,
`{en: .., hu: .., es: .., ro: ..}` a text per language, `{day: 3}` a date, `{amount: {USD: ..}}` a price
per currency,
`{pdf: ..}` a drawn PDF file, `{search: [model, domain]}` and `{field: [key, name]}` an existing record or value,
`{round: 95}` a round price in every currency, `{money: [desk, 1, chair, 4]}` what these cost with tax, `{day: 3, hour: "9:05"}` a time, `{raw: ..}` a list or dict as it is,
`{replace: [..]}` lines instead of the present ones, `{image: chair}` a drawn picture, `{join: [..]}` texts put together,
`{csv: ..}` and `{xlsx: ..}` a file, `{data: {csv: ..}}` its content for a file field. Quote every text that holds a comma, a colon or a question mark.

A failed picture leaves what the page looked like in `~/.cache/eyssen-docs-demo/failed`. The demo process and its
browser cannot reach anything outside this computer.

Rules:

- The clock is frozen at `story_date`. Never use the real date or random values.
- Select elements by technical field name, never by a visible text, so that one step fits all languages.
- A new feature gets new steps at the place where it belongs. Do not change earlier steps without need:
  later pictures build on them.
- Names, addresses and tax numbers are invented. Use `.example` for e-mail and web addresses.
