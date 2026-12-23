===============
Spreadsheet Oca
===============

.. important::
   This page describes the *Spreadsheet Oca* app. If your :guilabel:`Spreadsheets` app has a
   :guilabel:`Workbooks` menu, you use the *Spreadsheet · Workbooks* app instead: see
   :doc:`workbooks`. The two apps cannot be used in the same database.

The *Spreadsheet Oca* app lets users create and edit spreadsheets inside the database, with the
usual functions (``SUM``, ``AVERAGE``...), formatting, charts and filters, and fill them with live
data from the other apps. A spreadsheet is stored as a record: it has an owner, contributors,
readers, tags and a chatter, and it can be downloaded as an Excel file.

.. note::
   The app is not the same as the :doc:`Dashboards <../dashboards>` app. Dashboards shows prepared
   reports that are only consulted; Spreadsheets is for sheets that users build and edit
   themselves.

Access rights
=============

The :guilabel:`Spreadsheet` category of the :ref:`access rights <access-rights/users>` offers:

- :guilabel:`User`: sees the :guilabel:`Spreadsheets` app, creates spreadsheets and works on those
  they own, on those where they are a contributor and on those they may read;
- :guilabel:`Manager`: sees and edits all spreadsheets, and manages the tags.

On a spreadsheet, the person or group has one of three levels:

- the **owner** (by default the user who created it) can read, edit and delete it;
- **contributors** can read and edit it, but cannot create or delete spreadsheets;
- **readers** can only read it.

If a company is set on a spreadsheet, it is only available when that company is among the active
companies of the user.

Create a spreadsheet
====================

Go to :menuselection:`Spreadsheets`, click :guilabel:`New`, enter a name (for example *Sales KPI*)
and click :guilabel:`Edit` to open the editor. The list shows :guilabel:`My Sheets` by default; the
:guilabel:`Archived` filter shows the archived ones. The app opens as kanban cards, and the list
view is also available.

To start from an existing Excel file, click :guilabel:`Upload` in the list view and select one or
several ``.xlsx`` files: each file becomes a spreadsheet. A single file opens directly in the
editor.

.. screenshot:: productivity-spreadsheets-form
   :menu: Spreadsheets
   :shows: A spreadsheet form with the name, the Edit button, the groups Ownership (Owner, Company), Context (Tags), Write Access (Contributors, Contributors Groups) and Read Access (Readers, Readers Groups), and the chatter.
   :highlight: The "Write Access" and "Read Access" groups (red frame).
   :data: Spreadsheet "Sales KPI", owner the demo user, one contributor group and one reader.
   :notes: English UI, light theme, 1440px width.

On the form, fill in:

- :guilabel:`Ownership`: the :guilabel:`Owner` and, optionally, the :guilabel:`Company`;
- :guilabel:`Context`: the :guilabel:`Tags` used to filter the spreadsheets;
- :guilabel:`Write Access`: the :guilabel:`Contributors` and the :guilabel:`Contributors Groups`
  that may edit the spreadsheet;
- :guilabel:`Read Access`: the :guilabel:`Readers` and the :guilabel:`Readers Groups` that may only
  read it.

The tags are created in :menuselection:`Spreadsheets --> Configuration --> Spreadsheets Tags` (users
only read them; managers create them).

Work in the editor
==================

The editor opens full screen and works like other web spreadsheet editors. Besides the usual
:guilabel:`Insert`, :guilabel:`Format` and :guilabel:`Data` menus, the :guilabel:`File` menu offers:

- :guilabel:`Save`: stores the spreadsheet in the database;
- :guilabel:`Download XLSX`: downloads the spreadsheet as an Excel file;
- :guilabel:`Settings`: opens the settings panel of the spreadsheet;
- :guilabel:`Filters`: opens the filters panel, to add and edit filters (:guilabel:`Add date`,
  :guilabel:`Add relation`, :guilabel:`Add text`). A date filter works by :guilabel:`Month /
  Quarter`, :guilabel:`Relative Period` or :guilabel:`From / To`. A filter is applied to the data
  that comes from the database.

When the accounting is installed, the accounting functions ``ODOO.CREDIT``, ``ODOO.DEBIT``,
``ODOO.BALANCE``, ``ODOO.FISCALYEAR.START``, ``ODOO.FISCALYEAR.END`` and ``ODOO.ACCOUNT.GROUP`` are
available in the cells to read the balances of the accounts of a period.

.. screenshot:: productivity-spreadsheets-editor
   :menu: Spreadsheets ‣ Sales KPI ‣ Edit
   :shows: The spreadsheet editor with a sheet containing an inserted list and a chart, the File menu open with Save, Download XLSX, Settings and Filters.
   :highlight: The "File" menu (red frame).
   :data: Spreadsheet "Sales KPI" with a list of sales orders.
   :notes: English UI, light theme, 1440px width.

Add data from the database
==========================

Any list, pivot or graph view of the database can be sent to a spreadsheet. Click the
:icon:`fa-table` :guilabel:`Add to spreadsheet` button of the view (in the list view next to the
:guilabel:`New` button; in the pivot view next to the download button; in the graph view next to
the chart type buttons). The button is not available when the view shows no data, in a list on a
small screen, and in a pivot view that has no measure, that uses the same field in rows and columns
or that compares periods.

.. screenshot:: productivity-spreadsheets-add-to-spreadsheet
   :menu: Sales ‣ Orders ‣ Orders (pivot view)
   :shows: A pivot view with the Add to spreadsheet button highlighted next to the download button.
   :highlight: The "Add to spreadsheet" button (red frame).
   :data: Sales orders grouped by month, measure Untaxed Total.
   :notes: English UI, light theme, 1440px width, crop to the control panel.

A window asks what to do:

:guilabel:`Mode`
   :guilabel:`Create spreadsheet` creates a new spreadsheet with the data, :guilabel:`Add to
   spreadsheet` adds it to an existing one.

:guilabel:`Name`
   The name of the new spreadsheet (only for :guilabel:`Create spreadsheet`).

:guilabel:`Spreadsheet`
   The spreadsheet to add the data to (only for :guilabel:`Add to spreadsheet`). Only the
   spreadsheets you own or contribute to are offered.

:guilabel:`Datasource Name`
   The name of the inserted list, pivot or chart in the spreadsheet.

:guilabel:`Dynamic Rows` and :guilabel:`Number of Rows`
   For a pivot, makes the table follow the filters of the spreadsheet, with the given number of
   rows. In a list the number of rows is always set.

Click :guilabel:`OK`: the spreadsheet opens with the data inserted. The data are live: the editor
shows when each list or pivot was last updated, :guilabel:`Refresh all data` reloads all of them,
and a list or a pivot can be deleted from the side panel. A chart can be linked to an eYssen menu
with the :guilabel:`Link to Odoo menu` option, so that a click on it opens the matching screen.
