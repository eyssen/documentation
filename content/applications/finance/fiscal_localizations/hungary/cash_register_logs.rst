==========================
Cash register logs (NAV)
==========================

Online cash registers and e-cash registers send their data to :abbr:`NAV (Nemzeti Adó- és
Vámhivatal, National Tax and Customs Administration)`. The NAV *Online Pénztárgépnapló-lekérdező*
(online cash register log query) service gives this data back to the taxpayer. eYssen downloads the
log files of the company's cash registers from this service, keeps every file exactly as it was
received, turns the files into documents and fiscal days, checks each fiscal day against its daily
closing and posts the turnover to accounting in the posting mode chosen for the company or for the
cash register.

NAV serves a log file for a limited time only (about 14 days when the service started). For this
reason the download runs automatically four times a day, every downloaded file is stored, and older
or missed files can be :ref:`imported by hand <localizations/hungary/cash-register-logs/import>` from
the files that the service technician reads out of the cash register.

.. note::
   - This feature is not related to the :doc:`cash register <../../accounting/bank/cash_register>`
     (*házipénztár*) feature, which keeps the strict-accountability cash book of a cash journal.
   - The feature requires the Hungarian invoicing localization with the :doc:`NAV Online Számla data
     reporting <nav_online_invoice>`. The :ref:`Point of Sale reconciliation
     <localizations/hungary/cash-register-logs/pos>` is available when the *Point of Sale* app is
     installed.

.. _localizations/hungary/cash-register-logs/prerequisites:

Prerequisites
=============

- The company has a valid Hungarian :guilabel:`VAT Number` (see :ref:`localizations/hungary/company`).
  When a :guilabel:`Group VAT Number` is set, the service is called with the tax number of the VAT
  group.
- A NAV **technical user** that has the **OPG-napló-lekérdezés** (cash register log query)
  permission. By default, the service is called with the :ref:`technical user of the NAV Online
  Számla data reporting <localizations/hungary/nav-settings>` (its user name, password and sign key),
  in the environment (:guilabel:`Test` or :guilabel:`Production`) set there. Give the permission to
  that user on the Online Számla website, or set a :ref:`separate technical user
  <localizations/hungary/cash-register-logs/technical-user>` for this service only.
- A **software identifier** (:guilabel:`OPF Software ID`), sent to NAV with every request.

.. _localizations/hungary/cash-register-logs/configuration:

Configuration
=============

Enable the feature
------------------

Go to :menuselection:`Accounting --> Configuration --> Settings`, tick :guilabel:`Cash Register Logs
(NAV)` in the :guilabel:`Hungarian Invoicing` section and save. Then scroll to the
:guilabel:`Hungarian Cash Registers` section and tick :guilabel:`Cash Register Log Query`. Then complete:

- :guilabel:`OPF Software ID`: exactly 18 characters (digits, uppercase letters or hyphen); the
  default is `EYSSENODOO18OPF001`. When the Online Számla data reporting is done by the same software,
  NAV expects the same identifier here. Any other value is refused with the message *The OPF software
  id must be exactly 18 characters: digits, uppercase letters or hyphen.*
- :guilabel:`Add Cash Registers Automatically` (enabled by default): a cash register record is
  created for every AP number that NAV reports for the company. When disabled, only the cash
  registers entered by hand are downloaded.
- :guilabel:`Current Posting Mode`: the company's posting mode in force today (read-only). The
  :guilabel:`Posting Modes` link opens the :ref:`posting mode history
  <localizations/hungary/cash-register-logs/posting-modes>`.

.. screenshot:: finance-fl-hungary-opf-settings
   :menu: Accounting ‣ Configuration ‣ Settings
   :shows: Settings page scrolled to the "Hungarian Cash Registers" section: "Cash Register Log Query" ticked with "OPF Software ID", "Add Cash Registers Automatically", "Current Posting Mode" and the "Posting Modes" link; the "NAV Technical User" block with "Separate OPF Technical User" unticked and the environment line; the "Cash Register Accounting" block with the two journals and the two accounts.
   :highlight: The "Hungarian Cash Registers" section (red frame).
   :data: Demo company "YourCompany HU"; software ID "EYSSENODOO18OPF001"; journals "Cash Registers" and "Cash Register Invoices".
   :module: l10n_hu_opf
   :notes: English UI, light theme, 1440px width, crop to the section.

.. _localizations/hungary/cash-register-logs/technical-user:

NAV technical user
~~~~~~~~~~~~~~~~~~

The :guilabel:`NAV Technical User` block states which technical user is used. With
:guilabel:`Separate OPF Technical User` disabled (the default), the service is called with the NAV
Online Invoice technical user of the company, in the environment shown in the block.

Enable :guilabel:`Separate OPF Technical User` when the *OPG-napló-lekérdezés* permission was given
to another technical user, then set:

- :guilabel:`OPF Environment`: :guilabel:`Test` or :guilabel:`Production`, the NAV environment used
  with the separate technical user;
- in production: :guilabel:`OPF User Name`, :guilabel:`OPF Password` and :guilabel:`OPF Sign Key`;
- in test: :guilabel:`OPF Test User Name`, :guilabel:`OPF Test Password` and :guilabel:`OPF Test
  Sign Key`.

The credential fields are visible to accounting administrators only. If the user name, the password
or the sign key of the environment in use is missing, every call to NAV is refused with the message
*The NAV technical user is not configured for company ...*.

Cash register accounting
~~~~~~~~~~~~~~~~~~~~~~~~

The :guilabel:`Cash Register Accounting` block holds the defaults of the turnover entries (a cash
register can have its own journals):

- :guilabel:`Cash Register Journal`: the miscellaneous journal of the turnover entries;
- :guilabel:`Cash Register Invoice Journal`: the sales journal of the invoices issued on the cash
  registers. It must not report to NAV (the cash register already did) and must not number the
  invoices itself;
- :guilabel:`Cash Rounding Account`: the account of the 5 forint cash rounding and of the forint
  differences of the VAT calculation;
- :guilabel:`Unidentified Payment Account`: the account used when a document does not tell how it
  was paid, or its payment instruments do not add up to its total. Anything posted here needs a look.

.. _localizations/hungary/cash-register-logs/first-setup:

What is created when the feature is enabled
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The first time :guilabel:`Cash Register Log Query` is enabled for a company, eYssen fills in what is
still empty (enabling it again later does not overwrite anything):

- the miscellaneous journal *Cash Registers* (code `PTG`), set as :guilabel:`Cash Register
  Journal`. An existing miscellaneous journal with the code `PTG` is used instead of creating a new
  one;
- the sales journal *Cash Register Invoices* (code `PTGSZ`), set as :guilabel:`Cash Register Invoice
  Journal`, with the :ref:`options of a journal for invoices issued in another system
  <localizations/hungary/external-journal>` ticked: :guilabel:`No need to hand it over to the NAV!`,
  :guilabel:`No automatic serial number` and :guilabel:`Backdated date can be set`. An existing
  sales journal with the code `PTGSZ` is used instead of creating a new one;
- the :guilabel:`Cash Rounding Account`: the company's cash difference income account;
- the :guilabel:`Unidentified Payment Account`: the company's bank suspense account;
- the company-wide :ref:`VAT collector mappings <localizations/hungary/cash-register-logs/mappings>`
  `A` (5% VAT), `B` (18% VAT), `C` (27% VAT), `D` (AJT - Subject to another tax regime, without
  tax), `E` (TAM - Exempt activity), `AAM` (AAM - Personal exemption) and `TAM` (TAM - Exempt
  activity), each with the matching sales tax of the Hungarian chart of accounts (if it is active)
  and the income account of the company's sales journal;
- the company-wide :ref:`payment instrument mappings
  <localizations/hungary/cash-register-logs/mappings>`: :guilabel:`Cash (HUF)` and
  :guilabel:`Foreign Currency Cash` on the account of the company's cash journal, every other
  instrument on the company's internal transfer account.

.. important::
   Check the created mappings with the company's accountant before the first posting, especially the
   income accounts, the taxes and the accounts of the card, SZÉP card and other payment instruments.

.. _localizations/hungary/cash-register-logs/access:

Access rights
-------------

The menu :menuselection:`Accounting --> Cash Registers` is visible to the members of the
:guilabel:`Cash Register Logs` group (application :guilabel:`Hungarian Cash Registers` on the user
form). They can download and import log files, check the fiscal days and create and post their
accounting entries; creating and posting entries also requires the usual accounting access rights.
They can read, but not change, the posting modes and the account mappings, and they cannot delete
cash registers, log files or fiscal days.

Accounting administrators are always members of the group. In addition, only they can see the
:menuselection:`Configuration` submenu, change the posting modes and the mappings, generate test data
at NAV, see the credentials of the separate technical user and delete cash registers, log files and
fiscal days. Every user sees the data of the companies they are allowed to access only.

.. _localizations/hungary/cash-register-logs/menus:

Menus
-----

All the menus are under :menuselection:`Accounting --> Cash Registers`:

- :guilabel:`Fiscal Days`, :guilabel:`Documents`, :guilabel:`Cash Registers` and :guilabel:`Log
  Files`: the downloaded data;
- :guilabel:`Download All from NAV`: an immediate download for all cash registers of the current
  company;
- :guilabel:`Import Log Files`: the manual import;
- :guilabel:`Configuration` (accounting administrators): :guilabel:`Posting Modes`, :guilabel:`VAT
  Collectors`, :guilabel:`Payment Instruments` and :guilabel:`Generate Test Data at NAV`.

.. _localizations/hungary/cash-register-logs/registers:

Cash registers
==============

:menuselection:`Accounting --> Cash Registers --> Cash Registers` lists the company's cash registers.
With :guilabel:`Add Cash Registers Automatically` enabled, the cash registers that NAV reports for the
company are created on the first download. A cash register can also be created by hand with its
:guilabel:`AP Number`: one capital letter followed by 8 digits (for example, `A12345678`); the same AP
number can exist only once per company. A cash register that is no longer used can be archived.

The cash register form shows:

- :guilabel:`AP Number` and :guilabel:`Description` (a free label: the shop, the till...);
- :guilabel:`Type`: :guilabel:`Online Cash Register` or :guilabel:`E-Cash Register`, set from the
  files (log files in P7B format come from online cash registers, document archives from e-cash
  registers);
- :guilabel:`Model`, :guilabel:`Site` and :guilabel:`Site Address`, read from the log file when it
  contains them;
- :guilabel:`Responsible`: the user who gets the to-dos about the cash register (missing files,
  days that could not be posted). Without an active responsible user, the to-dos go to the current
  user or the administrator;
- in the :guilabel:`NAV` group: :guilabel:`Download Automatically` (include the cash register in the
  scheduled download, enabled by default), :guilabel:`Last Communication` (the last time the cash
  register sent anything to NAV), :guilabel:`Last File Sent`, :guilabel:`Available Files` (the
  lowest and highest file number NAV can still serve), :guilabel:`Last Downloaded File`,
  :guilabel:`Last Download`, :guilabel:`Last Download Result` and, when NAV asked to wait before the
  next call (maintenance or failure), :guilabel:`Sync Blocked Until`;
- the smart buttons :guilabel:`Fiscal Days`, :guilabel:`Documents` and :guilabel:`Log Files`;
- the :guilabel:`Posting` tab: :guilabel:`Current Posting Mode`, :guilabel:`Post Automatically`
  (see :ref:`localizations/hungary/cash-register-logs/auto-post`), :guilabel:`Journal` and
  :guilabel:`Invoice Journal` (empty: the company default), and the :guilabel:`Posting Mode History`
  of the cash register;
- the :guilabel:`Account Overrides` tab: the :guilabel:`VAT Collectors` and :guilabel:`Payment
  Instruments` mappings that differ from the company mapping (see
  :ref:`localizations/hungary/cash-register-logs/mappings`).

.. screenshot:: finance-fl-hungary-opf-register-form
   :menu: Accounting ‣ Cash Registers ‣ Cash Registers ‣ (cash register)
   :shows: Cash register form with the "Download from NAV", "Query Status" and "Import Files" buttons, the smart buttons "Fiscal Days", "Documents" and "Log Files", the yellow "Missing log files" banner, the "NAV" group with the available file range, and the "Posting" tab with the posting mode history.
   :highlight: The header buttons and the "NAV" group (red frame).
   :data: Cash register "A12345678 (Shop 1)", type "Online Cash Register", available files 120 - 184, last downloaded file 184, missing files "150-151"; posting mode history with one line "One Entry per Daily Closing" from the first day of the month.
   :module: l10n_hu_opf
   :notes: English UI, light theme, 1440px width, crop to the form sheet.

Missing files
-------------

The log files of a cash register are numbered consecutively. :guilabel:`Missing Files` lists the
file numbers between the first and the last file held in eYssen that were never received. When files
are missing:

- the cash register is highlighted in the list, and the :guilabel:`Missing Files` filter finds it;
- the form shows the banner *Missing log files: ...*;
- a to-do *Cash register log files are missing* is scheduled for the :guilabel:`Responsible`, with
  the missing numbers and the first number NAV still serves. The same happens when the files after
  the last downloaded one are no longer available at NAV.

The scheduled and manual downloads fill the gaps that NAV can still serve. Files below the first one
NAV still serves can only be loaded with :guilabel:`Import Files`, from the files read out of the
cash register by the service technician.

Other filters of the list: :guilabel:`Not Downloaded Automatically` and :guilabel:`Archived`; the
list can be grouped by :guilabel:`Type`.

.. _localizations/hungary/cash-register-logs/download:

Downloading from NAV
====================

Scheduled download
------------------

The scheduled action *Cash registers: download log files from NAV* runs every 6 hours. For every
company that enabled :guilabel:`Cash Register Log Query`, it:

#. queries the status of the company's cash registers at NAV (creating the new ones if
   :guilabel:`Add Cash Registers Automatically` is enabled) and updates the status fields;
#. downloads the new log files of every cash register with :guilabel:`Download Automatically`
   enabled, skipping the ones for which NAV asked to wait (:guilabel:`Sync Blocked Until`);
#. processes the downloaded files (documents, fiscal days, checks and the posting mode);
#. processes again the fiscal days that are still :guilabel:`Open`, :guilabel:`To Check` or
   :guilabel:`To Post`, so that a day waiting for a late file or a completed mapping gets another
   chance.

A failure on one cash register does not stop the others.

How a download works
--------------------

For each cash register, eYssen first downloads the files above the last downloaded one (or from the
first file NAV still serves), and then the gaps between the files already held that NAV can still
serve. NAV returns a limited amount of data per answer: eYssen continues the download automatically
until every available file is received, and skips the numbers that NAV no longer serves. Every file
is saved as soon as it is received, even if a later step fails. :guilabel:`Last Download Result`
shows the number of new files and, if NAV answered with an error, its message.

Manual download
---------------

- :guilabel:`Download from NAV` (on the cash register form, or in the cash register list for the
  selected records): queries the status and downloads and processes the new files of the cash
  register immediately, also when :guilabel:`Download Automatically` is disabled.
- :menuselection:`Accounting --> Cash Registers --> Download All from NAV`: the same for every cash
  register of the current company with :guilabel:`Download Automatically` enabled.
- :guilabel:`Query Status` (cash register form): only refreshes the status fields (last
  communication, last file sent, available files) from NAV.

If NAV refuses the status query, the message *NAV refused the status query: ...* is displayed.

.. _localizations/hungary/cash-register-logs/files:

Log files
=========

:menuselection:`Accounting --> Cash Registers --> Log Files` lists every file held, downloaded or
imported. A log file is the record of truth: everything else can be rebuilt from it. The list and
the form show:

- :guilabel:`File Name`, :guilabel:`Cash Register`, :guilabel:`File Number` (the running number of
  the file on the cash register; 0 when the file does not tell it) and :guilabel:`Opened On`;
- :guilabel:`Source`: :guilabel:`NAV Service` or :guilabel:`Manual Import`;
- :guilabel:`File`: the file as received, which can be downloaded;
- :guilabel:`Format`: :guilabel:`Online Cash Register Log` or :guilabel:`E-Cash Register Archive`,
  and its :guilabel:`Schema Version`;
- :guilabel:`NAV Validation`: the result of NAV's own check of the file, :guilabel:`OK`,
  :guilabel:`Warning` or :guilabel:`Error`, with the :guilabel:`NAV Validation Code`. It is not
  available for manually imported files;
- :guilabel:`Status`: :guilabel:`Downloaded`, :guilabel:`Parsed` or :guilabel:`Unreadable`. The
  reason of an unreadable file is shown in a red banner; warnings (for example, when the operator tax
  number in the file is not the one of the company) in a yellow banner. A file that belongs to
  another cash register than the one it was stored for is marked unreadable;
- :guilabel:`Technical Events` and, for e-cash registers, :guilabel:`Missing Record Counters`: the
  documents of the e-cash register that NAV never received;
- the :guilabel:`Documents` smart button.

The files with an :guilabel:`Error` validation or that are unreadable are shown in red, those with a
:guilabel:`Warning` in orange. Use the :guilabel:`Problems` and :guilabel:`Imported by Hand` filters,
and group by :guilabel:`Cash Register` or :guilabel:`NAV Validation`.

:guilabel:`Parse Again` rebuilds the documents of the file from the stored file, after a
confirmation. It is refused while documents of the file have accounting entries: delete the entries
first. A log file whose documents have accounting entries cannot be deleted.

The following formats are read:

- the log of online cash registers, schema 2.0 and 1.0, inside the P7B container;
- the archive of e-cash registers (a ZIP file), with the documents of the eRECEIPT 1.1 schemas.

.. note::
   The e-cash register part of the NAV service is new. The archive reader follows the schemas and
   the specification published by NAV; NAV has not published a sample archive yet, so it has not been
   tested on a real e-cash register archive.

.. _localizations/hungary/cash-register-logs/import:

Importing log files by hand
---------------------------

Files that NAV no longer serves (older than the availability period) or that were missed can be
loaded by hand. Go to :menuselection:`Accounting --> Cash Registers --> Import Log Files`, or click
:guilabel:`Import Files` on the cash register form, add the files in the :guilabel:`Files` field and
click :guilabel:`Import`. Accepted files:

- P7B log files of online cash registers;
- e-cash register archives;
- ZIP files holding any number of these.

The cash register is identified from the content of each file (a cash register that does not exist
yet is created). A file already held in eYssen (the same file number of the same cash register, or
the same content when the file has no number) is skipped and left as it is. The result lists the
number of imported files, the files that were already there, and the files that could not be
imported or read, with the reason; :guilabel:`Open the Files` shows the imported files. Imported
files go through the same processing, checks and posting as the downloaded ones.

.. screenshot:: finance-fl-hungary-opf-import-wizard
   :menu: Accounting ‣ Cash Registers ‣ Import Log Files
   :shows: "Import Cash Register Log Files" dialog after the import: the result text "2 file(s) imported." and "1 file(s) were already there and were left as they are.", with the "Open the Files" and "Close" buttons.
   :highlight: The result text (red frame).
   :data: Two P7B files of cash register "A12345678" and one file already imported.
   :module: l10n_hu_opf
   :notes: English UI, light theme, 1440px width, crop to the dialog.

.. _localizations/hungary/cash-register-logs/documents:

Documents
=========

:menuselection:`Accounting --> Cash Registers --> Documents` lists the documents read from the log
files (read-only; list, form and pivot views). The :guilabel:`Type` of a document is one of:

- :guilabel:`Receipt`, :guilabel:`Simplified Invoice` and :guilabel:`Invoice` (sales);
- :guilabel:`Cancellation (Sztornó)` and :guilabel:`Return (Visszáru)`;
- :guilabel:`Sale Accompanied by an Invoice` (for example, fuel card or health card sales, invoiced
  elsewhere);
- :guilabel:`Consumption Summary`, :guilabel:`Cash Movement` (pay-in, pay-out), :guilabel:`Day
  Opening`, :guilabel:`Daily Closing`, :guilabel:`Cash Report` and :guilabel:`Other Document`.

A document issued in the training mode of the cash register (:guilabel:`Training Mode`, ribbon
:guilabel:`Training`) or interrupted before it was closed (:guilabel:`Interrupted`, ribbon
:guilabel:`Interrupted`) is not a real sale and is shown greyed out. Cancellations and returns are
shown in red.

The document form shows, among others:

- :guilabel:`Number`, :guilabel:`Fiscal Day`, :guilabel:`Issued On`, :guilabel:`Date` and the
  :guilabel:`Unique Identifier`;
- for a cancellation or a return: the :guilabel:`Original Document` number, the :guilabel:`Original
  Document Record` once the original is found among the downloaded documents, and the
  :guilabel:`Reason Code`;
- :guilabel:`Total`: the gross total, with the sign of its effect on the turnover (cancellations and
  returns are negative), :guilabel:`Paid` and :guilabel:`Cash Rounding`;
- :guilabel:`Counts in Turnover`: a real sale, cancellation or return (not interrupted, not in
  training mode);
- :guilabel:`Invoice`: an invoice issued on the cash register, or the cancellation or return of one;
- :guilabel:`Accounting Entry` and :guilabel:`Customer Invoice`: the entry and the customer invoice
  or credit note made from the document;
- :guilabel:`NAV Control Code`, :guilabel:`Document Counter` (the running counter of the cash
  register over all its documents) and :guilabel:`Log File`;
- the :guilabel:`Customer` group (name, tax number, address and the matching contact) for invoices;
- the :guilabel:`Items` tab (description, item code, quantity, unit, unit price, VAT collector,
  item nature such as cancelled item, discount, surcharge, deposit or return, and gross amount), the
  :guilabel:`Amounts` tab (the amounts per :guilabel:`VAT Collectors` and per :guilabel:`Payment
  Instruments`), the :guilabel:`Report` tab (the content of a daily closing or report) and the
  :guilabel:`Printed Image` tab (the document as printed, when the log contains it).

A cancellation or a return is paired with its original document through its reference. If the
original arrives later (for example, in an older file imported afterwards), the pair is completed
then.

Filters: :guilabel:`Turnover`, :guilabel:`Invoices`, :guilabel:`Cancellations and Returns`,
:guilabel:`Daily Closings`, :guilabel:`Without Entry`, :guilabel:`Interrupted`, :guilabel:`Training
Mode` and :guilabel:`Date`; group by :guilabel:`Cash Register`, :guilabel:`Type`, :guilabel:`Fiscal
Day` or :guilabel:`Date`.

.. _localizations/hungary/cash-register-logs/days:

Fiscal days
===========

A fiscal day (*adóügyi nap*) of a cash register runs from the day opening to the daily closing
(*napi zárás*). It is the unit the turnover is checked and posted by. The documents are sorted into
fiscal days by the fiscal day number of the cash register; because the number restarts when the tax
control unit is replaced, a fiscal day is found by its number within a 15-day window. The
:guilabel:`Date` of a fiscal day is the date of its first sale, and it is the accounting date of its
entries.

:menuselection:`Accounting --> Cash Registers --> Fiscal Days` shows the days that are
:guilabel:`To Check`, :guilabel:`To Post` or :guilabel:`Open` by default (filters), with list, form
and pivot views (net turnover per month and cash register). Group by :guilabel:`Cash Register`,
:guilabel:`Status` or :guilabel:`Month`.

The fiscal day form shows:

- :guilabel:`Cash Register`, :guilabel:`Fiscal Day No.`, :guilabel:`Date`, the :guilabel:`Daily
  Closing` document, :guilabel:`Posting Mode` (the mode in force on the date of the day; it is fixed
  once the day has an accounting entry) and :guilabel:`Complete`;
- what the documents add up to (all gross): :guilabel:`Sales` (receipts and invoices),
  :guilabel:`Cancellations`, :guilabel:`Returns`, :guilabel:`Net Turnover` (sales less cancellations
  and returns) and :guilabel:`Of Which Invoiced`;
- what the daily closing says: :guilabel:`Turnover per Closing`, and the :guilabel:`Difference`
  (sales of the documents less the turnover of the daily closing; not zero when documents are
  missing or the files are damaged);
- the smart buttons :guilabel:`Sales` and :guilabel:`Entries`, and the :guilabel:`Documents` and
  :guilabel:`Accounting Entries` tabs.

.. screenshot:: finance-fl-hungary-opf-day-form
   :menu: Accounting ‣ Cash Registers ‣ Fiscal Days ‣ (fiscal day)
   :shows: Fiscal day form in the "To Check" status with the red issues banner (e.g., "The sales documents add up to ..., the daily closing says ..."), the blue remarks banner, the amounts group with "Turnover per Closing" and a non-zero "Difference", and the header buttons "Post Entries", "Delete Draft Entries" and "Refresh".
   :highlight: The issues banner and the "Difference" field (red frame).
   :data: Fiscal day "A12345678 / 0042", sales 152 300 Ft, turnover per closing 153 100 Ft, one draft entry.
   :module: l10n_hu_opf
   :notes: English UI, light theme, 1440px width, crop to the form sheet.

Statuses
--------

- :guilabel:`Open`: the daily closing has not arrived yet.
- :guilabel:`To Check`: closed, but something is missing or does not add up. A to-do *Cash register
  day to check* is scheduled for the :guilabel:`Responsible` of the cash register, with the issues;
  it is marked done automatically when the day leaves this status.
- :guilabel:`To Post`: complete; waiting for the entries to be created or posted.
- :guilabel:`Posted`: every entry of the day is posted, and no turnover document is left without an
  entry.
- :guilabel:`No Posting`: the cash register is in the :guilabel:`No Posting (Reconciliation Only)`
  mode and the day is complete. A closed day that does not add up is :guilabel:`To Check` in this
  mode too.

Checks
------

Every time documents reach a fiscal day, the day is checked. The red banner lists the **issues**:
what keeps the day from being complete and from being posted automatically.

- The daily closing has not arrived yet.
- Log files are missing inside the day, log files are unreadable, or NAV found errors in them.
- NAV never received some documents of the e-cash register (record counters).
- The document counter of an online cash register jumps inside the day.
- The sales documents do not add up to the turnover of the daily closing.
- The amounts per VAT collector of the sales, the cancellations or the returns differ from the
  figures of the daily closing, or the totals of the cancellations or the returns differ.
- The entries could not be created (for example, a VAT collector without income account or a payment
  instrument without account).
- With the Point of Sale reconciliation, the turnover reported to NAV differs from the turnover of
  the Point of Sale.

Differences up to half a forint are taken as calculation rounding. Deposit refunds (*göngyölegjegy*)
are accepted both among the returns and separately, because the daily closing of the cash register
models does not list them in the same way.

The blue banner lists the **remarks**, which do not block the posting: warnings of NAV on the files,
warnings of the files (for example, a different operator tax number), cancellations or returns whose
original document is not among the downloaded files, training mode documents left out, and a day
that was not posted automatically because an entry uses the unidentified payment account.

:guilabel:`Complete` is ticked when the day has no issue.

.. _localizations/hungary/cash-register-logs/posting-modes:

Posting modes
=============

The posting mode tells how the turnover of the cash registers is posted:

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Mode
     - What happens
   * - :guilabel:`One Entry per Daily Closing`
     - One entry per cash register and fiscal day, created when the daily closing arrives. If a late
       file adds documents to a day whose entry is still in draft, the entry is created again from
       all the documents.
   * - :guilabel:`One Entry per Document`
     - One entry for every receipt, cancellation and return, as they arrive, dated on the date of the
       document.
   * - :guilabel:`On Demand Only`
     - Nothing is created until it is asked for on the fiscal day, with :guilabel:`Create Daily Entry`
       or :guilabel:`Create Entries per Document`.
   * - :guilabel:`No Posting (Reconciliation Only)`
     - The data is downloaded and checked only, for a turnover that is already posted from another
       source, for example by the :ref:`Point of Sale <localizations/hungary/cash-register-logs/pos>`.

Each posting mode is **effective from a date**. Open :menuselection:`Accounting --> Cash Registers
--> Configuration --> Posting Modes` and add a line with :guilabel:`Effective From` (the first fiscal
day posted in this mode) and :guilabel:`Mode`:

- a line without :guilabel:`Cash Register` is the **company default**;
- a line with a :guilabel:`Cash Register` overrides the company default for that cash register (the
  lines of one cash register can also be added in its :guilabel:`Posting Mode History`). On such a
  line, :guilabel:`Company Default` returns the cash register to the company default from that date
  on. :guilabel:`Company Default` cannot be chosen on a line without cash register;
- only one line can start on the same date for the company and for each cash register.

Every fiscal day is posted in the mode in force on its own date. Without any line, the mode is
:guilabel:`On Demand Only`: nothing is posted until somebody decides how to work.

To change the way of working, add a line with the first day it applies to; do not change the old
lines. Days before that date, and every day that already has an entry, stay as they are. A day
without an entry takes the new mode the next time it is processed (when new documents arrive, at the
next scheduled run, or with :guilabel:`Refresh`). To post a day with draft entries in the new mode,
delete its draft entries first with :guilabel:`Delete Draft Entries`.

.. _localizations/hungary/cash-register-logs/auto-post:

Automatic posting
-----------------

Entries are created in **draft**. With :guilabel:`Post Automatically` enabled on the cash register
(disabled by default), the entries of a fiscal day are posted without waiting for a person, but only
when the day is complete: closed, no file missing, no file rejected by NAV, the documents add up to
the daily closing, and the day has no other issue. An entry that uses the unidentified payment account
is never posted automatically; the day stays :guilabel:`To Post` with a remark.

Every other day stays in draft: a day with issues is :guilabel:`To Check` and gets a to-do for the
responsible user.

.. _localizations/hungary/cash-register-logs/entries:

How the turnover is posted
==========================

The amounts of the cash register are gross. An entry is built from a set of documents (the whole
fiscal day, or a single document) in the journal of the cash register (or the company's
:guilabel:`Cash Register Journal`), on the date of the fiscal day (of the document in the
:guilabel:`One Entry per Document` mode). Its reference is the AP number and the fiscal day number
with the number of the daily closing, or the AP number and the document number.

- **Payment instruments**: each payment instrument of the documents is debited to its mapped
  account.
- **VAT collectors** of receipts: each VAT collector is credited to its income account, net of VAT,
  with the mapped sales tax; eYssen adds the tax line.
- **Invoices issued on the cash register** (simplified invoices and the invoices of e-cash
  registers): see :ref:`below <localizations/hungary/cash-register-logs/invoices>`. The entry
  credits the receivable of the customer instead of income.
- **Cancellations** (*sztornó*) and **returns** (*visszáru*): the same lines with the opposite sign.
- **Rounding**: a difference between the amount paid and the total of a document up to its cash
  rounding (at most a few forints), the forints lost when the net amount and the VAT are calculated
  back from the gross amount, and VAT collectors that do not add up to the total of the document go
  to the :guilabel:`Cash Rounding Account`.
- **Unidentified payment**: when a document does not tell how it was paid, or the paid amount is
  further from its total, the difference goes to the :guilabel:`Unidentified Payment Account`. The
  entry is then marked :guilabel:`Unidentified Cash Register Payment` and needs a review.

When the amounts of the documents cancel out (for example, an invoice and its cancellation on the
same day), no entry is created and the documents are marked as having nothing to post.

The journal entry form shows the :guilabel:`Cash Register Day`, the :guilabel:`Cash Register
Document` (for an entry of a single document) and :guilabel:`Unidentified Cash Register Payment`
below the :guilabel:`Reference`.

If an entry cannot be created (a missing journal, VAT collector mapping, payment instrument account,
rounding or unidentified payment account, or a missing customer on an invoice), the day gets the
issue *The entries could not be created: ...* and waits; it is tried again at the next processing
once the setting is completed.

.. _localizations/hungary/cash-register-logs/invoices:

Invoices issued on the cash register
------------------------------------

An invoice issued on the cash register becomes a draft **customer invoice** in the invoice journal of
the cash register (or the company's :guilabel:`Cash Register Invoice Journal`):

- it is numbered as on the cash register, and its invoice date, fulfillment date and due date are the
  date of the document; the origin is the AP number;
- the customer is found by the Hungarian tax number (or the EU VAT number) of the document, or is
  created from the customer data of the document;
- it has one line per VAT collector, net with the mapped tax, and a rounding line on the
  :guilabel:`Cash Rounding Account` if net and VAT recalculated per collector are a forint off the
  gross total;
- it is marked :guilabel:`No need to hand it over to the NAV!` with the reason *Issued and reported
  to NAV by cash register ...*: the cash register already reported it, so it is **never reported to
  NAV again**.

The cancellation or the return of an invoice becomes a **credit note** of the original invoice when
the original invoice is known in eYssen. Otherwise, it is posted against income, like a receipt.

When the entries of the day are posted, the invoices are posted first, then the turnover entries,
and the receivable lines of the entries are reconciled with the invoices they pay.

What is not posted
------------------

Documents in training mode and interrupted documents, cash movements (pay-in, pay-out), sales
accompanied by an invoice issued elsewhere (fuel card, health card), consumption summaries, day
openings, daily closings and reports are stored and shown only.

.. _localizations/hungary/cash-register-logs/mappings:

VAT collector and payment instrument mappings
=============================================

A cash register reports gross amounts per **VAT collector** (*forgalmi gyűjtő*) and per **payment
instrument**. Two tables translate them to accounting, in :menuselection:`Accounting --> Cash
Registers --> Configuration`:

- :guilabel:`VAT Collectors`: :guilabel:`Code`, :guilabel:`Description`, :guilabel:`Sales Tax` (the
  net amount and the VAT are calculated back with this tax) and :guilabel:`Income Account`. The codes
  `A` to `E` are the collectors of the online cash registers, the other codes (for example, `AAM`
  and `TAM`) those of the e-cash registers.
- :guilabel:`Payment Instruments`: :guilabel:`Payment Instrument` (:guilabel:`Cash (HUF)`,
  :guilabel:`Bank Card`, :guilabel:`Foreign Currency Cash`, :guilabel:`SZÉP Card`,
  :guilabel:`Instant Payment (AFR)`, :guilabel:`Health Fund` or :guilabel:`Other (Voucher,
  Coupon...)`) and :guilabel:`Account`: the account debited with the money taken in this way (the
  cash account of the shop, the card clearing account...).

A line with an empty :guilabel:`Cash Register` (*All cash registers*) is the company mapping; a line
with a cash register overrides it for that cash register only. The overrides can also be entered in
the :guilabel:`Account Overrides` tab of the cash register. A code or a payment instrument can be
mapped only once per company and per cash register.

A collector code is written in capitals without spaces. Online cash registers send a letter and two
digits (`C00`, `C01`...): the code `C` maps every C collector, the code `C01` only that one. The line
of the cash register wins over the company line, and the full code over its first letter.

.. _localizations/hungary/cash-register-logs/day-buttons:

Working on a fiscal day
=======================

The buttons of the fiscal day form:

- :guilabel:`Create Daily Entry` (:guilabel:`On Demand Only` mode, closed day): creates one entry for
  the whole day. An open day is refused: wait for the daily closing.
- :guilabel:`Create Entries per Document` (:guilabel:`On Demand Only` mode): creates one entry per
  document.
- :guilabel:`Post Entries`: posts the draft entries and invoices of the day and reconciles the
  invoices. Also available in the fiscal day list for the selected days.
- :guilabel:`Delete Draft Entries`: after a confirmation, deletes the draft entries and invoices of
  the day, so that they can be created again (for example, after a mapping was corrected, or in a new
  posting mode). It is refused while the day has posted entries: reset them to draft first.
- :guilabel:`Refresh`: checks the day again and runs its posting mode. Also available in the list.

.. _localizations/hungary/cash-register-logs/test-data:

Test data
=========

The NAV test system is not connected to real cash registers. In the test environment, an accounting
administrator can ask NAV to generate a sample set of files for an AP number, which can then be
downloaded like real data:

#. Go to :menuselection:`Accounting --> Cash Registers --> Configuration --> Generate Test Data at
   NAV`.
#. Enter the :guilabel:`AP Number` (any number works in the test system; `A12345678` by default) and
   keep :guilabel:`Download Right Away` enabled to create the cash register and download the
   generated files immediately.
#. Click :guilabel:`Generate`.

NAV keeps one set per AP number; if a set already exists, the message *NAV already holds a test set
for this AP number.* is displayed and the existing set is downloaded. When the company is connected
to the production environment, the dialog shows a warning and the :guilabel:`Generate` button is not
available.

.. _localizations/hungary/cash-register-logs/pos:

Point of Sale reconciliation
============================

When a cash register is driven by an eYssen Point of Sale, its turnover is already posted by the POS
sessions; posting it again from the NAV log would double the revenue. With the *Point of Sale* app
installed:

#. Open the cash register and select its :guilabel:`Point of Sale` in the :guilabel:`Posting` tab.
#. Add a :guilabel:`No Posting (Reconciliation Only)` line to its :guilabel:`Posting Mode History`.
   As long as the cash register is linked to a Point of Sale in another mode, the tab shows the
   warning that the same revenue is posted twice.

Each fiscal day of the cash register then shows the :guilabel:`POS Turnover` (the total of the paid,
posted and invoiced orders of the Point of Sale made between the first document and the daily
closing of the day), the number of :guilabel:`POS Orders` and the :guilabel:`Difference to POS` (the
net turnover reported to NAV less the POS turnover). When a closed day differs by more than half a
forint, the issue *The cash register reported ... to NAV, the Point of Sale has ... in ... order(s)
for the same period.* puts the day in :guilabel:`To Check`. The :guilabel:`Point of Sale` column is
available in the cash register list, the POS turnover and the difference in the fiscal day list.
