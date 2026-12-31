===========================
NAV Online Számla reporting
===========================

Hungarian taxpayers must report the data of every issued invoice to the *Online Számla* system of
the :abbr:`NAV (Nemzeti Adó- és Vámhivatal, National Tax and Customs Administration)` in real time.
When :guilabel:`Hungarian Invoicing and NAV Data Reporting` is ticked in the :guilabel:`Hungarian
Invoicing` section of :menuselection:`Accounting --> Configuration --> Settings`, eYssen can send the
customer invoices, corrective invoices and credit notes to NAV automatically after they are confirmed,
follow the processing of the reports, and import the invoices that suppliers reported on the company's
tax number.

.. _localizations/hungary/nav-settings:

Configuration
=============

Technical user
--------------

Create a *technical user* on the `Online Számla website <https://onlineszamla.nav.gov.hu>`_ (or, for
testing, on the `test website <https://onlineszamla-test.nav.gov.hu>`_) and generate its **signing
key** (*XML aláírókulcs*) and **exchange key** (*XML cserekulcs*). The user name, the password and the
two keys are needed in eYssen.

Settings
--------

Go to :menuselection:`Accounting --> Configuration --> Settings`, scroll to the :guilabel:`NAV Online
invoice data reporting` section, and tick :guilabel:`NAV Enable`. The same options, except :guilabel:`Report Invoices From`, are available in the :guilabel:`NAV Data
Reporting` tab of the company form.

:guilabel:`NAV Data Reporting`

- :guilabel:`Operaion Mode`: :guilabel:`Test` sends the reports to the NAV test system with the test
  credentials, :guilabel:`Production` to the live system.
- :guilabel:`Report Invoices From`: invoices dated earlier are not reported. It is set to the current
  day when the reporting is switched on for the first time. See :ref:`Change the first day of the
  reporting <localizations/hungary/nav-start-date>`.
- :guilabel:`Do not send invoices to the NAV. FOR TESTING PURPOSES ONLY!`: suspends the reporting
  completely (for example, in a copy of the production database).
- :guilabel:`Loading Taxpayer Name` (:guilabel:`Short Name` or :guilabel:`Full Name`),
  :guilabel:`Keep the manually set partner name` and :guilabel:`Keep the manually set partner
  address`: control the :ref:`taxpayer query <localizations/hungary/contacts>` on contacts.
- :guilabel:`Do not check the VAT Number`: Hungarian tax numbers are accepted without querying NAV.
- :guilabel:`Import Default Journal` and :guilabel:`Import Default Account`: used by the
  :ref:`invoice import <localizations/hungary/nav-import>`.

:guilabel:`Login Details`

- :guilabel:`User Name`, :guilabel:`Password`, :guilabel:`Sign Key` and :guilabel:`Exchange Key` of
  the production technical user;
- :guilabel:`Test User Name`, :guilabel:`Test Password`, :guilabel:`Test Sign Key` and
  :guilabel:`Test Exchange Key` of the technical user created on the test website.

The user names, passwords and keys are masked on the screen, both here and on the company form.

.. screenshot:: finance-fl-hungary-nav-settings
   :menu: Accounting ‣ Configuration ‣ Settings
   :shows: Settings page scrolled to the "NAV Online invoice data reporting" section: "NAV Enable" ticked, the operation mode, "Report Invoices From", the testing switch, the taxpayer name options, the import journal and account, the "Login Details" block with the eight credential fields, and the "NAV Export", "NAV technical annulment" and "NAV Import" buttons.
   :highlight: The "NAV Data Reporting" and "Login Details" blocks (red frame).
   :data: Demo company "YourCompany HU"; mode "Test"; the eight credential fields are masked.
   :notes: English UI, light theme, 1440px width, crop to the section. Use throw-away secrets.

.. important::
   - The reporting only works if the company's :ref:`VAT Number <localizations/hungary/company>` is
     valid and all four credentials of the selected mode are filled in; otherwise confirming a
     customer invoice is refused.
   - A copied (neutralized) database should always run in :guilabel:`Test` mode or with the *Do not
     send invoices to the NAV* switch enabled.

.. _localizations/hungary/nav-start-date:

Change the first day of the reporting
-------------------------------------

- When :guilabel:`Report Invoices From` is moved to an **earlier** day, a warning shows how many
  invoices are affected. NAV is asked about each of them, and only the ones it does not have are
  reported.
- When it is moved to a **later** day, the invoices that were not reported yet and are dated before it
  are :ref:`held back <localizations/hungary/nav-held-back>`.

Reporting invoices
==================

When a customer invoice, corrective invoice or credit note is **confirmed**, eYssen first checks the
:ref:`mandatory data <localizations/hungary/invoice-checks>`, then queues the data report. The
report is sent by a background job about one minute later. If the sending fails, it is repeated after
5 and 15 minutes, then after 1, 4, 12 and 24 hours; after the third failure, the salesperson of the
invoice gets an activity. When NAV gives no answer to a report, it is asked first whether it has
the invoice, so that no invoice is reported twice.

A corrective invoice or a credit note is only sent when NAV has accepted the original invoice and its
earlier corrections; until then the :guilabel:`NAV` tab shows what it waits for. A credit note for the
full amount is reported as a storno, a partial credit note and a corrective invoice as a modification.

The :guilabel:`NAV` tab of the invoice shows the result:

- :guilabel:`NAV Sending Date` and :guilabel:`NAV Sending State`: *Submission in progress* while the
  report is waiting to be sent, *Submitting* while NAV has not answered yet, *Submitted*, or
  *Submission error!* with the reason;
- :guilabel:`Next NAV Request`: when the sending or the query is repeated;
- :guilabel:`NAV Processing State`: `RECEIVED`, `PROCESSING`, `SAVED`, `DONE` (accepted) or
  `ABORTED` (rejected);
- :guilabel:`NAV Transaction ID` and :guilabel:`NAV Response` (warnings and error messages of NAV);
- :guilabel:`NAV Submitted XML`: the data that was sent;
- :guilabel:`No need to hand it over to the NAV!` and :guilabel:`It did not have to be submitted to
  the NAV for the following reasons:` if the invoice was not reported.

The :guilabel:`NAV Processing State` is also displayed as a colored badge in the customer invoice
and credit note lists, so rejected reports are easy to find. The filters :guilabel:`Held Back from the
NAV`, :guilabel:`Not Reported to the NAV` and :guilabel:`Differs from the Data at the NAV` list the
invoices that need attention. In the same lists, the
:guilabel:`Tax` column is in the currency of the company and negative for credit notes, so its total
is the net VAT of the listed documents.

.. screenshot:: finance-fl-hungary-nav-tab
   :menu: Accounting ‣ Customers ‣ Invoices ‣ (posted invoice) ‣ NAV tab
   :shows: Posted customer invoice with the "NAV" tab open: sending date, sending state, processing state "DONE" in green, transaction ID, empty response, and the submitted XML below.
   :highlight: The "NAV Processing State" field (red frame).
   :data: Invoice "KI/2026/00012" for "Minta Kft.", 127,000 HUF, reported in test mode.
   :notes: English UI, light theme, 1440px width, crop to the tab. Normal (non-developer) mode, so the technical buttons are hidden.

An `ABORTED` report means that NAV refused the data (the reason is in :guilabel:`NAV Response`), and an
activity is created on the invoice. Refused reports are **not** sent again automatically: correct the
cause (typically master data such as the tax number or address of the customer, or the NAV settings of
a tax group), then click :guilabel:`Send to the NAV Again` on the :guilabel:`NAV` tab.

Once a day, an accounting manager of the company gets an activity that lists the invoices needing
attention: held back, refused, annulled or unanswered for more than a day.

An invoice that was reported to NAV cannot be deleted or renumbered until its report is annulled. If a
reported invoice was reset to draft and changed, a banner warns that its data at NAV may differ.

In :ref:`developer mode
<developer-mode>`, the :guilabel:`NAV` tab also offers the buttons :guilabel:`Send to NAV`,
:guilabel:`Immediately Send to NAV`, :guilabel:`Check State`, :guilabel:`Get from NAV`,
:guilabel:`Get Invoice Chain from NAV` and :guilabel:`Link storno to original` for administrators.

Invoices that are not reported
------------------------------

No data report is sent, and the reason is recorded on the :guilabel:`NAV` tab, for

- vendor bills and other non-customer documents;
- invoices of journals marked :guilabel:`No need to hand it over to the NAV!` (see :ref:`below
  <localizations/hungary/external-journal>`), and invoices imported from NAV;
- invoices issued :ref:`under a foreign VAT registration <localizations/hungary/foreign-vat>` and
  :doc:`EU OSS invoices <oss>`;
- invoices dated before :guilabel:`Report Invoices From`;
- invoices that an accounting manager excluded with :guilabel:`Never Report`;
- any invoice while :guilabel:`Do not send invoices to the NAV. FOR TESTING PURPOSES ONLY!` is
  enabled.

.. _localizations/hungary/nav-held-back:

Invoices held back from NAV
---------------------------

An invoice is held back when it is not certain that it may be reported: for example, after the first
day of the reporting was changed, when only the test system of NAV has received it, or after the
operation mode was switched from :guilabel:`Test` to :guilabel:`Production`. Nothing is sent about it
until an accounting manager decides, and a banner on the invoice tells so.

Accounting managers find these invoices with the reason in :menuselection:`Accounting --> Customers
--> Held Back from the NAV`:

- :guilabel:`Release Selected` and :guilabel:`Release All` (:guilabel:`Release to the NAV` on the
  invoice): NAV is asked about each invoice, and only the ones it does not have are reported;
- :guilabel:`Never Report`: the invoice is excluded from the reporting. A :guilabel:`Reason` is
  required and is noted on the invoice.

An excluded invoice, or an invoice dated before the first day of the reporting, can still be reported
with :guilabel:`Report to NAV Anyway`, unless NAV already has an invoice with its number.

.. screenshot:: finance-fl-hungary-nav-held-back
   :menu: Accounting ‣ Customers ‣ Held Back from the NAV
   :shows: The list of the held back invoices with date, number, customer, total, sending state and the "Reason" column; three rows selected and the buttons "Release Selected", "Release All" and "Never Report" above the list.
   :highlight: The buttons and the "Reason" column (red frames).
   :data: Demo company "YourCompany HU"; a few posted invoices prepared as demo records with the reason "Only the test system of the NAV has received it".
   :module: l10n_hu
   :notes: English UI, light theme, 1440px width. User with the accounting "Administrator" right. Never contact NAV.

Scheduled actions
-----------------

The following scheduled actions are created (:menuselection:`Settings --> Technical --> Scheduled
Actions`, in :ref:`developer mode <developer-mode>`):

.. list-table::
   :header-rows: 1
   :widths: 50 15 35

   * - Name
     - Interval
     - Purpose
   * - *Submit unsubmitted invoices to the NAV*
     - 5 minutes
     - Queues the posted customer invoices that have to be reported and were not sent yet.
   * - *Check invoices submitted to the NAV*
     - 30 minutes
     - Refreshes the processing state of reports not yet `DONE`.
   * - *Delete completed NAV data reporting jobs*
     - 1 hour
     - Removes the finished per-invoice sending jobs (*NAV data reporting: <number>*).
   * - *Import invoices from the NAV (last 3 days)*
     - 1 hour, inactive
     - Imports the vendor bills reported to NAV in the last 3 days, and everything since the last
       complete import.
   * - *Import invoices from the NAV (last 30 days)*
     - 2 days, inactive
     - Imports the vendor bills reported to NAV in the last 30 days.

.. _localizations/hungary/external-journal:

Journals for invoices issued in another system
----------------------------------------------

Invoices that were issued and reported by another invoicing program (or in a previous system) can be
recorded in a dedicated sales journal. In :ref:`developer mode <developer-mode>`, open the journal
and set, in the :guilabel:`Hungarian Invoicing` section of the :guilabel:`Journal Entries` tab:

- :guilabel:`No need to hand it over to the NAV!`: the invoices of the journal are never reported
  and their :guilabel:`NAV` tab is hidden;
- :guilabel:`No automatic serial number`: the invoice number can be typed in on the draft invoice;
- :guilabel:`Backdated date can be set`: the invoice date may differ from today;
- :guilabel:`Accept externally-issued foreign VAT invoices`: the journal may also record invoices
  that were issued elsewhere under a foreign VAT registration (requires the first two options).

.. warning::
   Never use such a journal for invoices issued from eYssen: the continuous numbering and the data
   reporting obligation apply to every invoice issued by the company.

.. _localizations/hungary/nav-import:

Importing invoices from NAV
===========================

Vendor bills reported by suppliers on the company's tax number can be downloaded from NAV as draft
bills. Set the :guilabel:`Import Default Journal` in the :ref:`settings
<localizations/hungary/nav-settings>` first (its default account is the :guilabel:`Import Default
Account` used on lines for which no better account is found).

- **By period**: go to :menuselection:`Accounting --> Vendors --> NAV Inbound Invoice Import`, set
  the :guilabel:`Start Date` and :guilabel:`End Date` (the dates on which the invoices were reported
  to NAV), and click :guilabel:`Import`. The invoices of the :guilabel:`End Date` itself are **not**
  included: set the day after the last day you need. The two inactive scheduled actions listed above
  can import the bills automatically.
- **By invoice number**: in the settings, click :guilabel:`NAV Import`, choose the
  :guilabel:`Direction` (:guilabel:`Inbound` or :guilabel:`Outbound`) and the :guilabel:`Journal`,
  and list the :guilabel:`Invoice Numbers`, one per line. For inbound invoices, type the first eight
  digits of the supplier's tax number, a space, then the invoice number (`12345678 INV-2026-001`).

A notification summarizes the result: how many invoices were imported, were there already, are
possible duplicates or failed, with the reasons. A large import stops when its time is up; start it
again to go on.

An invoice is skipped if a bill with the same number and the same supplier tax number exists, even if
it is cancelled. Cancel the drafts you do not need instead of deleting them: a deleted bill can be
imported again. A bill with the same number, date and total under another supplier is reported as a
possible duplicate and is not imported either.

For every other invoice, a **draft** bill is created:

- the supplier is found by tax number (or name and city); if there is no match, a new company
  contact is created from the NAV data;
- the supplier's invoice number becomes the :guilabel:`Bill Reference`; the invoice, fulfillment and
  due dates, the currency and the exchange rate are taken from the report;
- the lines are created with the product found by name, the unit of measure and a tax matching the
  reported VAT rate or exemption code. **If no tax with the VAT rate exists, a new tax is created**; if
  no tax with the exemption code exists, the line has no tax. The chatter of the bill warns about both
  cases, and also if the totals differ from the reported ones, so review the taxes of imported bills;
- storno invoices become credit notes linked to the original bill, modifying invoices become
  :ref:`corrective invoices <localizations/hungary/corrective>`. The original is looked up among
  the vendor bills and vendor credit notes of the company by the supplier's invoice number (for
  outbound invoices: among the customer invoices and credit notes, by number). Other entries, such
  as a bank payment with the same reference, are never linked;
- the bill is marked :guilabel:`No need to hand it over to the NAV!`, its line data is locked
  against recomputation, and the downloaded XML is stored on the :guilabel:`NAV` tab.

Check the accounts, taxes and analytic distribution of the draft, then confirm it as usual.

Bills that the automatic import could not create are listed in :menuselection:`Accounting --> Vendors
--> Not Imported from the NAV` (accounting managers) with the reason and the number of attempts, and
an activity is created. They are tried again at every import. Correct the cause and click
:guilabel:`Import Now`, or click :guilabel:`Ignore` and enter a reason if the bill is not needed.

.. screenshot:: finance-fl-hungary-nav-not-imported
   :menu: Accounting ‣ Vendors ‣ Not Imported from the NAV
   :shows: The list of the bills that could not be imported, with date, supplier tax number, invoice number, reason, first and last attempt, number of attempts and state, and the "Import Now" and "Ignore" buttons.
   :highlight: The reason column and the two buttons (red frames).
   :data: Demo company "YourCompany HU"; two open rows, for example with the reason that no default journal is set. The rows are created by the automatic import; prepare them as demo records.
   :module: l10n_hu
   :notes: English UI, light theme, 1440px width. User with the accounting "Administrator" right.

.. screenshot:: finance-fl-hungary-nav-import-wizard
   :menu: Accounting ‣ Vendors ‣ NAV Inbound Invoice Import
   :shows: The import dialog with "Direction" (read-only, Inbound), "Start Date", "End Date" and the "Import" and "Cancel" buttons.
   :highlight: The date fields (red frame).
   :data: Start Date = first day of the current month, End Date = tomorrow.
   :notes: English UI, light theme, 1440px width, crop to the dialog.

Tax audit export
================

For a tax audit, NAV can request the data of the issued invoices in the standard XML file defined by
Decree 23/2014 (VI. 30.) NGM (*adóhatósági ellenőrzési adatszolgáltatás*). The same file is often
requested by accounting programs that import the invoices of a period.

#. In the :ref:`settings <localizations/hungary/nav-settings>`, :guilabel:`Exporting Invoices`
   setting, click :guilabel:`NAV Export`. Users with the :guilabel:`NAV Export` access right can
   also open the dialog from :menuselection:`Accounting --> Customers --> NAV Export`.
#. Set :guilabel:`Date from` and :guilabel:`Date to`, and click :guilabel:`Export`.
#. If no check found a problem, the file is downloaded at once. Otherwise the dialog stays open with
   the message *The export file has been created, but some checks found problems* and the list of
   the problems. Review them, then click :guilabel:`Download` to get the file anyway, or
   :guilabel:`Close`.

The file, named :file:`NAV_export_{date from}_{date to}.xml`, contains the **posted** customer
invoices and credit notes of the current company whose invoice date falls into the period. Invoices
issued under a :ref:`foreign VAT registration <localizations/hungary/foreign-vat>` are left out. The
export is refused if the company is not Hungarian, if its tax number is missing or invalid, if its
address (ZIP code, city, street) is incomplete, or if the period contains no posted customer
invoice.

The file is checked against the official schema of the decree. The following problems are listed,
but they do not stop the export:

- the file does not conform to the schema (with the invoice number of each error);
- credit notes whose original invoice number is unknown;
- customer documents of the period that already have a number but are not posted (they are not
  exported);
- invoices issued under a foreign VAT number (they are not exported);
- invoices with product lines without tax, which are in no VAT summary row;
- texts shortened to the 100-character limit of the schema;
- Hungarian buyers, or buyers without a country, without a valid postal code;
- invoices whose item net amounts do not add up to the invoice net total.

A few rules of the content:

- The payment method comes from the :ref:`NAV Payment Method <localizations/hungary/payment-terms>`
  of the payment terms (bank transfer when it is not set), not from the name of the payment terms.
- The buyer's name and tax number are taken from the company of the contact (the group VAT number
  for the members of a VAT group). For foreign currency invoices, the VAT amounts are also given in
  HUF.
- Credit note lines have negative amounts. A credit note for the full amount of the original invoice
  is exported as an annulment (*érvénytelenítés*); a partial credit note or a corrective invoice is
  exported as a modification (*módosítás*).
- Texts (names, addresses, numbers) are written so that characters such as *&* appear as they are,
  because some importing programs do not decode the XML escapes.

.. note::
   The export file is kept only for the user who created it.

.. _localizations/hungary/nav-export-right:

Give access to the export without the settings
----------------------------------------------

The settings are reserved for administrators. To let another user, for example an accountant,
create the file, open the user in :menuselection:`Settings --> Users & Companies --> Users` and
select :guilabel:`NAV Export` in the :guilabel:`NAV` field. Nobody has this right by default. It
adds the :guilabel:`NAV Export` menu item to the :guilabel:`Customers` menu, and gives no access to
the settings and no right to create or change invoices.

.. important::
   The :guilabel:`NAV Export` right is not enough on its own. The user also needs an accounting
   access right that allows reading the invoices; without it, the :guilabel:`Accounting` app is not
   displayed and the export cannot read the invoices.

.. screenshot:: finance-fl-hungary-nav-audit-export-warnings
   :menu: Accounting ‣ Configuration ‣ Settings ‣ NAV Online invoice data reporting ‣ NAV Export
   :shows: The "NAV Export" dialog after "Export": the read-only "Date from" and "Date to" fields, the yellow warning "The export file has been created, but some checks found problems…", the list of warnings (for example one credit note whose original invoice number is unknown, and one numbered draft invoice), and the "Download" and "Close" buttons.
   :highlight: The warning block and the "Download" button.
   :data: Demo company "YourCompany HU", period of one quarter with a few posted invoices, one credit note without an original invoice and one numbered draft.
   :notes: English UI, light theme, 1440px width, crop to the dialog.

Technical annulment
===================

A data report that was sent with wrong data because of a technical error can be withdrawn with a
*technical annulment* (*technikai érvénytelenítés*). It does not cancel the invoice itself, only the
data report.

In the :ref:`settings <localizations/hungary/nav-settings>`, an accounting manager can click
:guilabel:`NAV technical annulment` and fill in:

- :guilabel:`Invoice number`: the number of the invoice whose report is annulled;
- :guilabel:`Annulment code`: the reason code (incorrect data, incorrect invoice number, incorrect
  issue date, or incorrect electronic invoice hash);
- :guilabel:`Annulment reason`: a free-text explanation.

Click :guilabel:`Annul`. A notification shows the NAV transaction ID and the status of the
request, which is also noted on the invoice (:guilabel:`NAV Annulment State` on the :guilabel:`NAV`
tab). The annulment is refused if NAV has not accepted the invoice, or if it was already requested.

.. important::
   According to the rules of the Online Számla system, a technical annulment takes effect only
   after it has been approved on the Online Számla website by a user of the taxpayer. The annulment of
   an original invoice also applies to its modifications. After it took effect, correct the invoice
   and report it with :guilabel:`Send to the NAV Again`.
