=========================
Accounting working papers
=========================

A working paper is a workbook that belongs to one accounting report or declaration and one period.
Use it to document how the figures of a closing were checked.

*Spreadsheet · Workbook Accounting* is installed automatically when *Spreadsheet · Workbooks* and
the accounting functions for spreadsheets are installed.

Open a working paper
====================

#. Go to :menuselection:`Accounting --> Reporting --> Időszaki munkapapír` ("Working paper of a
   period").
#. In :guilabel:`Bevallás vagy egyéb kimutatás` ("Declaration or other report"), choose a
   declaration, or in :guilabel:`Report`, choose an accounting report.
#. Set the first and the last day in :guilabel:`Kezdőnap` ("Start date") and :guilabel:`Zárónap`
   ("End date").
#. Click :guilabel:`Időszak megnyitása vagy létrehozása` ("Open or create period").

There is one working paper per company, report and period. If it already exists, it opens; otherwise
it is created. :guilabel:`Összes időszak` ("All periods") lists the papers of the same report.

:menuselection:`Accounting --> Reporting --> Munkapapírok` ("Working papers") lists all working
papers you can read. It is only shown to users who can read or manage the accounting.

If your country's declarations support it, the form of a declaration also shows its working paper.
An archived declaration cannot get another one.

.. screenshot:: productivity-workbooks-working-paper
   :menu: Accounting ‣ Reporting ‣ Időszaki munkapapír
   :shows: The window for opening the working paper of a period, with the report, the start date, the end date and the buttons for opening the period and listing all periods.
   :highlight: The button "Időszak megnyitása vagy létrehozása" (red frame).
   :data: Balance sheet, 1 to 30 November 2026.
   :notes: English UI, light theme, 1440px width.

The Munkapapír tab
==================

The form of a working paper has a :guilabel:`Munkapapír` ("Working paper") tab with the report or
declaration, the period, and :guilabel:`Kapcsolat állapota` ("State of the link"), which shows for
example that the paper belongs to an earlier period or that its source was archived.
:guilabel:`Beszámoló vagy bevallás megnyitása` ("Open report or declaration") opens the source.

Use a template
==============

Make a workbook a :guilabel:`Template`, then set what it is for in the :guilabel:`Munkapapír`
("Working paper") tab: a type in :guilabel:`Munkapapírsablon típusa` ("Type of working paper
template"), or one report or declaration. New working papers start from the matching template. A
template for the exact report is preferred to one for its type.

Balances by account tag
=======================

``ODOO.BALANCE.TAG`` adds up the balances of all accounts with a tag, for example
``=ODOO.BALANCE.TAG("Revenue",2026)``. Without a period, the current year is used. Separate several
tags with commas.

The tag name must be unique. Otherwise, use its ID. Right-click the cell and choose :guilabel:`See
records` to open the journal items behind the balance.

.. seealso::
   - :doc:`filters_formulas`
   - :doc:`/applications/finance/accounting/reporting`
