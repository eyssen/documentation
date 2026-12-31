=========
Workbooks
=========

The *Spreadsheet · Workbooks* app keeps your spreadsheets in the database. A workbook has an owner,
editors and readers. Several people can work in it at the same time, and earlier versions can be
restored.

.. seealso::
   :ref:`spreadsheets/which-app`

.. _workbooks/access:

Access rights
=============

The :guilabel:`Spreadsheets` category of the :ref:`access rights <access-rights/users>` offers:

- :guilabel:`Spreadsheet user`: creates workbooks, and opens the workbooks they own or that are
  shared with them;
- :guilabel:`Spreadsheet manager`: opens and manages every workbook of their companies, and edits
  and deletes the tags.

In a workbook:

- the **owner** can do everything;
- **editors** change the content;
- **readers** only read it.

Only the owner or a manager can change who has access, archive the workbook, share it outside the
company or make it a template. A workbook that belongs to a company is only available while that
company is active.

.. important::
   Live data in a workbook follows the access rights of the person who opens it. Two people can see
   different figures in the same workbook. A person who may not read the records sees no values.

Downloading, printing, sharing and inserting data also require the :guilabel:`Access to export
feature` right.

Create a workbook
=================

#. Go to :menuselection:`Spreadsheets --> Workbooks` and click :guilabel:`New`.
#. Enter a name and, if needed, the :guilabel:`Company` and the :guilabel:`Tags`.
#. In the :guilabel:`Sharing` tab, choose who else has access: under :guilabel:`Can edit`, people
   and groups that may change the content; under :guilabel:`Can view`, people and groups that may
   only read it.
#. Click :guilabel:`Open workbook`.

.. screenshot:: productivity-workbooks-form
   :menu: Spreadsheets ‣ Workbooks ‣ (open a workbook)
   :shows: The workbook form with the buttons Open workbook, Make a copy and Revoke public links, the fields Owner, Company, Template and Tags, and the Sharing tab with the groups Can edit and Can view.
   :highlight: The "Can edit" and "Can view" groups (red frame).
   :data: Workbook "Sales forecast", owner the demo user, one editor and one reader group.
   :notes: English UI, light theme, 1440px width.

In the list, the star marks a workbook as your favorite. The menu :guilabel:`Kedvencek`
("Favorites") lists your favorites.

Import a file
-------------

Go to :menuselection:`Spreadsheets --> Import XLSX, OSHEET.JSON or CSV`, upload the file and click
:guilabel:`Import`. For a CSV file, you can also set:

- :guilabel:`Elválasztójel` ("Separator"): detected automatically by default;
- :guilabel:`Karakterkódolás` ("Character encoding");
- :guilabel:`Kihagyandó kezdősorok` ("Rows to skip at the start").

.. note::
   A file can be 32 MB at most. A CSV file can hold 50,000 rows, 1,000 columns and 200,000 cells at
   most.

Templates
---------

Tick :guilabel:`Template` on a workbook to make it a template, or save the open workbook as one with
:guilabel:`Műveletek` ("Actions") and :guilabel:`Mentés sablonként` ("Save as template").

To start from a template, go to :menuselection:`Spreadsheets --> Templates` and click :guilabel:`Use
template`. A separate workbook opens and the template stays unchanged. A copy, from a template or
with :guilabel:`Make a copy`, does not take over the people the original was shared with.

Archive and restore
-------------------

Archive a workbook that is no longer needed. All its sharing links stop working. The menu
:guilabel:`Archivált munkafüzetek` ("Archived workbooks") lists the archived workbooks: they open
for reading and can be restored with :guilabel:`Visszaállítás` ("Restore").

Work in the editor
==================

The editor works like other spreadsheet programs. The buttons at the top open the side panels:

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - Panel
     - Use it to
   * - :guilabel:`Adatok` ("Data")
     - insert and change :doc:`lists, pivot tables and charts <data_sources>`
   * - :guilabel:`Elemzés` ("Analysis")
     - see statistics, frequent values and chart suggestions for the selected cells
   * - :guilabel:`Szűrők` ("Filters")
     - filter :ref:`all data sources together <workbooks/filters>`
   * - :guilabel:`Megjegyzések` ("Comments")
     - discuss a cell with colleagues
   * - :guilabel:`Verziók` ("Versions")
     - name, view and restore versions
   * - :guilabel:`Sablonok` ("Templates")
     - open a template
   * - :guilabel:`Műveletek` ("Actions")
     - copy, download, print, and use the tools of the workbook
   * - :guilabel:`Megosztás` ("Sharing")
     - :doc:`share with people outside <sharing>`; only for the owner and managers

.. screenshot:: productivity-workbooks-editor
   :menu: Spreadsheets ‣ Workbooks ‣ (open a workbook) ‣ Open workbook
   :shows: The workbook editor with a sheet that contains a list and a chart, the row of panel buttons at the top, the sync status, the avatars of two people, and the "Műveletek" panel open.
   :highlight: The row of panel buttons (red frame).
   :data: Workbook "Sales forecast" with a list of sales orders and a bar chart.
   :notes: English UI, light theme, 1440px width.

To rename the workbook, click its name at the top. To keep a panel open beside another one, click
its pin button. The :guilabel:`File` menu of the sheet also creates, copies, archives, and downloads
workbooks, and, on a phone, a bar at the bottom of the screen opens the menus and the panels.

Your changes are stored as you work, and the status at the top shows :guilabel:`Szinkronban` ("In
sync"). :guilabel:`Mentés` ("Save") also updates a document or a dashboard that is linked to the
workbook.

The badge :guilabel:`Eltérő formátum` ("Different format") means that the workbook uses other date,
time or number formats than your user language. Hover over it to compare them.

.. _workbooks/simultaneous:

Work at the same time
---------------------

Everyone who has the workbook open is shown at the top. Click a person to follow them to the place
where they work. Changes to different cells are merged. You can only undo your own changes.

If two people changed the same cell and the changes cannot be merged, a table compares the shared
value with yours. You can then:

- choose the values to keep and click :guilabel:`Egyesítés és mentés` ("Merge and save");
- keep your state in a separate workbook with :guilabel:`Helyi másolat mentése` ("Save local copy");
- drop your changes with :guilabel:`Közös verzió betöltése` ("Load shared version").

Comments
--------

Right-click a cell and choose :guilabel:`Beszélgetés a cellánál` ("Discussion at the cell"), write
your comment and click :guilabel:`Hozzászólás` ("Comment"). Colleagues can answer with
:guilabel:`Válasz` ("Reply") and close the discussion with :guilabel:`Lezárás` ("Close"). You can
mention internal users who have access to the workbook.

In the :guilabel:`Megjegyzések` ("Comments") panel, you can search the discussions by text, author,
sheet or cell, and list the open discussions, the closed ones, or all of them. To add attachments,
use :guilabel:`Belső üzenetek és mellékletek` ("Internal messages and attachments"), which opens a
chatter for the cell.

.. _workbooks/versions:

Versions
--------

In the :guilabel:`Verziók` ("Versions") panel, enter a name in :guilabel:`Verzió neve` ("Version
name") and click :guilabel:`Rögzítés` ("Record") to keep the current state. For each version:

- :guilabel:`Előnézet` ("Preview") opens it for reading;
- :guilabel:`Másolat` ("Copy") makes a separate workbook from it;
- :guilabel:`Átnevezés` ("Rename") gives it a name;
- :guilabel:`Visszaállítás` ("Restore") makes it the current state. Only the owner and managers can
  restore. The state before the restore is kept as a version.

The :guilabel:`Idővonal` ("Timeline") lists the individual changes, with the same options.

.. note::
   The app also saves versions by itself while you work, and keeps the last 12 of them. Name a
   version to keep it. A preview shows the layout of the past but the live data of today.

Download and print
==================

In the :guilabel:`Műveletek` ("Actions") panel:

- :guilabel:`XLSX letöltése` ("Download XLSX") downloads an Excel file. The other XLSX buttons
  choose how the charts are written: as a simple view, as editable charts, or as modern charts;
- :guilabel:`Nyomtatási előnézet – lap vagy kijelölés` ("Print preview – sheet or selection") and
  :guilabel:`Nyomtatási előnézet – munkafüzet` ("Print preview – workbook") show the pages. Choose
  the paper size, the orientation, the scaling and the gridlines there, then print. Hidden sheets,
  rows and columns, and filtered rows are left out;
- :guilabel:`Kijelölés másolása képként` ("Copy selection as image") copies the selected cells as a
  picture, if the browser allows it;
- :guilabel:`Másolat rögzített Odoo-adatokkal` ("Copy with frozen Odoo data") makes a workbook
  without live data. Everyone who can read the copy sees the values that you saw.

To put values back into an existing Excel file, select the cells and use :guilabel:`Kijelölt értékek
átvitele eredeti XLSX-be` ("Transfer selected values to the original XLSX"). The values go to the
same addresses on the sheet of the same name. Formulas and protected sheets are never overwritten.

Tools for a sheet
=================

The :guilabel:`Műveletek` ("Actions") panel also contains:

- :guilabel:`Lap zárolása` ("Lock sheet"): prevents accidental changes. Every editor can unlock the
  sheet, so it is not an access restriction;
- :guilabel:`Kézi számítás (F9)` ("Manual calculation"): recalculates only when you press
  :kbd:`F9`, which helps in large sheets;
- :guilabel:`Sötét nézet` ("Dark view") and :guilabel:`Munkalap háttere` ("Sheet background");
- :guilabel:`Cellaszabályok és szövegirány` ("Cell rules and text direction"): colors or validates
  unique, duplicate, highest and lowest values, makes a colored drop-down list, and rotates the text
  of the selected cells;
- :guilabel:`Elnevezett tartományok` ("Named ranges"): see :ref:`workbooks/named-ranges`.

The :guilabel:`Elemzés` ("Analysis") panel also checks the formulas:

- :guilabel:`Képleteltérések a teljes munkalapon` ("Formula differences on the whole sheet") lists
  the cells that differ from the two equal formulas around them. Click a line to go to the cell;
- :guilabel:`Újraszámítás és mérés` ("Recalculate and measure"), under :guilabel:`Számítási
  teljesítmény` ("Calculation performance"), shows which cells and functions take the most time.

To find a text in hidden rows, columns and sheets too, press :kbd:`Ctrl` + :kbd:`F`, and tick
:guilabel:`Rejtett találatok is` ("Hidden results too").
