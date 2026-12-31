=====================================
Financial statements and e-beszámoló
=====================================

eYssen provides the statutory financial statements of the Hungarian Accounting Act (*Act C of 2000*,
*Számviteli törvény*) as interactive :doc:`dynamic reports <../../accounting/reporting/dynamic_reports>`, and exports them to the
electronic report format of the *e-beszámoló* portal (`.obr` file):

- the **balance sheet "A"** (*mérleg „A” változat*);
- the **profit and loss account, total cost method "A"** (*eredménykimutatás összköltség-eljárással,
  „A” változat*).

Both reports are defined with :doc:`rows and formulas
<../../accounting/reporting/financial_statement_definitions>`: every line, its account codes and
its totals can be checked and adjusted by the accountant, and the changes are kept when eYssen is
updated.

Tick :guilabel:`Annual Financial Statements` in the :guilabel:`Hungarian Invoicing` section of
:menuselection:`Accounting --> Configuration --> Settings` to switch the feature on. The dynamic reports are installed with it.

.. note::
   The :doc:`Hungarian year-end closing <year_closing>` is switched on together with the statements:
   the closing entries of a fiscal year are left out of the statements of that year by
   default, so the figures are the same before and after the closing.

.. _localizations/hungary/financial-statements/reports:

Open the statements
===================

Go to :menuselection:`Accounting --> Reporting --> Hungarian Financial Statements` and click
:guilabel:`Balance Sheet` or :guilabel:`Profit and Loss`. The reports are available to every user
with at least read access to accounting.

- The :guilabel:`Balance Sheet` shows the balances **at a date** (the end of the selected period).
  It opens on the current fiscal year.
- The :guilabel:`Profit and Loss` shows the movements of the selected **period**, by default the
  current fiscal year.
- The comparison with the previous fiscal year is switched on when a report is opened, and the
  comparison column is displayed **before** the current one, as on the official forms.

Each line shows the code of the official form (e.g., *A.I.1.* or *01.*) before its name. Lines
based on account codes can be unfolded to the accounts behind them, and a figure can be clicked to
open the journal items it comes from.

In addition to the usual :ref:`filters <accounting/dynamic-reports/filters>` (:guilabel:`Date
Range`, :guilabel:`Comparison`, :guilabel:`Journals`, :guilabel:`Show Draft Entries`,
:guilabel:`Hide Zero Lines`), the statements offer:

:guilabel:`With Closing Entries`
   Off by default: the year-end closing entries of the fiscal year of each column are left out.
   Switch it on to see the ledger as it is after the closing.

:guilabel:`Amounts In`
   :guilabel:`Currency Units` or :guilabel:`Thousands`. In thousands, every line is rounded and the
   totals are built from the rounded lines; where a main total (e.g., total assets, total equity
   and liabilities) would differ from its own rounded value, the lines with the largest rounding
   difference are adjusted by one unit, and an information message tells how many lines were
   adjusted.

:guilabel:`Corrections of Previous Years`
   Adds the column of the corrections of earlier years (*korábbi évek helyesbítései*), filled with
   the entries of the journals selected in the company's :guilabel:`Prior-year Correction Journals`
   field (see :ref:`accounting/reporting/statement-definitions/corrections`). In the profit and loss
   account, these entries are then left out of the current year column.

.. screenshot:: finance-fl-hungary-fs-balance-sheet
   :menu: Accounting ‣ Reporting ‣ Hungarian Financial Statements ‣ Balance Sheet
   :shows: The Hungarian balance sheet as a dynamic report: the previous year and current year columns, the lines "A. Fixed assets", "I. Intangible assets", "1. ..." with their form codes, one line unfolded to its accounts, and the filter bar with "With Closing Entries", "Amounts In" and "Corrections of Previous Years".
   :highlight: The form codes in front of the line names and the "Amounts In" filter (red frames).
   :data: Demo company "YourCompany HU", fiscal year 2026 compared with 2025, amounts in thousands.
   :module: l10n_hu_financial_statements, account_dynamic_reports
   :notes: English UI, light theme, 1440px width.

.. _localizations/hungary/financial-statements/checks:

Built-in checks
---------------

Warnings are displayed above the report lines when a check fails:

- :guilabel:`Assets equal equity and liabilities` (balance sheet) and :guilabel:`Profit after tax
  equals the balance of all profit and loss accounts` (profit and loss account). These controls
  **block the e-beszámoló export** when they fail.
- *Unclassified account*: an account with a balance that no line of the report covers (balance
  sheet accounts of classes 1-4 for the balance sheet, profit and loss accounts for the profit and
  loss account). The opening and closing balance sheet accounts (`491`, `492`) are ignored by the
  balance sheet check.
- In the profit and loss account, a warning is displayed when a class 5 account and the class 8
  account it is transferred to by the :ref:`year-end closing mapping
  <localizations/hungary/year-closing/step1>` fall on different lines of the report, because the
  figures would then move between lines with the closing.

.. _localizations/hungary/financial-statements/export:

Export to e-beszámoló
=====================

The :menuselection:`Accounting --> Reporting --> Hungarian Financial Statements --> e-Report Export
(OBR)` menu (accounting administrators only) creates the file to upload on the *e-beszámoló*
portal of the Ministry of Justice. Fill in:

- :guilabel:`Company`: the company of the statements. Its branches are included.
- :guilabel:`Balance Sheet Date` and :guilabel:`Period Start`: the report must cover a fiscal year:
  the balance sheet date must be the **last day** of a fiscal year and the start date must fall
  within the same fiscal year. By default, the previous fiscal year is proposed.
- :guilabel:`Variant`: :guilabel:`Annual Report (M_64 / Ek_77)` (*éves beszámoló*) or
  :guilabel:`Simplified Annual Report (M_63 / Ek_76)` (*egyszerűsített éves beszámoló*, the
  default). Both use the balance sheet "A" and the total cost method.
- :guilabel:`Tax Number`: in the `12345678-1-12` format, and :guilabel:`Company Registry Number`;
  both are taken from the company and can be corrected here.
- :guilabel:`Amount Unit`: :guilabel:`HUF` or :guilabel:`Thousand HUF` (the default).
- :guilabel:`Previous Year Column` (enabled by default) and :guilabel:`Corrections Column`: the
  columns to fill in on the forms.
- :guilabel:`Export Despite Failed Controls`: creates the file even if a blocking control fails.

Click :guilabel:`Export`. The two statements are computed without the closing entries of the year
and the generated file is checked against the official schema. The dialog then offers the `.obr`
file and, for checking, the same data as an `.xml` file; warnings of the reports (e.g., unclassified
accounts) are listed below them. Upload the `.obr` file on the *e-beszámoló* portal and add the
attachments (notes to the financial statements, business report, auditor's report, etc.) there:
they are not generated by eYssen.

.. important::
   Only the balance sheet and the profit and loss account are exported. Rows that have no line in
   the reports (e.g., *of which* rows or deferred tax rows) stay empty, and empty rows mean zero on
   the forms. Check the file on the portal before submitting it.

.. screenshot:: finance-fl-hungary-fs-obr-export
   :menu: Accounting ‣ Reporting ‣ Hungarian Financial Statements ‣ e-Report Export (OBR)
   :shows: The "e-Report Export (OBR)" dialog with "Company", "Balance Sheet Date", "Period Start", "Variant", "Tax Number", "Company Registry Number", "Amount Unit", "Previous Year Column", "Corrections Column", "Export Despite Failed Controls" and the "Export" button.
   :highlight: The "Variant" field (red frame).
   :data: Demo company "YourCompany HU", balance sheet date 12/31/2025, simplified annual report, thousand HUF.
   :module: l10n_hu_financial_statements
   :notes: English UI, light theme, crop to the dialog. Use a fictitious tax number.

.. _localizations/hungary/financial-statements/mapping:

Field mapping of the forms
--------------------------

The link between the report lines and the rows of the official forms is stored as data in
:menuselection:`Accounting --> Configuration --> e-Report Field Mapping` (accounting
administrators). Each mapping line has a :guilabel:`Form` (`M_64`, `Ek_77`, `M_63` or `Ek_76`), a
:guilabel:`Report Line`, the :guilabel:`Row Code` of the form (e.g., `Msor_b031` for the balance
sheet forms, `Eksor_e107` for the profit and loss forms) and the :guilabel:`Computed by the Portal`
option for the rows the portal computes itself. Several report lines can feed the same row: their
values are added. Archive a mapping line to leave its row empty.

.. seealso::
   - :doc:`year_closing`
   - :doc:`../../accounting/reporting/financial_statement_definitions`
