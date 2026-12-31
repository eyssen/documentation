==================
BNR exchange rates
==================

The reference exchange rates of the *Banca Națională a României* (BNR, National Bank of Romania) are
loaded by the :ref:`automatic currency rate update <multi-currency/config-rates-auto>`. In addition,
eYssen can apply the rule of article 290 of the Fiscal Code to the rate of foreign-currency
invoices.

To enable the rule, go to :menuselection:`Accounting --> Configuration --> Settings`, tick
:guilabel:`BNR Rate of the Invoice Date` in the :guilabel:`Romanian Accounting` section, and
:guilabel:`Save`. The automatic currency rate update is enabled with it. If you only need the rates,
enable :guilabel:`Currency Rate Live` in the :guilabel:`Currencies` section instead.

.. _localizations/romania/bnr-provider:

BNR as the rate provider
========================

Go to :menuselection:`Accounting --> Configuration --> Settings` and, in the :guilabel:`Automatic
Currency Rates` setting (displayed when the :guilabel:`Multi-Currencies` option is enabled), select
:guilabel:`National Bank of Romania (BNR)` in the :guilabel:`Provider` field. Set the
:guilabel:`Interval`, then click :icon:`fa-refresh` :guilabel:`(Update now)` to update the rates
immediately. For all the options, see :ref:`multi-currency/config-rates-auto`.

The rates are stored with their **publication date**. On weekends and bank holidays BNR publishes
nothing, so no new rate is created for those days. The rates that BNR quotes per several units of a
currency (for example 100 HUF or 100 JPY) are converted to the rate of one unit. If the currency of
the company is not the RON, the rates are converted through the RON.

Default provider by country
---------------------------

The default provider of a company depends on its **fiscal country** (or on the country of its
address if the fiscal country is not set). It is only a default: a provider that you chose is
never overwritten.

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Fiscal country
     - Default provider
   * - Romania
     - :guilabel:`National Bank of Romania (BNR)`
   * - Hungary
     - :guilabel:`Hungarian National Bank`
   * - Other countries
     - :guilabel:`European Central Bank`, except in India (:guilabel:`xe.com`) and the United Arab
       Emirates (:guilabel:`Central Bank of the United Arab Emirates`)

Loading the historical rates
----------------------------

Click :guilabel:`Load a date range` in the :guilabel:`Automatic Currency Rates` setting, then fill
in the :guilabel:`Load Exchange Rates` dialog:

#. Set :guilabel:`From` and :guilabel:`To`.
#. Tick :guilabel:`Overwrite existing rates` to replace the rates that already exist for the same
   day and the same currency. Otherwise, the existing rates are kept.
#. Click :guilabel:`Load`.

The rates of BNR are available from 2005. They are stored for the main company of the group (the
branches share them) and dated with the publication date.

.. _localizations/romania/rate-date-rule:

Rate of foreign-currency invoices (article 290)
===============================================

According to article 290 of the Fiscal Code, the taxable amount of an invoice in a foreign
currency is converted into lei with the last exchange rate communicated by BNR **before** the day
on which the VAT becomes chargeable (article 282): the delivery date, or the invoice date if the
invoice is issued earlier. BNR publishes its rates around 13:00, and the rate published on day D
applies to the operations of day D+1.

The :guilabel:`Invoice exchange rate date (Romania)` setting (displayed for Romanian companies
when the :guilabel:`Multi-Currencies` option is enabled) offers two rules:

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Option
     - Rate used on the invoice
   * - :guilabel:`Last rate published before the VAT chargeable date` (default)
     - The rate dated on or before the day **preceding** the chargeable date. The chargeable date
       is the :guilabel:`Delivery Date` of the invoice if it is set and earlier than the invoice
       date, otherwise the invoice date.
   * - :guilabel:`Rate of the invoice date (standard)`
     - The standard behavior: the rate of the invoice date.

For example, with the default rule, an invoice dated Tuesday uses the rate published on Monday,
and an invoice dated Monday uses the rate published on the previous Friday, since BNR publishes
nothing on weekends.

The rule applies to the invoices, credit notes and receipts of Romanian companies, and the date
used to find the rate is the :guilabel:`Exchange rate date` printed on the :doc:`invoice
<invoicing>`.

.. important::
   The rule finds the rate among the rates stored in the database. To get the exact BNR rate for
   an invoice, make sure that the rates of the previous days have been loaded: keep the automatic
   update enabled with a daily :guilabel:`Interval`, and use :guilabel:`Load a date range` to fill
   gaps or to load the rates before the first update.

.. seealso::
   - :doc:`invoicing`
   - :doc:`../romania`
