==========
PDF engine
==========

The PDF reports (invoices, quotations, delivery slips, etc.) are produced from the report templates
by a *PDF engine*. eYssen ERP offers two:

- :guilabel:`Wkhtmltopdf`: the engine used so far. It stays the default, so that nothing changes in
  your printed documents as long as you do not choose otherwise;
- :guilabel:`Paper Muncher`: a newer engine, which comes with the next major version of Odoo. The
  report templates stay as they are.

The engine can be chosen for the whole database, and for each report separately, so that a report
can be tried on Paper Muncher before the others.

.. note::
   Paper Muncher is installed together with the general settings of a new database. It needs a
   program, :guilabel:`paper-muncher` (version 0.6 or later), and a Python library to be installed on
   the server: ask your system administrator or your hosting provider if the engine is not
   available.

Choose the engine for all reports
=================================

Go to :menuselection:`Settings --> General Settings`, and scroll down to the :guilabel:`Paper
Muncher` block, below :guilabel:`Integrations`. Select the :guilabel:`Default PDF engine`:
:guilabel:`Wkhtmltopdf` or :guilabel:`Paper Muncher`. This engine is used by the reports that do not
have an engine of their own.

.. screenshot:: general-pdf-engine-settings
   :menu: Settings ‣ General Settings ‣ Paper Muncher
   :shows: The "Paper Muncher" block of the general settings, with the "Default PDF engine" selection set to Wkhtmltopdf.
   :highlight: The "Default PDF engine" setting (red frame).
   :module: base_report_paper_muncher
   :notes: English UI, light theme, 1440px width, crop to the block.

Choose the engine of one report
===============================

With the :ref:`developer mode <developer-mode>` activated, go to :menuselection:`Settings -->
Technical --> Actions --> Reports`, open a PDF report, and set the :guilabel:`PDF Engine` field,
next to the report type. Leave it empty to follow the default engine of the database.

Printing then uses the selected engine, with the paper format of the report. If the report has no
paper format, set one first: Paper Muncher refuses to print without it.

When you print several records in one PDF (for example several invoices selected in a list), each
record has its own header and footer if the :guilabel:`paper-muncher` program is version 0.10 or
later. With an older version, all the records share one header and one footer, so the footer of
every record can be printed on every page. Ask your system administrator to update the program in
that case.

.. tip::
   If a document looks wrong with Paper Muncher, set the :guilabel:`PDF Engine` of that report back
   to :guilabel:`Wkhtmltopdf`, or empty it when the default is :guilabel:`Wkhtmltopdf`.

Errors
======

When the engine cannot produce the PDF, a message explains why: the engine is not available on the
server (install the program and the library, or switch the report back to :guilabel:`Wkhtmltopdf`),
no paper format is configured, the engine timed out, failed, or did not return a PDF.
