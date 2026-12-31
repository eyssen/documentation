================================================
Partner balance and balance confirmation letters
================================================

The **partner balance** lists the open receivables and payables of the partners at any cut-off
date, each document together with the payments, credit notes and other entries matched with it.
It is the basis of the **balance confirmation letter** (*egyenlegközlő levél*) sent to customers
and vendors, typically at the end of the fiscal year for the audit.

The partner balance takes into account partial payments, foreign currencies and exchange
differences, and shows the situation **as it was** at the cut-off date: entries and matchings dated
later are ignored.

To use it, go to :menuselection:`Accounting --> Configuration --> Settings`, enable
:guilabel:`Dynamic Financial Reports`, then :guilabel:`Partner Balances` in the
:guilabel:`Accounting` section, and :guilabel:`Save`.

.. _accounting/reporting/partner-balance/titles:

Titles
======

Titles group the receivable and payable accounts under a name, for example *Domestic customers*,
*Foreign customers* or *Advances received*. The balances are subtotaled per title in the reports and
in the letter.

To define them, go to :menuselection:`Accounting --> Configuration --> Accounting --> Partner
Balance Titles` (accounting administrators) and click :guilabel:`New`. Give the title a name,
choose the :guilabel:`Direction` (:guilabel:`Receivable` or :guilabel:`Payable`), the sequence and
the :guilabel:`Accounts` (receivable or payable accounts). Documents on accounts that belong to no
title are shown under :guilabel:`Other receivables` or :guilabel:`Other payables`.

.. _accounting/reporting/partner-balance/list:

Partner balance list
====================

Go to :menuselection:`Accounting --> Reporting --> Partner Reports --> Partner Balance`. In the
dialog, set:

- :guilabel:`Cut-off Date`: the situation at this date (today by default);
- :guilabel:`Open Documents Only`: enabled by default; disable it to also list the documents that
  were fully settled at the cut-off date;
- :guilabel:`Direction`: :guilabel:`Receivable`, :guilabel:`Payable`, or empty for both;
- optionally a period with :guilabel:`Period Based On` (:guilabel:`Invoice Date` or
  :guilabel:`Delivery Date`), :guilabel:`Period Start` and :guilabel:`Period End`, and a selection
  of :guilabel:`Partners` and :guilabel:`Titles`.

Click :guilabel:`Show`. The list is grouped by partner and by document. Each document line is
followed by the entries matched with it (shown in gray, with the :guilabel:`Matched Entry`), and
the :guilabel:`Debit`, :guilabel:`Credit` and :guilabel:`Balance` columns are totaled. The
:guilabel:`Amount in Currency` is shown for foreign-currency items. The :icon:`fa-external-link`
icon opens the journal entry.

The :guilabel:`Balance` smart button of a contact opens the same list for the contact's company at
today's date.

.. _accounting/reporting/partner-balance/dynamic:

Partner Balance dynamic report
==============================

The :guilabel:`Partner Balance` report is also available among the :doc:`dynamic reports
<dynamic_reports>`, under :menuselection:`Accounting --> Reporting --> Dynamic Reports --> Partner
Balance`. It unfolds from the partner to the title, the document and the matched entries, with the
columns :guilabel:`Date`, :guilabel:`Invoice Date`, :guilabel:`Delivery Date`, :guilabel:`Due
Date`, :guilabel:`Amount in Currency`, :guilabel:`Debit`, :guilabel:`Credit` and
:guilabel:`Balance`. The KPI cards show the total :guilabel:`Receivables`, :guilabel:`Payables` and
the :guilabel:`Net Balance`.

Besides the date range, the partners and the account type, the report can be filtered on
:guilabel:`Period Based On`, :guilabel:`Titles` and :guilabel:`Open Documents Only`. The menu of a
partner line offers :guilabel:`Balance Confirmation Letter`, :guilabel:`Partner Balance List` and
:guilabel:`View Partner`. The report can be exported to XLSX and PDF like any dynamic report.

.. screenshot:: accounting-partner-balance-dynamic
   :menu: Accounting ‣ Reporting ‣ Dynamic Reports ‣ Partner Balance
   :shows: The Partner Balance dynamic report with the KPI cards (Receivables, Payables, Net Balance), one partner unfolded to a title, an invoice and its matched partial payment, and the menu of the partner line open with "Balance Confirmation Letter", "Partner Balance List" and "View Partner".
   :highlight: The open menu of the partner line (red frame).
   :data: Demo company "YourCompany HU", customer "Minta Kft." with an invoice of 254,000 HUF paid 100,000 HUF; title "Domestic customers".
   :module: account_partner_balance
   :notes: English UI, light theme, 1440px width.

.. _accounting/reporting/partner-balance/letter:

Balance confirmation letter
===========================

Open the letter dialog in one of the following ways:

- in the partner balance list, select lines and click :guilabel:`Balance Confirmation Letter`: a
  letter is prepared for each partner of the selection;
- in the :guilabel:`Partner Balance` dynamic report, from the menu of a partner line.

In the :guilabel:`Balance Confirmation Letter` dialog:

- :guilabel:`Cut-off Date`: the date of the balances;
- :guilabel:`Turnover From`, :guilabel:`Turnover To` and :guilabel:`Turnover Based On`
  (:guilabel:`Invoice Date` or :guilabel:`Delivery Date`): the period of the turnover printed in the
  letter (by default, from January 1 of the current year to today);
- :guilabel:`Attach Open Items`: appends the open documents at the cut-off date with their matched
  entries (enabled by default);
- :guilabel:`Partners`;
- :guilabel:`Introduction`: the text printed before the balances.

Click :guilabel:`Print`. The PDF contains, for each partner, in the partner's language:

- the introduction (a generic text is printed if it is empty);
- the receivables (*amounts you owe us*) and the payables (*amounts we owe you*) per title, with the
  total in the company currency and in each document currency;
- the debit and credit turnover of the period;
- a confirmation slip that the partner returns signed, stating whether their books agree, with a
  table to list the differences;
- if requested, the attachment with the open items at the cut-off date.

The default introduction of the letter is set in :menuselection:`Accounting --> Configuration -->
Settings`, in the :guilabel:`Partner Balance` section, under :guilabel:`Balance Confirmation
Letter`. Each company can have its own text.

.. screenshot:: accounting-partner-balance-letter
   :menu: Accounting ‣ Reporting ‣ Partner Reports ‣ Partner Balance ‣ (select lines) ‣ Balance Confirmation Letter
   :shows: The "Balance Confirmation Letter" dialog with "Cut-off Date", "Attach Open Items", "Turnover Based On", "Turnover From", "Turnover To", "Partners" and the "Introduction" editor, and the "Print" button.
   :highlight: The "Cut-off Date" and "Attach Open Items" fields (red frame).
   :data: Demo company "YourCompany HU", cut-off date 12/31/2025, partners "Minta Kft." and "Deco Addict".
   :module: account_partner_balance
   :notes: English UI, light theme, crop to the dialog.

.. seealso::
   - :ref:`accounting/reporting/partner-ledger`
   - :ref:`accounting/reporting/aged-receivable`
