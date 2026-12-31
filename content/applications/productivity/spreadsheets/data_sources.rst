========================
Lists, pivots and charts
========================

A workbook can show live lists, pivot tables and charts from the other apps. Each of them is a
**data source**: it remembers what to read, and reads it again when the workbook is opened or
refreshed.

You need the :guilabel:`Spreadsheet user` level and the :guilabel:`Access to export feature` right
to insert data.

.. _workbooks/insert-view:

Insert from another app
=======================

#. Open a list, kanban, calendar, pivot or graph view and set the filters and groups you need.
#. Click the :icon:`fa-table` :guilabel:`Insert in workbook` button. In lists, kanban and
   calendar views, it is not shown on small screens.
#. In the window :guilabel:`Munkafüzet kiválasztása` ("Choose a workbook"), pick a workbook, or
   :guilabel:`Új munkafüzet` ("New workbook").
#. Click :guilabel:`Beszúrás` ("Insert").

What the list contains depends on the selection:

- without selected records, the list follows the search: new matching records appear after a
  refresh;
- with selected records, the list always shows exactly those records.

.. screenshot:: productivity-workbooks-insert
   :menu: Sales ‣ Orders ‣ Orders
   :shows: The window for choosing a workbook, opened from the sales order list, with the search field, the workbook tiles, the tile for a new workbook and the insert button.
   :highlight: The tile "Új munkafüzet" and the button "Beszúrás" (red frames).
   :data: Three workbooks, among them "Sales forecast".
   :notes: English UI, light theme, 1440px width.

Insert from the workbook
========================

#. Click the target cell and open the :guilabel:`Adatok` ("Data") panel.
#. Click :guilabel:`+ Lista` ("List"), :guilabel:`+ Kimutatás` ("Pivot table") or
   :guilabel:`+ Diagram` ("Chart").
#. Choose the type of record in :guilabel:`Válassz modellt` ("Choose a model") and give the source a
   name.
#. Set the content as described below and insert it.

Lists
-----

Choose the columns and their order. In :guilabel:`Rendezés` ("Sorting"), a minus sign before a field
sorts it in descending order. :guilabel:`Sorhatár` ("Row limit") limits the number of rows.

:guilabel:`+ Számított oszlop` ("Calculated column") adds a column with a formula. Write `{n}` for
the current row, for example `=B{n}*C{n}`. A list can have 20 calculated columns at most.

Pivot tables
------------

Choose the fields for :guilabel:`Sorok` ("Rows"), :guilabel:`Oszlopok` ("Columns") and
:guilabel:`Mutatók` ("Measures"), and drag them to change their order. A measure can show the value,
or its percentage of the total, the row or the column. :guilabel:`+ Számított mutató` ("Calculated
measure") adds a measure computed from the others.

With :guilabel:`Dinamikus méret` ("Dynamic size"), the table grows and shrinks with the data.

To group values under a common name, for example several cities into one region, open
:guilabel:`Kimutatás értékeinek csoportosítása` ("Group the values of the pivot table"), choose the
field, and click :guilabel:`+ Új csoport` ("New group"). The records do not change.

Under :guilabel:`Kimutatás sorcsoportjai és stílusa · oszlopcsoportok` ("Row groups and style of the
pivot table · column groups"), you can collapse and expand groups, choose the colors, and place each
row level in its own column. :guilabel:`Szűrőgomb a kimutatáson` ("Filter button on the pivot
table") adds a button to the top-left cell of the table. Click :guilabel:`Stílus alkalmazása`
("Apply style") to save the changes.

.. note::
   For dates, :guilabel:`Hónap` ("Month") keeps the years apart, while :guilabel:`Év hónapja`
   ("Month of year") adds up the same month of all years.

Charts
------

Choose a bar, line or pie chart, then a variant. The variants include combined charts, waterfall,
scatter, funnel, treemap, country map and radar.

You can also draw a chart from cells: select the cells, then use :guilabel:`Diagram kijelölésből`
("Chart from selection") in the :guilabel:`Műveletek` ("Actions") panel.

The options of a chart are under :guilabel:`Lapozható diagramok és adatkapcsolatok` ("Charts with
pages and data links") in the same panel: several charts and tables as pages of one frame, an
explanation, a link, moving averages, colors, and a slider to choose the visible range.

.. note::
   A list can hold 50,000 rows at most, and a source 128 columns. A list inserted from a view is
   limited to 10,000 rows until you raise its row limit.

Work with a data source
=======================

Select a source in the :guilabel:`Adatok` ("Data") panel to change it. Click:

- :guilabel:`Összes frissítése` ("Refresh all") to read all data again;
- :guilabel:`Forrásnézet` ("Source view") to open the records in their app;
- :guilabel:`Újra beszúrás` ("Insert again") to place the source on another sheet after you changed
  its layout;
- :guilabel:`Másolás szűrőkkel` ("Copy with filters"), then :guilabel:`Adatforrás beillesztése
  szűrőkkel` ("Paste data source with filters") in another workbook of the same company within an
  hour.

:guilabel:`Nem használt adatforrások` ("Unused data sources") lists the sources that no cell uses.
Tick the ones to delete, and click :guilabel:`Kijelöltek eltávolítása` ("Remove selected").

.. caution::
   Everyone who can open the workbook can read the settings of a data source, including
   :guilabel:`Lekérdezési környezet` ("Query context"). Do not enter confidential data there.

.. _workbooks/write-back:

Write a value back to a record
==============================

A cell can update a field of a record, but only a field that an administrator approved. Write-back
is therefore not available until at least one field is approved.

An administrator with access to the :guilabel:`Settings` goes to :menuselection:`Spreadsheets -->
Approved write-back fields`, clicks :guilabel:`New` and sets the :guilabel:`Name`, the
:guilabel:`Field`, the :guilabel:`Company` and the :guilabel:`Group` that may use it.

To write a value:

#. Select the cell and open :guilabel:`Műveletek` ("Actions").
#. Under :guilabel:`Visszaírás` ("Write back"), choose the approved field and enter the ID of the
   record.
#. Click :guilabel:`Előnézet` ("Preview") and compare the old and the new value.
#. Click :guilabel:`Megerősítés` ("Confirm").

You need the right to change the record itself. The preview is valid for five minutes, and you need
another one if the record or the workbook changes in the meantime. The change is logged in the
chatter.

.. seealso::
   :doc:`filters_formulas`
