==========================
Infotéka Kontír.NET export
==========================

Companies whose bookkeeping is kept in the *Kontír.NET* program of Infotéka can hand over the
journal entries of a period as an XML file that Kontír.NET loads with its *Idegen adatok fogadása*
(receiving external data) function. The file contains the cash, bank, customer, vendor,
miscellaneous and fixed asset entries of the period.

.. note::
   - This file is not the audit data export of the invoicing software required by Decree 23/2014
     (VI. 30.) NGM (see :doc:`invoicing`).
   - The export is available for companies whose fiscal country is Hungary.

Configuration
=============

Tick :guilabel:`Export for Infotéka Kontír` in the :guilabel:`Hungarian Invoicing` section of
:menuselection:`Accounting --> Configuration --> Settings`.

Kontír.NET identifies accounts, VAT collectors and fixed assets by its own codes. Set them where
they differ from the data in eYssen:

- **Accounts** (:menuselection:`Accounting --> Configuration --> Chart of Accounts`):
  :guilabel:`Infotéka account code`, next to the account code (also available as a column of the
  list). Digits only, at most 10. When empty, the account code of the chart of accounts is used. The
  value is the same for every company of the account. An entry with an account whose code is not 1 to
  10 digits is left out of the file entirely, with a warning.
- **Taxes** (:menuselection:`Accounting --> Configuration --> Taxes`, :guilabel:`Advanced Options`
  tab): :guilabel:`Infotéka VAT collector code`, the two-digit VAT collector code of the Infotéka
  master data (*áfagyűjtő kód*). It is not a NAV VAT code. Leave it empty to omit the code from the
  export.
- **Journals** (:menuselection:`Accounting --> Configuration --> Journals`): :guilabel:`Infotéka
  bookkeeping type`, below the journal type: :guilabel:`Automatic` (the default),
  :guilabel:`Cash`, :guilabel:`Bank`, :guilabel:`Customer`, :guilabel:`Vendor`,
  :guilabel:`Miscellaneous` or :guilabel:`Fixed asset`. It overrides the type of the journal entries
  of the journal only; customer invoices and vendor bills keep their own type.
- **Fixed asset entries** (journal entry form, :guilabel:`Other Info` tab): :guilabel:`Infotéka asset
  code` (at most 10 characters) and :guilabel:`Infotéka asset movement` (one character, for example
  `1` for an increase of the gross value). When the asset code is empty, the code of the fixed asset
  linked to the entry is used.

How the entries are exported
============================

Each posted entry of the period becomes one document of the file, with the following type:

- customer invoices, credit notes and receipts: **customer**; vendor bills, refunds and receipts:
  **vendor**;
- entries of cash journals: **cash**; entries of bank and credit card journals: **bank**;
- a payment registered directly on the bank or cash account of its journal: **cash** or **bank**;
- a payment registered on an outstanding payments or receipts account: **miscellaneous**. When the
  payment is fully matched with bank statement lines that are in the same file, it is left out,
  because the bank statement already carries it. When it is matched only in part, the bank
  statement exports the matched part and the payment the amount that is still open;
- fixed asset entries (entries with Infotéka asset codes, depreciation entries of fixed assets, or
  entries that only move fixed asset accounts): **fixed asset**;
- every other entry: **miscellaneous**, unless the :guilabel:`Infotéka bookkeeping type` of the
  journal says otherwise.

Texts longer than Kontír.NET accepts (description, document number, note, cash voucher number) are
shortened, and entries that cannot be exported (for example, without document number or without any
amount) are left out; each case is listed among the warnings.

Export the file
===============

#. Go to :menuselection:`Accounting --> Reporting --> Infotéka export`, or click
   :guilabel:`Infotéka export` in the :guilabel:`Infotéka` section of :menuselection:`Accounting -->
   Configuration --> Settings`.
#. Set the :guilabel:`Start date` (the first day of the current month by default) and the
   :guilabel:`End date` (today by default).
#. Click :guilabel:`Export`.

eYssen collects the posted entries of the current company dated in the period, builds the file,
checks it against the Kontír.NET schema and names it `Infoteka_export_<start>_<end>.xml`. Without
warnings the file is downloaded immediately. Otherwise the dialog stays open with the message that
some checks found problems and the list of :guilabel:`Warnings`; review them before handing the file
over, and click :guilabel:`Download` to get the file.

.. screenshot:: finance-fl-hungary-infoteka-export
   :menu: Accounting ‣ Reporting ‣ Infotéka export
   :shows: The "Infotéka export" dialog after the export, with "Start date" and "End date", the yellow banner about the checks that found problems, the list of warnings and the "Download" and "Close" buttons.
   :highlight: The warning list (red frame).
   :data: Demo company "YourCompany HU"; period of one month; two warnings (a shortened description and a fixed asset entry without movement code).
   :module: l10n_hu_infoteka
   :notes: English UI, light theme, 1440px width, crop to the dialog.

The menu is available to users with full accounting access. The export file is visible only to the
user who created it.
