:show-content:
:show-toc:

=======
Romania
=======

The Romanian localization covers
invoicing according to the Fiscal Code, the exchange rates of the National Bank of Romania (BNR),
bank statement and cash documents, E-Factura for businesses and individuals, the declarations to the
ANAF (*D300*, *D390*, *D394*, *D101*, SAF-T *D406*), the annual financial statements, the mandatory
accounting registers, fixed assets and stock accounting.

The Romanian features only apply to the companies whose **fiscal country** is Romania, so the
localization can be installed in a database that also contains Hungarian or Spanish companies (see
:doc:`romania/multi_company`).

Configuration
=============

The Romanian :ref:`fiscal localization package <fiscal_localizations/packages>` contains the chart
of accounts, the taxes and the :guilabel:`NRC` (trade register number) field on contacts. The
connection to the *E-Factura* system is installed with it.

.. _localizations/romania/options:

Romanian features in the settings
---------------------------------

The other features are enabled one by one. Go to :menuselection:`Accounting --> Configuration -->
Settings` in a company whose fiscal country is Romania, scroll to the :guilabel:`Romanian
Accounting` section, tick the options you need, and :guilabel:`Save`. Enable :guilabel:`Romanian
Localization` first: most of the other options only appear with it. In the same way, the forms
appear when :guilabel:`ANAF Declarations` is enabled.

.. warning::
   Disabling an option uninstalls the feature and deletes its data. Disabling :guilabel:`Romanian
   Localization` removes the other Romanian features as well, except the import of bank statements.
   Disabling :guilabel:`ANAF Declarations` deletes all the declarations.

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Option
     - Description
   * - :guilabel:`Romanian Localization`
     - :doc:`Common features <romania/base>`: company settings, CNP, lookup of the contacts in the
       ANAF register, duplicate checks, legal holidays and working days, access to the Romanian
       menus. The :doc:`Romanian invoice layout <romania/invoicing>` is enabled with it, and the
       :ref:`check of the invoicing data in the Point of Sale <localizations/romania/pos-invoice>`
       follows the Romanian rules.
   * - :guilabel:`E-Factura Deadlines and Messages`
     - :doc:`B2C invoices, Law 88/2026, submission deadline, storno invoices, SPV messages and ANAF
       check <romania/e_factura>`.
   * - :guilabel:`Non-deductible VAT`
     - :doc:`Purchase taxes with a limited or no VAT deduction <romania/nondeductible_vat>`
       (article 298) and the fiscal position that applies them.
   * - :guilabel:`BNR Rate of the Invoice Date`
     - :doc:`Rate date rule of article 290 <romania/exchange_rates>` for the invoices in foreign
       currency. The live currency rates are enabled with it.
   * - :guilabel:`Cash Documents and Cash Book`
     - :doc:`Receipts, cash orders, cash register book and the cash limits <romania/cash>` of
       Law 70/2015. The full accounting and the cash register are enabled with it.
   * - :guilabel:`Statements of Romanian Banks`
     - :doc:`Import of the statements of the Romanian banks <romania/bank_statements>` (MT940 for
       BCR, BRD, ING, BT, Raiffeisen and UniCredit, CAMT.053, CSV) and recognition of the partners
       by IBAN or CUI.
   * - :guilabel:`Romanian Fixed Assets`
     - :doc:`Fixed assets <romania/fixed_assets>`: catalog of HG 2139/2004, linear, degressive and
       accelerated depreciation. The assets and depreciation are enabled with it.
   * - :guilabel:`Accounting Registers`
     - :doc:`Mandatory accounting registers <romania/statutory_registers>`. The dynamic financial
       reports are enabled with it.
   * - :guilabel:`Romanian Stock Accounting`
     - :doc:`Romanian perpetual inventory postings <romania/inventory>`. The Sales, Purchase and
       Inventory apps are installed with it.
   * - :guilabel:`Romanian Stock Documents`
     - :doc:`Stock documents and reports <romania/inventory>`: NIR, delivery note (*aviz*),
       consumption voucher, stock card (*fișa de magazie*), inventory list. Only shown with the
       stock accounting.
   * - :guilabel:`ANAF Declarations`
     - :doc:`Common framework of the declarations <romania/declarations>`: periods, versions, XML
       and XSD, validation with the ANAF *DUKIntegrator*, tax code catalogue.
   * - :guilabel:`VAT Return (D300)`
     - :doc:`VAT return <romania/d300>`, with the reconciliation with RO e-TVA. Disabling it also
       removes the D390 and the D394.
   * - :guilabel:`Recapitulative Statement (D390)`
     - :doc:`Recapitulative statement of the intra-Community operations <romania/d390>`. The VAT
       return is enabled with it.
   * - :guilabel:`Domestic Sales and Purchases (D394)`
     - :doc:`Informative statement of the domestic supplies and acquisitions <romania/d394>`. The
       VAT return is enabled with it.
   * - :guilabel:`SAF-T (D406)`
     - :doc:`SAF-T declaration D406 <romania/saft_d406>`, monthly or quarterly. The annual
       declaration of the fixed assets is added when the :guilabel:`Romanian Fixed Assets` are
       enabled, and the inventory declaration when the inventory valuation is used.
   * - :guilabel:`Romanian Financial Statements`
     - :doc:`Annual financial statements <romania/financial_statements>` (S1002 to S1005 and the
       half-year report S1027). The accounting registers are enabled with it. Disabling it also
       removes the D101.
   * - :guilabel:`Profit Tax Return (D101)`
     - :doc:`Annual profit tax return and micro-enterprise tax <romania/d101>`. The financial
       statements are enabled with it.

.. _localizations/romania/modules:

Additional modules
------------------

The following features are not in the settings. :ref:`Install <general/install>` them from the
:guilabel:`Apps` menu:

- :guilabel:`Romania - Synchronize E-Factura`: imports the vendor bills received in the SPV into a
  purchase journal;
- :guilabel:`Romania - E-Transport`: declares transports of goods to the ANAF e-Transport system
  from delivery orders and receipts (UIT code);
- :guilabel:`Romania - CPV Code`: adds the CPV (Common Procurement Vocabulary) code to products,
  required on some E-Factura lines.

.. seealso::
   :doc:`Documentation on e-invoicing’s legality and compliance in Romania
   <../accounting/customer_invoices/electronic_invoicing/romania>`

.. _localizations/romania/company:

Company
-------

In :menuselection:`Settings --> General Settings --> Companies --> Update Info`, fill in the
company's :guilabel:`Tax ID` (CUI, with the `RO` prefix for VAT-registered companies) and, in the
company's contact form, the :guilabel:`NRC` (*Număr de ordine în Registrul Comerțului*).

The features of the :guilabel:`Romanian Accounting` section are only active when the
:guilabel:`Fiscal Country` of the company, in the :guilabel:`Taxes` section of
:menuselection:`Accounting --> Configuration --> Settings`, is Romania. The other options of the
company, such as the VAT on collection system and the share capital, are in the :ref:`Romanian
Localization settings <localizations/romania/base-settings>`.

.. _localizations/romania/efactura:

E-Factura
=========

The standard integration described in this section sends the invoices to the ANAF *SPV* and
receives the vendor bills. The :doc:`rules that Romanian companies add to it <romania/e_factura>`
(invoices to individuals and Law 88/2026, submission deadline, storno invoices, SPV messages) are
enabled with the :guilabel:`E-Factura Deadlines and Messages` option.

.. _localizations/romania/efactura-spv:

Connection to the SPV
---------------------

eYssen sends the invoices to the ANAF *Spațiul Privat Virtual* (SPV) with the company's own OAuth
credentials. In :menuselection:`Accounting --> Configuration --> Settings --> Romanian E-Factura`:

#. Register an application on the ANAF developer portal with the :guilabel:`Callback URL` shown in
   the settings block, and copy the resulting :guilabel:`Client ID` and :guilabel:`Client Secret`
   into the corresponding fields.
#. Keep :guilabel:`Use Test Environment` enabled while testing; disable it for production.
#. Insert the digital signature USB token, click :guilabel:`Generate Token` and log in to ANAF. The
   :guilabel:`Access Token` and :guilabel:`Refresh Token` and their expiry dates are then filled in
   automatically; the token is refreshed by a scheduled action before it expires.

.. screenshot:: finance-fl-romania-efactura-settings
   :menu: Accounting ‣ Configuration ‣ Settings ‣ Romanian E-Factura
   :shows: The "Romanian E-Factura" settings block with the Callback URL, "Client ID", "Client Secret", the "Generate Token" button, the access/refresh token expiry dates and the "Use Test Environment" checkbox.
   :highlight: The "Generate Token" button.
   :data: Demo company "YourCompany RO", Romanian localization installed; test environment, throw-away credentials.
   :module: l10n_ro_edi
   :notes: English UI, light theme, 1440px width; use a throw-away secret.

Sending invoices
----------------

Once an invoice is posted, open :guilabel:`Send & Print` and keep the :guilabel:`Send E-Factura to
SPV` option enabled: the CIUS-RO XML is generated, attached to the invoice and uploaded to the
SPV. The :guilabel:`E-Factura Status` field of the invoice then shows :guilabel:`Sent`; click
:guilabel:`Fetch status` on the line of the :guilabel:`E-Factura` tab to retrieve the ANAF answer,
which sets the status to :guilabel:`Validated` (a failed document is listed as :guilabel:`Error` in
the tab). The validated document can be downloaded with :guilabel:`Download` in the
:guilabel:`E-Factura` tab of the invoice, and errors are logged in the chatter.

With the :guilabel:`E-Factura Deadlines and Messages` option, the invoices to individuals are
reported as well, the invoices that are late are followed with reminders, and the messages of the
SPV are stored: see :doc:`romania/e_factura`.

.. screenshot:: finance-fl-romania-efactura-invoice
   :menu: Accounting ‣ Customers ‣ Invoices ‣ (a sent invoice) ‣ E-Factura tab
   :shows: A posted customer invoice with the "E-Factura Status" field showing "Validated", the "Fetch status" button and the E-Factura tab listing the sent document with its index and the "Download" button.
   :highlight: The "E-Factura Status" field.
   :data: Demo company "YourCompany RO", invoice INV/2025/00003 validated in the test SPV.
   :module: l10n_ro_edi
   :notes: English UI, light theme, 1440px width.

Receiving vendor bills
----------------------

With the *Romania - Synchronize E-Factura* module, select the purchase journal in
:guilabel:`Import Vendor Bills in` in the same settings block. The scheduled action
:guilabel:`E-Factura: Synchronize with ANAF` then downloads the invoices addressed to the company in
the SPV and creates draft vendor bills from them in that journal.

E-Transport
===========

The *Romania - E-Transport* module declares the transport of goods to the ANAF e-Transport system
directly from the transfer. On a delivery order or receipt, the :guilabel:`eTransport` tab holds the
required data: operation type and scope, :guilabel:`Vehicle Number` (and trailers), the start and
end location types, border crossing point or customs office where applicable, and the carrier's
partner set on the delivery method. Click :guilabel:`Send eTransport` to obtain the :guilabel:`UIT`
code (listed in the :guilabel:`eTransport Documents` tab), :guilabel:`Fetch Status` to update the
:guilabel:`eTransport Status`, and :guilabel:`Amend eTransport` to send a correction. The UIT is
printed on the delivery slip.

.. screenshot:: finance-fl-romania-etransport-picking
   :menu: Inventory ‣ Operations ‣ Deliveries ‣ (a delivery order) ‣ eTransport tab
   :shows: A validated delivery order with the "Send eTransport" and "Fetch Status" buttons in the header and the eTransport tab: operation type, vehicle number, start/end location types and the returned "UIT" code with the "eTransport Status" = Validated.
   :highlight: The "UIT" field.
   :data: Demo company "YourCompany RO", delivery WH/OUT/00012, vehicle B123ABC.
   :module: l10n_ro_edi_stock
   :notes: English UI, light theme, 1440px width.

CPV codes
=========

The *Romania - CPV Code* module adds a :guilabel:`CPV Code` field to the product form (Invoicing
tab). Set it on the products sold to public institutions, so that the code is included
in the E-Factura lines when required.

.. toctree::
   :titlesonly:

   romania/base
   romania/invoicing
   romania/nondeductible_vat
   romania/exchange_rates
   romania/bank_statements
   romania/cash
   romania/e_factura
   romania/declarations
   romania/d300
   romania/d390
   romania/d394
   romania/d101
   romania/financial_statements
   romania/saft_d406
   romania/statutory_registers
   romania/fixed_assets
   romania/inventory
   romania/multi_company
