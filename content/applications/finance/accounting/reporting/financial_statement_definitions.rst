=========================================
Financial statements: rows and formulas
=========================================

Statutory financial statements, such as the :doc:`Hungarian balance sheet and profit and loss
account <../../fiscal_localizations/hungary/financial_statements>`, are defined as a tree of
**lines** (rows) whose values come from **formulas**. They are displayed as :doc:`dynamic reports
<dynamic_reports>`, with folding, drill-down to the journal items, comparison columns and XLSX/PDF
export.

The lines and formulas are data: accountants can check them and adapt them to the chart of
accounts of the company, and their changes are kept when the module that ships the report is
updated.

.. note::
   Accounting administrators can edit the lines, formulas and controls of financial statements
   only; the other dynamic reports can be changed by system administrators.

.. _accounting/reporting/statement-definitions/lines:

Lines
=====

Go to :menuselection:`Accounting --> Configuration --> Financial Statement Lines` (accounting
administrators). The lines are grouped by report. A line has:

- :guilabel:`Report` and :guilabel:`Parent Line`: the place of the line in the tree;
- :guilabel:`Displayed Code`: the code printed before the name, e.g., `A.I.1.` or `01.`;
- :guilabel:`Name`;
- :guilabel:`Code`: the technical code of the line, unique within the report, used to refer to it
  in formulas, controls and other reports;
- :guilabel:`Sequence`: the order of the line among its siblings;
- :guilabel:`Aggregation`:

  - :guilabel:`Expressions`: the value comes from the formula(s) of the line;
  - :guilabel:`Sum of Children`: the signed sum of the child lines;
  - :guilabel:`No Value`: a heading without amount.

- :guilabel:`Group By`: `account_id` allows unfolding the line to its accounts; :guilabel:`Foldable`
  and :guilabel:`Hide If Zero` control the display;
- :guilabel:`Hidden`: a technical line (e.g., used by a control) that is computed but neither
  displayed nor exported;
- :guilabel:`Rounding Anchor`: when the report is displayed in thousands, this total is made equal
  to its own rounded value by adjusting the lines below it by one unit;
- :guilabel:`Renamed`: set automatically when a user changes the name; a renamed line keeps its name
  when the module is updated.

Lines delivered with a module cannot be deleted (*Shipped report definitions cannot be deleted.
Archive the line instead.*): archive them instead.

.. _accounting/reporting/statement-definitions/formulas:

Formulas
========

The formulas (expressions) of the lines are listed in :menuselection:`Accounting --> Configuration
--> Financial Statement Formulas` and in the form of each line. An expression has a
:guilabel:`Report Line`, a :guilabel:`Label` (`balance` by default), an :guilabel:`Engine`, a
:guilabel:`Formula`, a :guilabel:`Date Scope` and a :guilabel:`Figure Type`. An invalid formula
cannot be saved: the error message names the line.

Engines
-------

:guilabel:`Account Codes`
   Signed account selectors, separated by `+` or `-`:

   - `411` — the accounts whose code starts with `411`;
   - ``12\(127,128)`` — the accounts starting with `12`, except those starting with `127` or `128`;
   - `371..375` — a range of account code prefixes of the same length;
   - `$default_cash_difference_income_account_id` — an account field of the company;
   - `@type(equity_unaffected)` — accounts of one or more account types;
   - `@pl` — all profit and loss accounts;
   - a `D` or `C` suffix (e.g., `311D`) keeps only the accounts with a debit or a credit balance.

   For example, `-46 - 471 - 472` takes the opposite of the balance of the accounts starting with
   `46`, `471` and `472`. Every term must be separated by a sign: `-911 913` is refused. When two
   prefixes of the same formula overlap (e.g., `31 + 311`), a warning below the formula tells that
   the same account is counted twice.

:guilabel:`Aggregation`
   Arithmetic over the codes of other lines of the report, with `+`, `-`, `*`, `/` and numbers, e.g.,
   `hu_pl_VIII - hu_pl_IX`. A division by zero gives 0 and displays a warning.

:guilabel:`Other Report Line`
   A line of another report, written `report_code:line_code` (optionally preceded by `-`).

:guilabel:`Domain` and :guilabel:`Custom Python`
   An ORM domain on the journal items, or a calculation registered by a module, for technical use.

Date scopes
-----------

:guilabel:`Report Default`
   :guilabel:`Cumulative (from the beginning)` on reports *at a date* (balance sheet),
   :guilabel:`Period` on reports over a period (profit and loss).

:guilabel:`Period`
   The movements between the start and the end date of the column.

:guilabel:`Cumulative (from the beginning)`
   The balance at the end date.

:guilabel:`Fiscal Year to Date`
   The movements from the start of the fiscal year to the end date.

:guilabel:`Before the Fiscal Year`
   The balance before the start of the fiscal year (e.g., an opening balance).

.. _accounting/reporting/statement-definitions/customized:

Customized formulas
-------------------

When a user changes the formula or the date scope of an expression, the expression is marked as
:guilabel:`Customized`, and the value delivered with the module is kept in :guilabel:`Factory
Formula` and :guilabel:`Factory Date Scope`. Module updates keep the customized values. If an update
brings a different factory value, the expression is flagged with :guilabel:`Factory Value Differs`.
Click :guilabel:`Reset to Factory Value` to go back to the formula and date scope of the module. The
changes of the engine and the formula are recorded in the chatter of the expression.

.. screenshot:: accounting-statement-definitions-expression
   :menu: Accounting ‣ Configuration ‣ Financial Statement Formulas ‣ (expression)
   :shows: Expression form of a balance sheet line with the "Customized" badge, the "Reset to Factory Value" button, the fields "Report Line", "Report", "Label", "Engine" (Account Codes), "Date Scope", "Figure Type", "Formula" and the read-only "Factory Formula" and "Factory Date Scope", and the chatter with the tracked change.
   :highlight: The "Formula" and "Factory Formula" fields and the "Reset to Factory Value" button (red frames).
   :data: Line "1. Raw materials" of the Hungarian balance sheet; formula changed from "21 + 22" to "21 + 22 + 229".
   :module: account_dynamic_reports, l10n_hu_financial_statements
   :notes: English UI, light theme, 1440px width.

.. _accounting/reporting/statement-definitions/settings:

Report settings and controls
============================

The settings of a financial statement are in the :guilabel:`Financial Statement` tab of the report,
in :menuselection:`Settings --> Technical --> Dynamic Reports` (:ref:`developer mode
<developer-mode>`):

- :guilabel:`Code` and :guilabel:`Country`;
- :guilabel:`Date Mode`: :guilabel:`At a Date` (balances up to the report date) or
  :guilabel:`Period` (movements between two dates), and the :guilabel:`Default Period`;
- :guilabel:`Amount Unit`: :guilabel:`Currency Units` or :guilabel:`Thousands`;
- :guilabel:`Comparison Mode` (:guilabel:`Previous Fiscal Year` or :guilabel:`Previous Period`),
  :guilabel:`Comparison On by Default` and :guilabel:`Column Order` (:guilabel:`Current Period
  First` or :guilabel:`Comparison First`);
- :guilabel:`Exclude Closing Entries by Default`: leaves out the year-end closing entries of the
  fiscal year of each column;
- :guilabel:`Corrections Excluded from Current Column`: when the corrections column is shown, the
  entries of the correction journals are left out of the current period column;
- :guilabel:`Coverage Scope` (:guilabel:`None`, :guilabel:`Balance Sheet Accounts` or
  :guilabel:`Profit and Loss Accounts`) and :guilabel:`Ignored by Coverage`: the report warns about
  every account with a balance that no line covers (*Unclassified account*), except the accounts of
  the ignored formula (account code syntax).

The :guilabel:`Controls` list holds the checks of the report. Each control has a :guilabel:`Name`, a
:guilabel:`Formula` over line codes that must give zero (e.g., `hu_assets - hu_liabilities`), a
:guilabel:`Tolerance` in company currency, a :guilabel:`Severity` (:guilabel:`Warning` or
:guilabel:`Blocks the Export`) and an :guilabel:`Active` toggle. A failed control is displayed as a
warning above the report, with the difference and the column.

.. _accounting/reporting/statement-definitions/corrections:

Corrections of previous years
-----------------------------

Select the journals used to book the corrections of earlier years in the :guilabel:`Prior-year
Correction Journals` field of the company (:menuselection:`Settings --> Users & Companies -->
Companies`, accounting administrators). Their entries are shown in a separate column of the
financial statements when the :guilabel:`Corrections of Previous Years` filter is enabled.

.. _accounting/reporting/statement-definitions/filters:

Filters of the financial statements
===================================

In addition to the usual :ref:`filters <accounting/dynamic-reports/filters>`, financial statements
can offer:

- :guilabel:`With Closing Entries`: includes the year-end closing entries, which are left out by
  default;
- :guilabel:`Amounts In`: :guilabel:`Currency Units` or :guilabel:`Thousands`;
- :guilabel:`Corrections of Previous Years`: adds the corrections column.

The report needs the selected companies to use the same currency.

.. seealso::
   - :doc:`dynamic_reports`
   - :doc:`../../fiscal_localizations/hungary/financial_statements`
