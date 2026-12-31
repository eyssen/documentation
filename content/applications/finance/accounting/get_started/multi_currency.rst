=====================
Multi-currency system
=====================

eYssen allows you to issue invoices, receive bills, and record transactions in currencies other than
the main currency configured for your company. You can also set up bank accounts in other currencies
and run reports on your foreign currency activities.

.. seealso::
   - :doc:`../bank/foreign_currency`

.. _multi-currency/config:

Configuration
=============

.. _multi-currency/config-main-currency:

Main currency
-------------

The **main currency** is defined by default according to the company's country. You can change it by
going to :menuselection:`Accounting --> Configuration --> Settings`, and changing the currency in
the :guilabel:`Main Currency` setting of the :guilabel:`Currencies` section.

.. _multi-currency/config-enable:

Enable foreign currencies
-------------------------

Go to :menuselection:`Accounting --> Configuration --> Currencies`, and enable the currencies you
wish to use by toggling the :guilabel:`Active` button.

.. screenshot:: accounting-multi-currency-enable
   :menu: Accounting ‣ Configuration ‣ Currencies
   :shows: Currencies list with the "Active" toggle column; HUF, EUR and USD active.
   :highlight: The "Active" toggles (red frame).
   :data: Demo company "YourCompany HU".
   :module: base, account
   :notes: English UI, light theme, 1440px width.

.. _multi-currency/config-rates:

Currency rates
--------------

Manual update
~~~~~~~~~~~~~

To manually create and set a currency rate, go to :menuselection:`Accounting --> Configuration -->
Currencies`, click on the currency you wish to change the rate of, and under the :guilabel:`Rates`
tab, click :guilabel:`Add a line` to create a new rate.

.. screenshot:: accounting-multi-currency-manual-rate
   :menu: Accounting ‣ Configuration ‣ Currencies ‣ EUR ‣ Rates tab
   :shows: Currency form of EUR, "Rates" tab with the rate lines (Date, Unit per HUF, HUF per Unit) and the "Add a line" link.
   :highlight: "Add a line" (red frame).
   :data: Demo company "YourCompany HU" (HUF).
   :module: base, account
   :notes: English UI, light theme, 1440px width.

.. _multi-currency/config-rates-auto:
.. _multi-currency/config-rates-live:

Automatic update
~~~~~~~~~~~~~~~~

To retrieve the currency rates automatically from a web service, go to :menuselection:`Accounting
--> Configuration --> Settings`, enable :guilabel:`Currency Rate Live` in the :guilabel:`Currencies`
section, and :guilabel:`Save`. When at least two currencies are active, the :guilabel:`Automatic
Currency Rates` setting appears below :guilabel:`Main Currency`:

- :guilabel:`Provider`: :guilabel:`European Central Bank`, :guilabel:`Hungarian National Bank`,
  :guilabel:`National Bank of Romania (BNR)`, :guilabel:`xe.com` or :guilabel:`Central Bank of the
  United Arab Emirates`. The default depends on the fiscal country of the company (or the country of
  its address): the Hungarian National Bank for Hungary, the National Bank of Romania for Romania,
  xe.com for India, the UAE central bank for the United Arab Emirates and the European Central Bank
  for every other country. A provider that was chosen is never overwritten.
- :guilabel:`Interval`: :guilabel:`Manually` (the default), :guilabel:`Daily`, :guilabel:`Weekly` or
  :guilabel:`Monthly`.
- :guilabel:`Next Run`: the date of the next automatic update. The :icon:`fa-refresh`
  (:guilabel:`Update now`) button updates the rates immediately.
- :guilabel:`Last Rate Date`: the latest rate date stored for the company.

Each update, scheduled (*Currency: exchange rate update*, checked daily) or manual, loads the rates
of every day after the :guilabel:`Last Rate Date` up to today, so that days missed (for example,
while the server was stopped) are filled in. The first update loads the rates of the last seven days
at most. The rates are stored on the parent company with the
date the provider published them, and the provider is shown in the :guilabel:`Exchange Provider`
column of the currency's :guilabel:`Rates` tab.

A scheduled update does not replace a rate that was entered or corrected manually. :guilabel:`Update
now` also loads the rates of the :guilabel:`Last Rate Date` again and replaces manual rates of the
loaded days.

To load the rates of a past period, click :guilabel:`Load a date range`, set :guilabel:`From` and
:guilabel:`To`, tick :guilabel:`Overwrite existing rates` to replace the rates that already exist
for the same day and currency, and click :guilabel:`Load`. The European Central Bank, the Hungarian
National Bank and the National Bank of Romania can load a date range; xe.com and the UAE central
bank publish only their latest rates. The message *The provider did not return any rate for this
period.* is shown when no rate was received.

.. screenshot:: accounting-multi-currency-live-rates
   :menu: Accounting ‣ Configuration ‣ Settings
   :shows: "Currencies" section with the "Automatic Currency Rates" setting (Provider, Interval, Next Run with the refresh icon, Last Rate Date) and the "Load a date range" link; the "Load Exchange Rates" dialog open in front (From, To, Overwrite existing rates, Load).
   :highlight: The "Automatic Currency Rates" setting and the "Load a date range" link (red frame).
   :data: Demo company "YourCompany HU" with EUR and USD active; provider "Hungarian National Bank", interval "Daily".
   :module: currency_rate_live
   :notes: English UI, light theme, 1440px width, crop to the section and the dialog.

.. note::
   - The *MNB* rate provider for Hungarian companies is described in the Hungarian fiscal
     localization documentation: :ref:`localizations/hungary/mnb`.
   - The rate information and the :guilabel:`Fixed Currency Rate` field on invoices and bills are
     described in :ref:`multi-currency/fixed-rate`.

.. _multi-currency/config-exch-diff:

Exchange difference entries
---------------------------

eYssen automatically records exchange differences entries on dedicated accounts, in a dedicated
journal.

You can define which journal and accounts to use to **post exchange difference entries** by
going to :menuselection:`Accounting --> Configuration --> Settings`, and editing the
:guilabel:`Journal`, :guilabel:`Gain`, and :guilabel:`Loss` fields of the :guilabel:`Exchange
difference entries` setting in the :guilabel:`Default Accounts` section.

.. example::
   If you receive a payment for a customer invoice one month after it was issued, the exchange rate
   has likely changed since. Therefore, this fluctuation implies some profit or loss due to the
   exchange difference, which eYssen automatically records in the default **Exchange Difference**
   journal.

.. _multi-currency/config-coa:

Chart of accounts
-----------------

Each account can have a set currency. By doing so, all moves relevant to the account are forced to
have that account's currency.

To do so, go to :menuselection:`Accounting --> Configuration --> Chart of Accounts` and select a
currency in the field :guilabel:`Account Currency`. If left empty, all active currencies are handled
instead of just one.

.. _multi-currency/config-journals:

Journals
--------

If a currency is set on a **journal**, that journal only handles transactions in that currency.

To do so, go to :menuselection:`Accounting --> Configuration --> Journals`, open the journal you
want to edit, and select a currency in the field :guilabel:`Currency`.

.. screenshot:: accounting-multi-currency-journal-currency
   :menu: Accounting ‣ Configuration ‣ Journals ‣ (open a bank journal)
   :shows: Bank journal form with the "Currency" field set to EUR.
   :highlight: The "Currency" field (red frame).
   :data: Demo bank journal "Bank EUR".
   :module: account
   :notes: English UI, light theme, 1440px width, crop to the upper part of the form.

.. _multi-currency/mca:

Multi-currency accounting
=========================

.. _multi-currency/mca-documents:

Invoices, bills, and other documents
------------------------------------

For all documents, you can select the currency and journal to use for the transaction on the
document itself.

.. _multi-currency/fixed-rate:

Fixed currency rate
~~~~~~~~~~~~~~~~~~~

When :guilabel:`Currency Rate Live` is enabled, the invoice form displays the currency rate used
for the document and the date and provider of the applied rate below the journal. The rate
information is colored green if a rate of the relevant day is available, orange if the rate of the
previous day is used, and red if an older rate is used.

On vendor bills, refunds and receipts, the :guilabel:`Fixed Currency Rate` field allows you to
record the document at a given rate instead of the daily rate (e.g., the rate indicated on the
vendor's bill). A credit note created from a document with a fixed rate uses the same rate.

.. screenshot:: accounting-multi-currency-fixed-rate
   :menu: Accounting ‣ Vendors ‣ Bills ‣ (open a draft EUR bill)
   :shows: Draft vendor bill in EUR; below the Journal field, the currency rate information line and the "Fixed Currency Rate" field filled in.
   :highlight: The rate information and the "Fixed Currency Rate" field (red frame).
   :data: Demo company "YourCompany HU" (HUF); vendor bill in EUR with a fixed rate of 395.50.
   :module: account, currency_rate_live
   :notes: English UI, light theme, 1440px width, crop to the upper part of the form.

.. screenshot:: accounting-multi-currency-invoice-currency
   :menu: Accounting ‣ Customers ‣ Invoices ‣ New
   :shows: Draft invoice with the "Journal" and "Currency" fields (currency EUR).
   :highlight: The "Journal" and "Currency" fields (red frame).
   :data: Demo company "YourCompany HU"; invoice in EUR.
   :module: account
   :notes: English UI, light theme, 1440px width, crop to the upper part of the form.

.. _accounting/multi-currency/both-currencies:

Amounts in both currencies in lists
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To compare the amounts of invoices in both currencies, go to :menuselection:`Accounting -->
Configuration --> Settings`, enable :guilabel:`Both Currencies in Lists` in the :guilabel:`Invoice
Details` section, and :guilabel:`Save`. The setting is visible when several currencies are active.
The lists of invoices, bills, and credit notes then show the amounts in the currency of the document
and in the currency of the company, with a total for the company currency. The documents can also be
grouped by :guilabel:`Currency`.

.. _multi-currency/mca-payment:

Payment registration
--------------------

To register a payment in a currency other than your company's main currency, click on the
:guilabel:`Pay` button of your document and, in the pop-up window, select a **currency** next to the
:guilabel:`Amount` field.

.. screenshot:: accounting-multi-currency-register-payment
   :menu: Accounting ‣ Customers ‣ Invoices ‣ (open a posted EUR invoice) ‣ Pay
   :shows: "Pay" dialog with the Journal, Payment Method, Amount (with currency selector) and Payment Date fields.
   :highlight: The currency next to the Amount field (red frame).
   :data: Posted customer invoice in EUR.
   :module: account
   :notes: English UI, light theme, crop to the dialog.

.. _multi-currency/mca-statements:

Bank transactions
-----------------

When creating or importing bank transactions, the amount is in the journal's currency. To input
a **foreign currency**, select a currency in the :guilabel:`Foreign Currency` field. Once selected,
enter the :guilabel:`Amount` in the journal's currency and the amount in the foreign currency in the
:guilabel:`Amount in Currency` field.

.. screenshot:: accounting-multi-currency-transaction-foreign
   :menu: Accounting ‣ Accounting ‣ Bank and Cash ‣ Bank Statements ‣ (open a statement line)
   :shows: Bank transaction with the "Foreign Currency" (USD) and "Amount in Currency" fields filled in.
   :highlight: The "Foreign Currency" and "Amount in Currency" fields (red frame).
   :data: Demo bank journal in HUF; transaction of 100 USD.
   :module: account, om_account_accountant
   :notes: English UI, light theme, 1440px width.

When reconciling, eYssen displays both the foreign currency amount and the equivalent amount in your
company's main currency.

.. _multi-currency/mca-exch-entries:

Exchange rate journal entries
-----------------------------

To see **exchange difference journal entries**, go to :menuselection:`Accounting --> Accounting -->
Journals --> Miscellaneous`, or open the :guilabel:`Exchange Difference` journal from
:menuselection:`Accounting --> Configuration --> Journals`.

.. screenshot:: accounting-multi-currency-exchange-entry
   :menu: Accounting ‣ Accounting ‣ Journals ‣ Miscellaneous ‣ (open an exchange difference entry)
   :shows: Journal entry of the "Exchange Difference" journal with the receivable line and the exchange gain/loss line.
   :highlight: The journal items (red frame).
   :data: Exchange difference entry created by the payment of a EUR invoice.
   :module: account
   :notes: English UI, light theme, 1440px width.
