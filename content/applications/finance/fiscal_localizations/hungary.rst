:show-content:
:show-toc:

=======
Hungary
=======

The Hungarian localization covers invoicing according to the Hungarian VAT Act, real-time data
reporting to the :abbr:`NAV (Nemzeti Adó- és Vámhivatal, National Tax and Customs Administration)`
*Online Számla* system, the import of vendor bills from NAV, pro-forma and advance invoices, the VAT
return (through ÁNYK forms or the NAV eÁFA machine-to-machine interface), the Intrastat file, fixed
assets, the auditor data export of the Chamber of Hungarian Auditors (MKVK), the environmental
product fee (KVTD), the extended producer responsibility (EPR), EU OSS sales, the download and
posting of the cash register logs from NAV, the statutory financial statements with the e-beszámoló
export, the year-end closing and opening entries, and the official exchange rates of the Hungarian
National Bank (MNB).

.. _localizations/hungary/modules:

Modules
=======

Select :guilabel:`Hungary` as the country of the company (or choose the :guilabel:`Hungary` package
in :menuselection:`Accounting --> Configuration --> Settings --> Fiscal Localization`): the Hungarian
chart of accounts, journals, taxes and tax groups are loaded. The other features are switched on in
:menuselection:`Accounting --> Configuration --> Settings`. Only the first one is required for
invoicing; switch on the others according to the needs of the company.

.. list-table::
   :header-rows: 1
   :widths: 25 25 50

   * - Setting
     - Where
     - Description
   * - :guilabel:`Hungarian Invoicing and NAV Data Reporting`
     - :guilabel:`Hungarian Invoicing` block
     - Hungarian tax numbers on contacts, fulfillment date, corrective, aggregate and
       continuous-fulfillment invoices, customs tariff numbers, document layout, and the :doc:`NAV Online
       Számla data reporting <hungary/nav_online_invoice>`. Set per company; the basis of most features
       below.
   * - :guilabel:`Accounting Date by the Entered Date`
     - Same block, when the Hungarian invoicing is on
     - The :ref:`accounting date <localizations/hungary/accounting-date>` of an invoice follows the date
       entered on it.
   * - :guilabel:`Hungarian Fixed Assets`
     - Same block
     - :doc:`Hungarian fixed asset accounting <hungary/assets>`: rate-based depreciation, corporate tax
       depreciation, activation and disposal entries, protocols. Does not need the Hungarian invoicing.
   * - :guilabel:`Hungarian Intrastat`
     - Same block
     - File of the Hungarian :doc:`Intrastat <../accounting/reporting/intrastat>` reports 2010 (sales)
       and 2012 (purchases). Also installs the general Intrastat declaration.
   * - :guilabel:`CashBook`
     - Same block, when the Hungarian invoicing is on
     - :doc:`Data transfer to the external CashBook service <hungary/cashbook>`. Also installs the pro
       forma invoices.
   * - :guilabel:`Hungarian KVTD`
     - Same block
     - :doc:`Environmental product fee <hungary/kvtd>` (*környezetvédelmi termékdíj*): register, invoice
       clauses and quarterly summary.
   * - :guilabel:`Hungarian EPR`
     - Same block
     - :doc:`Extended producer responsibility <hungary/epr>` (*kiterjesztett gyártói felelősség*): KF codes
       on products, EPR register, invoice clauses and the quarterly OKIRkapu report.
   * - :guilabel:`ÁNYK Tax Returns`
     - Same block, when the Hungarian invoicing is on; one checkbox per year (:guilabel:`2024`,
       :guilabel:`2025`, :guilabel:`2026`)
     - :doc:`VAT return and EC recapitulative statement <hungary/vat_return>` of the year, exported as XML
       files that can be imported into ÁNYK.
   * - :guilabel:`eVAT Return (eÁFA)`
     - Same block
     - :doc:`VAT return through the NAV eÁFA machine-to-machine interface <hungary/evat>`.
   * - :guilabel:`Cash Register Logs (NAV)`
     - Same block
     - :doc:`Cash register logs <hungary/cash_register_logs>`: downloads the data of the online cash
       registers from NAV, checks the fiscal days and posts the turnover.
   * - :guilabel:`EKAER`
     - Same block
     - :doc:`EKAER notifications <../../inventory_and_mrp/inventory/shipping_receiving/ekaer>` from the
       transfers.
   * - :guilabel:`Continuous Supply on Subscriptions`
     - Same block, when the subscriptions are on
     - :ref:`Continuous fulfillment on subscription invoices <localizations/hungary/subscription>`.
   * - :guilabel:`Year-end Closing`
     - Same block
     - :doc:`Year-end closing and opening entries <hungary/year_closing>` and the lock dates of the closed
       year.
   * - :guilabel:`Annual Financial Statements`
     - Same block
     - :doc:`Statutory balance sheet and profit and loss account <hungary/financial_statements>` with the
       e-beszámoló export. Also installs the dynamic financial reports and the year-end closing.
   * - :guilabel:`Audit Data Export (MKVK)`
     - Same block
     - :doc:`General ledger data export for auditors <hungary/mkvk>`. Also installs the *Inventory* app.
   * - :guilabel:`Stocktaking in the Audit Export`
     - Same block, when the audit export is on
     - The inventory part of the :doc:`auditor export <hungary/mkvk>`.
   * - :guilabel:`Export for Infotéka Kontír`
     - Same block
     - :doc:`Bookkeeping file for Infotéka Kontír.NET <hungary/infoteka>`.
   * - :guilabel:`Bank Synchronization by bankszámlakivonat.hu`
     - Same block, when the bank synchronization is on
     - Transactions of Hungarian banks through the bankszámlakivonat.hu service; see
       :doc:`../accounting/bank/bank_synchronization`.
   * - :guilabel:`Utánvét Ellenőr`
     - Same block
     - Checks in the shared database of utanvet-ellenor.hu whether a customer of the eCommerce shop may
       choose cash on delivery. Also installs the *eCommerce* and *Inventory* apps.
   * - :guilabel:`Correction of Posted Invoices`
     - Same block
     - Only for administrators: changes the amounts and lines of posted invoices directly in the database,
       past every lock and check.
   * - :guilabel:`Pro Forma Invoices`
     - :guilabel:`Customer Invoices` block
     - :doc:`Pro-forma invoices <hungary/proforma>` (*díjbekérő*) and the invoices created from their
       payment.
   * - :guilabel:`Batch Bank Transfers`
     - :guilabel:`Accounting` block
     - :doc:`Batch bank transfers <../accounting/payments/batch_bank_transfers>`. For Hungarian companies the
       transfer file is generated in the format of the bank (UNG, PAY, Electra or CIB).
   * - :guilabel:`Bank Statement Import`
     - :guilabel:`Accounting` block
     - :doc:`Import of the transaction files <../accounting/bank/statement_import>` of CIB, K&H, MBH, OTP,
       Raiffeisen and Wise.
   * - :guilabel:`Currency Rate Live`
     - :guilabel:`Currencies` block
     - :ref:`Official MNB exchange rates <localizations/hungary/mnb>`.
   * - :guilabel:`EU Intra-community Distance Selling`
     - :guilabel:`Taxes` block
     - :doc:`EU One-Stop-Shop sales <hungary/oss>`.

The :guilabel:`Hungarian Invoicing` block is visible when the current company is Hungarian. A
:guilabel:`Hungarian Human Resources` block below it contains the Hungarian options of the
*Employees* app; see :doc:`../../hr/salary/hungary`.

.. screenshot:: finance-fl-hungary-invoicing-settings
   :menu: Accounting ‣ Configuration ‣ Settings
   :shows: The "Hungarian Invoicing" block with "Hungarian Invoicing and NAV Data Reporting" ticked and the other switches of the block below it ("Accounting Date by the Entered Date", "Hungarian Fixed Assets", "Hungarian Intrastat", "CashBook", "Hungarian KVTD", "Hungarian EPR", "ÁNYK Tax Returns" with the years, "eVAT Return (eÁFA)", …).
   :highlight: The "Hungarian Invoicing and NAV Data Reporting" switch (red frame).
   :data: Demo company "YourCompany HU" (country Hungary).
   :module: l10n_hu
   :notes: English UI, light theme, 1440px width, crop to the block.

.. warning::
   Switching off a feature can delete its data, for example the ÁNYK and eVAT returns or the EKAER
   notifications. Read the description under the switch first.

Some additions need no switch of their own when the Hungarian invoicing is on:

- With the *Point of Sale* app, a Hungarian company without a valid Hungarian tax number is reported
  as incomplete and cannot be selected in the Point of Sale when :guilabel:`Complete Customer Address`
  is ticked in :menuselection:`Point of Sale --> Configuration --> Settings`. To print the line *Not a
  fiscal document!* in the header of the receipts, tick :guilabel:`Not a Fiscal Document` in the
  :guilabel:`Bills & Receipts` section of the same settings. The :guilabel:`PoS Hungarian` option in the
  :guilabel:`More Features` section of these settings is ticked automatically.
- With :doc:`invoicing from delivery notes
  <../accounting/customer_invoices/invoice_from_delivery_notes>`, delivery notes of different days can
  only be invoiced on one invoice with an :ref:`aggregate invoice <localizations/hungary/aggregate>`
  agreement, and the fulfillment date of every invoice line is taken from its delivery note.
- With the :doc:`cash register <../accounting/bank/cash_register>`, the Hungarian tax number and group
  tax number of the partner are printed on payment receipts and cash vouchers.
- With the *eCommerce* app, the tax field of the checkout is labelled :guilabel:`Company tax number
  (for company purchases)`, and a customer in Hungary who enters a company name must give a domestic
  tax number, which is stored as the Hungarian :guilabel:`VAT Number` of the company. One company
  contact is kept per tax number: when a logged-in customer enters a number that already belongs to a
  company, the billing address is added to that company.

.. important::
   The standard :guilabel:`Hungary - E-invoicing` package cannot be used together with the Hungarian
   invoicing, because every invoice would be reported to NAV twice. If it is installed, uninstall it
   before you tick :guilabel:`Hungarian Invoicing and NAV Data Reporting`; otherwise the setting is
   refused.

.. _localizations/hungary/installation:

What changes when the Hungarian invoicing is switched on
--------------------------------------------------------

A company that selects the Hungarian chart of accounts gets, also without the Hungarian invoicing,
the journals `KI` (customer invoices), `BE` (vendor bills), `EGYEB` (miscellaneous), `ARFKU` (exchange
difference) and `CABA` (cash basis taxes), and 27% default sales and purchase taxes. The customer
invoice journal is secured with a hash (its entries are locked once posted) and uses a single number
sequence for invoices, corrective invoices and credit notes. The account `313` *Point of Sale
receivables* is the default receivable account of the Point of Sale.

When :guilabel:`Hungarian Invoicing and NAV Data Reporting` is ticked for the first company:

- The Hungarian language is activated, Hungary becomes a :guilabel:`Preferred` country (listed first
  in country selections), and the Hungarian counties, the largest Hungarian banks, the VTSZ numbers of
  domestic reverse charge goods and the extended tax report are loaded.
- The payment terms :guilabel:`Cash`, :guilabel:`Card`, :guilabel:`Advance payment`,
  :guilabel:`Wire transfer, 8 day` and :guilabel:`Wire transfer, 30 day`, and the cash rounding
  :guilabel:`Rounding to 5 HUF` are created. Existing payment terms without a :ref:`NAV payment method
  <localizations/hungary/payment-terms>` are set to :guilabel:`Other`: check them.
- The :ref:`NAV unit types <localizations/hungary/products>` of the common units of measure are filled
  in; every other unit is set to :guilabel:`Custom unit of measure name`.
- These general features are switched on for all users: :guilabel:`Cash Rounding`,
  :guilabel:`Contact Warning`, :guilabel:`Custom Fields`, :guilabel:`Payment Dates` and
  :guilabel:`Delete All Lines`.

Every Hungarian company with the setting also gets, once:

- :guilabel:`Verify VAT Numbers` (VIES) and tax rounding *globally*; with the *Sales* app, the default
  invoicing policy of the products of the company is *Delivered quantities*;
- the general settings the Hungarian rules build on, in the :guilabel:`Invoice Details` block:
  :guilabel:`Corrective Invoices`, :guilabel:`Credit Notes Keep the Dates and Terms`,
  :guilabel:`Bank Account by Currency`, :guilabel:`Keep Invoice Notes`, :guilabel:`Lock Line Data` and
  :guilabel:`Notes on Payment Terms`, and the automatic choice of the cash rounding.

These settings can be changed afterwards. The standard :guilabel:`Pro-Forma Invoice` option of the
*Sales* app is hidden for Hungarian companies (see :doc:`hungary/proforma`).

.. note::
   - A company that already uses another chart of accounts keeps that chart.
     Set the :ref:`NAV codes of its tax groups <localizations/hungary/taxes>` by hand.
   - When the setting is switched off for the last company, the Hungarian fields, menus and scheduled
     actions disappear, but the loaded data stays. A warning is shown if invoices still have to be
     reported to NAV.

.. _localizations/hungary/company:

Company
=======

Open :menuselection:`Settings --> Users & Companies --> Companies` and fill in the company's
address and the following fields, which replace the standard *Tax ID* field:

- :guilabel:`VAT Number`: the Hungarian tax number in the `12345678-1-12` format;
- :guilabel:`Group VAT Number`: for members of a VAT group only;
- :guilabel:`EU VAT Number`: the community tax number (for example, `HU12345678`);
- :guilabel:`Company ID`: the company registration number.

At least one bank account of the company must be recorded: a customer invoice cannot be confirmed
without a :guilabel:`Recipient Bank`. When the currency of an invoice or quotation changes, the first
company bank account in that currency is selected automatically.

.. screenshot:: finance-fl-hungary-company-form
   :menu: Settings ‣ Users & Companies ‣ Companies ‣ (company)
   :shows: Company form of a Hungarian company with the "VAT Number", "Group VAT Number" and "EU VAT Number" fields filled in, the "NAV Enable" toggle under "Company ID" and the "NAV Data Reporting" tab.
   :highlight: The three tax number fields (red frame).
   :data: Demo company "YourCompany HU", VAT Number "12345678-2-41", EU VAT Number "HU12345678", Budapest address.
   :module: l10n_hu
   :notes: English UI, light theme, 1440px width, crop to the form sheet. Use fictitious tax numbers.

.. _localizations/hungary/contacts:

Contacts
========

On the contact form of companies located in Hungary, the standard *Tax ID* field is replaced by:

- :guilabel:`VAT Number`: the Hungarian tax number (`12345678-1-23`). The format and the check digit
  are verified; an invalid number is marked with a red ✕ and a warning.
- :guilabel:`Group VAT Number`: filled in automatically for members of a VAT group. If NAV reports
  that the partner is a group member but the full group number is not known, the warning *The
  Partner is a Group VAT payer! The Group VAT number must be provided, otherwise no invoice can be
  issued!* is displayed.
- :guilabel:`EU VAT Number`: the community tax number, available for companies of any country.
- :guilabel:`Co. Reg. Num.`: the company registration number.
- :guilabel:`KATA Taxpayer`, :guilabel:`Sole Trader` and :guilabel:`Sole Trader Reg. Num.`:
  informative fields for small taxpayers and sole traders (contacts located in Hungary).

Query the taxpayer data from NAV
--------------------------------

When the :ref:`NAV data reporting <localizations/hungary/nav-settings>` is enabled, entering the
first eight digits of the :guilabel:`VAT Number` is enough: eYssen queries the taxpayer from NAV and

- completes the tax number with the VAT code and the county code, and fills in the
  :guilabel:`Group VAT Number` if the partner belongs to a VAT group;
- loads the taxpayer's short or full name (legal forms are abbreviated, e.g., *Kft.*, *Zrt.*);
- loads the ZIP code, city and street of the registered seat.

Click the refresh icon next to the field (:guilabel:`Check`) to repeat the query at any time. The
options :guilabel:`Loading Taxpayer Name`, :guilabel:`Keep the manually set partner name` and
:guilabel:`Keep the manually set partner address` in the :ref:`NAV settings
<localizations/hungary/nav-settings>` control what the query may overwrite.

If another contact without a parent company already uses the same tax number, the banner *Another
partner is already registered with this tax number!* is shown with a :guilabel:`View the other
partner` link.

.. screenshot:: finance-fl-hungary-contact-vat
   :menu: Contacts ‣ (company contact)
   :shows: Contact form of a Hungarian company with "VAT Number" filled in and the refresh ("Check") icon next to it, "Group VAT Number", "EU VAT Number", "Co. Reg. Num.", and the "KATA Taxpayer" and "Sole Trader" checkboxes.
   :highlight: The "VAT Number" field with the refresh icon (red frame).
   :data: Contact "Minta Kft.", Budapest; VAT Number "12345678-2-41".
   :module: l10n_hu
   :notes: English UI, light theme, 1440px width, crop to the upper part of the form. Use a fictitious tax number.

.. note::
   - The Hungarian tax number is shared with the child contacts of a company. On an *Invoice
     Address* contact, :guilabel:`Use as Company` (enabled by default) makes the invoice and the NAV
     data report use the tax number of the parent company.
   - The Hungarian :guilabel:`VAT Number` can only be recorded on company-type contacts.
   - When a company is created from an individual contact with the :guilabel:`Create company` button
     (for example, after a webshop order), its Hungarian tax number is kept on the new company. A
     domestic tax number (`12345678-1-23`, with or without the `HU` prefix) that was recorded in the
     EU VAT number field of a contact located in Hungary is moved to the :guilabel:`VAT Number` of the
     new company; `HU` followed by eight digits stays an EU VAT number. The new company opens after
     the creation.

Invoicing agreements
--------------------

In the :guilabel:`Accounting` tab of the contact, below :guilabel:`Fiscal Position`:

- :guilabel:`Aggregate Invoice Aggreement`: allows issuing :ref:`aggregate invoices
  <localizations/hungary/aggregate>` to the customer;
- :guilabel:`Electronic Invoice Aggreement`: the :ref:`invoice format
  <localizations/hungary/invoice-format>` of the customer's invoices defaults to *Electronic*.

.. _localizations/hungary/taxes:

Taxes, tax groups and fiscal positions
======================================

Tax groups
----------

The VAT data of the NAV report is taken from the **tax group** of the tax used on the invoice line.
Go to :menuselection:`Accounting --> Configuration --> Tax Groups` (the menu is visible without
:ref:`developer mode <developer-mode>` when the Hungarian invoicing is on) and check the :guilabel:`NAV` section
of each group:

- :guilabel:`Amount %`: the VAT rate of the group, computed from its Hungarian taxes (0 for
  reverse-charge, exempt and out-of-scope groups);
- :guilabel:`Reversed`: domestic reverse charge (*fordított adózás*);
- :guilabel:`VAT exemption case code`: `AAM`, `TAM`, `KBAET`, `KBAUK`, `EAM`, `NAM` or `Unknown`;
- :guilabel:`Outside the scope of VAT code`: `ATK`, `EUFAD37`, `EUFADE`, `EUE`, `HO` or `Unknown`;
- :guilabel:`VAT base and charged tax mismatch code`: `REFUNDABLE_VAT` or `NONREFUNDABLE_VAT`;
- :guilabel:`Margin scheme titles`: :guilabel:`Travel agencies`, :guilabel:`Second-hand goods`,
  :guilabel:`Works of art` or :guilabel:`Collector’s items and antiques`;
- :guilabel:`Legal Notes`: the reason text sent to NAV for exempt and out-of-scope items.

Only one of the four code fields can be set on a group.

.. important::
   Every product line of a customer invoice must carry **exactly one** tax, and the rate of the tax
   must equal the :guilabel:`Amount %` of its tax group; otherwise the invoice cannot be confirmed.
   Create one tax group per VAT rate.

.. screenshot:: finance-fl-hungary-tax-group
   :menu: Accounting ‣ Configuration ‣ Tax Groups ‣ (tax group)
   :shows: Tax group form with the "NAV" section ("Amount %", "Reversed", "Bi-Directional", the four NAV code fields, "Legal Notes") and the read-only "Taxes" list below.
   :highlight: The "NAV" section (red frame).
   :data: Tax group "27% VAT" with Amount % 27; taxes "27%" (sales) and "27%" (purchases).
   :module: l10n_hu
   :notes: English UI, light theme, 1440px width, crop to the form sheet.

Taxes
-----

The tax form (:menuselection:`Accounting --> Configuration --> Taxes`) contains three additional
options:

- :guilabel:`VTSZ is Required`: an invoice line with this tax can only be confirmed if a
  :ref:`customs tariff number (VTSZ) <localizations/hungary/products>` is set on the product
  (typically for domestic reverse-charge goods);
- :guilabel:`Aggregate invoice cannot be issued with this VAT rate` (sales taxes): the tax cannot be
  used on :ref:`aggregate invoices <localizations/hungary/aggregate>`;
- :guilabel:`Base % in the VAT return` (purchase taxes, default `100`): the percentage of the tax base
  taken into account in the :doc:`VAT return <hungary/vat_return>` and in the VAT analysis, for
  partially deductible VAT.

A :guilabel:`Note` tab is available for internal remarks.

Fiscal positions
----------------

The fiscal positions *Domestic*, *EU Individual*, *EU Company*, *Non-EU* and *Cash Basis Taxes* are
created with the chart of accounts. In the :guilabel:`Tax Mapping` tab, the :guilabel:`Tax Scope`
column (:guilabel:`Services` or :guilabel:`Goods`) restricts a mapping line to service or goods
products; leave it empty to apply the line to both.

.. note::
   A Hungarian customer is never mapped automatically to the *EU Company* fiscal position, even if
   an EU VAT number is recorded on the contact.

.. _localizations/hungary/payment-terms:

Payment terms and cash rounding
===============================

On the payment term form (:menuselection:`Accounting --> Configuration --> Payment Terms`):

- :guilabel:`NAV Payment Method`: the payment method reported to NAV: :guilabel:`Bank transfer`,
  :guilabel:`Cash`, :guilabel:`Bank card, credit card or other cash substitute`, :guilabel:`Voucher,
  bill of exchange or other money substitute` or :guilabel:`Other`. Transfer is reported if nothing is
  set.
- The term's description is printed as :guilabel:`Payment method` on the invoice (*Wire transfer* by
  default).
- :guilabel:`Detailed description on the Invoice`: if filled in, it replaces the *Payment
  Communication* paragraph of the printed invoice. Use `%(invoice)s` for the invoice number and
  `%(amount)s` for the amount.
- On the term lines (with the :guilabel:`Notes on Payment Terms` setting): :guilabel:`Invoice Note` (text of the installment on the invoice;
  placeholders `%(count)s`, `%(date)s`, `%(amount)s`), :guilabel:`Account Note` (label of the
  receivable journal item; placeholder `%(count)s`) and :guilabel:`Ignore in payment deadline` (the
  installment is skipped when the :guilabel:`Due Date` of the invoice is computed).

Cash rounding methods (:menuselection:`Accounting --> Configuration --> Cash Roundings`) can be
restricted with the :guilabel:`Payment Terms` and :guilabel:`Currency` fields (empty means *all*)
and ordered with the drag handle. On invoices, the first method matching the payment term and the
currency is selected automatically whenever the payment term or the currency changes. The method
:guilabel:`Rounding to 5 HUF` (for the :guilabel:`Cash` payment term in HUF) is created when the
Hungarian invoicing is switched on; set its :guilabel:`Profit Account` and :guilabel:`Loss Account` before using it.

.. _localizations/hungary/cash-rounded-collection:

The cash rounding of the payment term also applies to the amounts collected for a sales order, so
that the customer pays the rounded forint amount:

- the amount to collect on a **cash on delivery** shipment is the rounded running total of the
  delivered part of the order minus what was already collected, so partial shipments add up to the
  rounded order total;
- the :doc:`pro-forma invoices <hungary/proforma>` of an order may together reach the rounded order
  total (e.g., 5,400 HUF for an order of 5,399.85 HUF);
- on the final invoice of an order with advance invoices, the rounding line is set so that the
  invoice matches the rounded remainder of the order: an order paid in full in advance closes at
  zero. This applies to invoices in the company currency.

.. _localizations/hungary/products:

Products and units of measure
=============================

The :guilabel:`General Information` tab of the product form contains the statistical codes printed
under the invoice lines and sent to NAV:

- goods: :guilabel:`VTSZ` (customs tariff number) and :guilabel:`KN` (Combined Nomenclature);
- services: :guilabel:`SZJ`, :guilabel:`TESZOR` and :guilabel:`Intermediated Service by Default`
  (invoice lines of the product are marked as :ref:`intermediated service
  <localizations/hungary/intermediated>` automatically).

The code lists are maintained by administrators in :menuselection:`Accounting --> Configuration -->
VTSZ, KN, SZJ, TESZOR`, under :guilabel:`Customs tariff number (VTSZ)` and :guilabel:`Combined
Nomenclature (KN)`. The VTSZ numbers of the goods subject to domestic reverse charge (cereals,
oilseeds, steel products) are preloaded.

.. note::
   There is no menu for the SZJ and TESZOR lists; new codes can be created from the product form.

The NAV report requires a standard unit type for each unit of measure. Open
:menuselection:`Accounting --> Configuration --> Units Of Measure --> Units Of Measure Categories`
and check the :guilabel:`NAV volume unit types` column of the units, for example :guilabel:`Piece`,
:guilabel:`Kilogram`, :guilabel:`Hour` or :guilabel:`Pack`. A unit without a NAV type is set to
:guilabel:`Custom unit of measure name` and is reported with its own name.

.. _localizations/hungary/journals:

Journals
========

The following options are available in the :guilabel:`Journal Entries` tab of journals
(:menuselection:`Accounting --> Configuration --> Journals`):

- :guilabel:`Invoice Format` (all journals): :guilabel:`Paper-based` or :guilabel:`Electronic`
  default :ref:`format <localizations/hungary/invoice-format>` of the invoices of the journal.
- :guilabel:`Foreign VAT` (sales journals): see :ref:`invoicing under a foreign
  VAT registration <localizations/hungary/foreign-vat>`.
- :guilabel:`Hungarian Invoicing` (sales journals, when the NAV data reporting is enabled; visible
  in :ref:`developer mode <developer-mode>` only): see :ref:`journals for invoices issued in another
  system <localizations/hungary/external-journal>`.

.. _localizations/hungary/mnb:

MNB exchange rates
==================

Tick :guilabel:`Currency Rate Live` in the :guilabel:`Currencies` section of
:menuselection:`Accounting --> Configuration --> Settings` to update the exchange rates
:ref:`automatically <multi-currency/config-rates-auto>`. The :guilabel:`Provider` of a Hungarian
company is :guilabel:`Hungarian National Bank` by default; another provider that was chosen is not
overwritten. The official rates are stored with the date on which MNB published them, so no new rate is
created for weekends and bank holidays.

To load the rates of a past period, click :guilabel:`Load a date range`. A range longer than a year is
requested from MNB in yearly parts automatically.

.. tip::
   The rate used on a foreign-currency invoice is the rate of the :ref:`fulfillment date
   <localizations/hungary/fulfillment-date>`, or today's rate if the fulfillment date is in the
   future. Credit notes and corrective invoices use the rate of the original invoice.

.. toctree::
   :titlesonly:

   hungary/nav_online_invoice
   hungary/invoicing
   hungary/proforma
   hungary/vat_return
   hungary/evat
   hungary/accounting_tools
   hungary/financial_statements
   hungary/year_closing
   hungary/assets
   hungary/mkvk
   hungary/oss
   hungary/kvtd
   hungary/epr
   hungary/cash_register_logs
   hungary/infoteka
   hungary/cashbook
