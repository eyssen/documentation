:show-content:

=========
Reporting
=========

There are three complementary sets of accounting reports:

- the :doc:`Dynamic Reports <reporting/dynamic_reports>`, an interactive on-screen report view with
  folding, filters, comparison, drill-down and XLSX/PDF export. This is where you consult the
  figures day to day;
- the :doc:`printable financial reports <reporting/pdf_reports>`, including the cash, bank, and day
  books, which produce a fixed PDF or Excel document from a wizard, for filing and for the auditor;
- the specialized reports and declarations documented on the pages listed below
  (:doc:`tax returns <reporting/tax_returns>`, :doc:`Intrastat <reporting/intrastat>`,
  :doc:`analytic accounting <reporting/analytic_accounting>`, :doc:`budgets <reporting/budget>`).

The reports are switched on in the :guilabel:`Accounting` section of :menuselection:`Accounting -->
Configuration --> Settings`: :guilabel:`Dynamic Financial Reports`, :guilabel:`Partner Balances`,
:guilabel:`Accounting Reports in PDF`, :guilabel:`Cash, Bank and Day Books`, :guilabel:`Accounting
Reports in Excel`, :guilabel:`Tax Balances`, and :guilabel:`Management Reports (MIS Builder)`.

To document the checks behind a report or declaration for each period, use :doc:`accounting working
papers </applications/productivity/spreadsheets/working_papers>`.

.. _accounting/reporting/dynamic-list:

The dynamic reports
===================

All dynamic reports are available under :menuselection:`Accounting --> Reporting --> Dynamic
Reports`:

-  :ref:`accounting/reporting/trial-balance`
-  :ref:`accounting/reporting/executive-summary`
-  :ref:`accounting/reporting/balance-sheet`
-  :ref:`accounting/reporting/cash-flow-statement`
-  :ref:`accounting/reporting/profit-and-loss`
-  :ref:`accounting/reporting/general-ledger`
-  :ref:`accounting/reporting/partner-ledger`
-  :ref:`accounting/reporting/partner-balance`
-  :ref:`accounting/reporting/tax-report`
-  :ref:`accounting/reporting/journal-audit`
-  :ref:`accounting/reporting/aged-receivable`
-  :ref:`accounting/reporting/aged-payable`
-  :ref:`accounting/reporting/bank-reconciliation`
-  :ref:`accounting/reporting/deferred`
-  :ref:`accounting/reporting/ec-sales-list`

.. seealso::
   :doc:`reporting/dynamic_reports` — how to filter, fold, compare, annotate, and export a dynamic
   report.

.. _accounting/reporting/trial-balance:

Trial Balance
=============

The :guilabel:`Trial Balance` lists every account with its initial balance, the debit and credit of
the period, and the closing balance. It is the usual starting point of a period check: the total
debit and the total credit must be equal.

.. _accounting/reporting/balance-sheet:

Balance Sheet
=============

The :guilabel:`Balance Sheet` shows a snapshot of your organization's assets, liabilities, and
equity at a particular date.

.. tip::
   Statutory financial statements with the line structure of a national law, such as the
   :doc:`Hungarian balance sheet and profit and loss account
   <../fiscal_localizations/hungary/financial_statements>`, are defined with :doc:`rows and formulas
   <reporting/financial_statement_definitions>`.

.. _accounting/reporting/profit-and-loss:

Profit & Loss
=============

The :guilabel:`Profit & Loss` report (or **Income Statement**) shows your company's net income by
deducting expenses from revenue for the reporting period.

.. _accounting/reporting/executive-summary:

Executive Summary
=================

The :guilabel:`Executive Summary` provides an overview of all the important figures for overseeing
your company's performance.

It includes the following items:

- :guilabel:`Performance`: the :guilabel:`Revenue`, the :guilabel:`Expenses`, and the
  :guilabel:`Net Profit` of the period, and the :guilabel:`Gross Profit Margin`, i.e., the share of
  the revenue that remains after the direct costs (accounts of the *Cost of Revenue* type);
- :guilabel:`Position`: the :guilabel:`Total Assets`, the :guilabel:`Total Liabilities`, and the
  :guilabel:`Equity` at the end of the period, and the :guilabel:`Current Ratio`, i.e., the ratio of
  the current assets to the current liabilities. It is typically used to measure a company's ability
  to service its debt;
- :guilabel:`Cash`: the :guilabel:`Bank Balance`.

.. _accounting/reporting/general-ledger:

General Ledger
==============

The :guilabel:`General Ledger` report shows all transactions from all accounts for a selected date
range. The initial summary report shows the totals for each account. To expand an account and view
its details, click the :icon:`fa-caret-right` (:guilabel:`right arrow`) on the left.
This report is useful for reviewing each transaction that occurred during a specific period.

.. _accounting/reporting/partner-ledger:

Partner Ledger
==============

The :guilabel:`Partner Ledger` shows the same detail as the general ledger, but grouped by customer
and vendor instead of by account. Use it to reconstruct what a given partner owes you, or what you
owe them, transaction by transaction.

.. _accounting/reporting/partner-balance:

Partner Balance
===============

The :guilabel:`Partner Balance` shows the open receivables and payables of each partner at a
cut-off date, every document with the payments and credit notes matched with it. It is the basis of
the balance confirmation letters; see :doc:`reporting/partner_balance`.

.. _accounting/reporting/aged-receivable:

Aged Receivable
===============

The :guilabel:`Aged Receivable` report shows what each customer owes at the selected date, divided
by the number of days overdue (up to 30, 60, 90, or 120 days, and older).

.. _accounting/reporting/aged-payable:

Aged Payable
============

The :guilabel:`Aged Payable` report shows in the same way what you owe to each vendor.

.. _accounting/reporting/cash-flow-statement:

Cash Flow Statement
===================

The :guilabel:`Cash Flow Statement` shows how changes in balance sheet accounts and income affect
cash and cash equivalents and breaks the analysis down to operating, investing, and financing
activities.

.. _accounting/reporting/tax-report:

Tax Report
==========

The :guilabel:`Tax Report` shows the :guilabel:`Base` and :guilabel:`Tax` amounts of all taxes,
grouped into :guilabel:`Sale Taxes` and :guilabel:`Purchase Taxes`.

.. seealso::
   :doc:`reporting/tax_returns`

.. _accounting/reporting/journal-audit:

Journal Audit
=============

The :guilabel:`Journal Audit` lists the journal entries of a period journal by journal, with their
lines, so that a complete period can be reviewed entry by entry. It is the report auditors usually
ask for.

.. _accounting/reporting/bank-reconciliation:

Bank Reconciliation
===================

The :guilabel:`Bank Reconciliation` report shows, per bank journal, the balance of the bank account
in the books and the outstanding receipts and payments. Unfold a journal to list the outstanding
items. Use it to justify the difference between a bank statement balance and the
accounting balance at a given date.

.. _accounting/reporting/deferred:

Deferred Expense and Deferred Revenue
=====================================

The :guilabel:`Deferred Expense` report shows the balance of the prepayment accounts (type
*Prepayments*) at the end of the period, and the :guilabel:`Deferred Revenue` report that of the
current liability accounts (type *Current Liabilities*). Unfold an account to see its entries.

.. seealso::
   - :doc:`vendor_bills/deferred_expenses`
   - :doc:`customer_invoices/deferred_revenues`

.. _accounting/reporting/ec-sales-list:

EC Sales List
=============

The :guilabel:`EC Sales List` gathers the intra-Community supplies of goods and services per
customer VAT number, as required for the recapitulative statement.

.. seealso::
   :doc:`reporting/intrastat`

.. _accounting/reporting/vat-analysis:

VAT analysis
============

The VAT analysis is an itemized list of the posted invoices, bills, and journal entries of a period
per VAT rate, with the VAT payable and the deductible VAT. To use it, enable :guilabel:`Dynamic
Financial Reports` in the settings, and then :guilabel:`VAT Analysis` in the :guilabel:`Accounting
Reports` section.

Go to :menuselection:`Accounting --> Reporting --> Statement Reports --> VAT analysis`, enter the
:guilabel:`Start` and :guilabel:`End` of the period, and click :guilabel:`Print` for a PDF or
:guilabel:`Excel` for a spreadsheet. Both contain the documents with VAT payable, the documents with
deductible VAT, and a summary with the VAT balance of the period. The period is filtered by
accounting date. VAT due on payment is listed when the payment is recorded.

.. _accounting/reporting/tax-balances:

Tax balances
============

To see the base and the amount of every tax in a period, enable :guilabel:`Tax Balances` in the
:guilabel:`Accounting` section of the settings. Go to :menuselection:`Accounting --> Reporting -->
Taxes Balance --> Taxes Balance`, select the period and the :guilabel:`Target Moves`, and click
:guilabel:`Open Taxes`. The list shows the taxes that have a balance in the period.

.. _accounting/reporting/mis:

Management reports
==================

To build your own reports of key figures from the account balances, enable :guilabel:`Management
Reports (MIS Builder)` in the :guilabel:`Accounting` section of the settings.

#. Go to :menuselection:`Accounting --> Configuration --> MIS Reporting --> MIS Report Templates`
   and create a template with the key figures and their formulas.
#. Go to :menuselection:`Accounting --> Reporting --> MIS Reporting --> MIS Reports` and create a
   report: select the :guilabel:`Template` and the period. To compare several periods, tick the
   comparison mode and define the :guilabel:`Columns`.
#. Click :guilabel:`Preview` to see the report on the screen, :guilabel:`Print` for a PDF,
   :guilabel:`Export` for a spreadsheet, or :guilabel:`Add to dashboard`.

.. toctree::
   :titlesonly:

   reporting/dynamic_reports
   reporting/financial_statement_definitions
   reporting/partner_balance
   reporting/pdf_reports
   reporting/tax_returns
   reporting/analytic_accounting
   reporting/analytic_cost_control
   reporting/budget
   reporting/intrastat
   reporting/data_inalterability
   reporting/year_end
