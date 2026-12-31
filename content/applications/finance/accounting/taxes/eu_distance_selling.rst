===================================
EU intra-community distance selling
===================================

EU intra-community distance selling involves the cross-border trade of goods and services from
vendors registered for VAT purposes to individuals (B2C) located in a European Union member state.
The transaction is conducted remotely, typically through online platforms, mail orders, telephone,
or other means of communication.

EU intra-community distance selling is subject to specific VAT rules and regulations. The vendor
must charge VAT per the VAT rate applicable in the buyer's country.

.. note::
   This remains applicable even if the vendor is located outside of the European Union.

Configuration
=============

The **EU Intra-community Distance Selling** feature helps you comply with this regulation by
creating and configuring new **fiscal positions** and **taxes** based on your company's country. To
enable it, go to :menuselection:`Accounting --> Configuration --> Settings`, tick
:guilabel:`EU Intra-community Distance Selling` in the :guilabel:`Taxes` section, and
:guilabel:`Save`.

.. screenshot:: accounting-taxes-eu-distance-selling-setting
   :menu: Accounting ‣ Configuration ‣ Settings
   :shows: "Taxes" section; "EU Intra-community Distance Selling" setting enabled, with the "Refresh tax mapping" button below it.
   :highlight: The setting block (red frame).
   :data: Demo company "YourCompany HU".
   :module: account, l10n_eu_oss
   :notes: English UI, light theme, 1440px width, crop to the setting.

.. tip::
   Whenever you add or modify taxes, you can automatically update your fiscal positions. To do so,
   go to :menuselection:`Accounting --> Configuration --> Settings`, and in the :guilabel:`EU
   Intra-community Distance Selling` setting of the :guilabel:`Taxes` section, click
   :guilabel:`Refresh tax mapping`.

.. note::
   We highly recommend checking that the proposed mapping is suitable for the products and services
   you sell before using it.

.. seealso::
   - :doc:`../taxes`
   - :doc:`../../fiscal_localizations`
   - :doc:`fiscal_positions`

One-Stop Shop (OSS)
===================

The :abbr:`OSS (One-Stop Shop)` system introduced by the European Union simplifies VAT collection
for **cross-border** sales of goods and services. It primarily applies to business-to-consumer
**(B2C)** cases. With the OSS, businesses can register for VAT in their home country and use a
single online portal to handle VAT obligations for their sales within the EU. There are **two
primary schemes**: the **Union OSS** scheme for cross-border services and the **Import OSS** scheme
for goods valued at or below €150.

The taxes created by the feature are linked to the **OSS tax grids**, so the OSS amounts can be
retrieved from the journal items and the tax reports of your country's fiscal localization.

.. _accounting/taxes/oss-journals:

OSS journals and report
-----------------------

You can keep the OSS invoices in journals of their own and get the figures of the quarterly OSS
return. Go to :menuselection:`Accounting --> Configuration --> Settings` and, in the :guilabel:`EU
Intra-community Distance Selling` setting, tick :guilabel:`OSS Journals and Report` and
:guilabel:`Save`. Then:

#. Tick :guilabel:`Company registered in the EU One Stop Shop` in the same setting, and
   :guilabel:`Save`.
#. Create a sales journal for the OSS invoices, open its :guilabel:`Journal Entries` tab, and tick
   :guilabel:`EU OSS Journal` in the :guilabel:`One Stop Shop` section.
#. Create the OSS invoices in this journal. They get the OSS fiscal position of the country of the
   delivery address, or of the customer if there is no delivery address.

When an invoice is confirmed, eYssen checks the journal: OSS taxes are only accepted in an OSS
journal, an OSS journal only accepts OSS taxes, and the two kinds of taxes cannot be mixed on one
invoice.

To get the figures of the return, go to :menuselection:`Accounting --> Reporting --> EU OSS Report`,
select the :guilabel:`Year` and the :guilabel:`Quarter`, and click :guilabel:`Generate Report`. The
report lists the tax base and the VAT amount of the posted invoices and credit notes of the OSS
journals per country, type (goods or services), and VAT rate. The amounts are in euros, converted at
the rate of the last day of the quarter. OSS invoices whose fiscal position has no country are not
in the figures; they are listed in a warning.

.. note::
   - The figures have to be entered on the OSS portal of your country.
   - For Hungarian companies, see also :doc:`../../fiscal_localizations/hungary/oss`.

.. _accounting/taxes/eu-distance-sales-oca:

EU Distance Sales (OCA)
=======================

:guilabel:`EU Distance Sales (OCA)`, in the :guilabel:`Taxes` section of the settings, is another
way to create the taxes and fiscal positions of the other EU countries for the One-Stop Shop. The
Spanish :doc:`tax declarations <../../fiscal_localizations/spain/aeat_declarations>` use this
feature for the OSS, and enable it when needed.

With this feature, the :guilabel:`Fiscal Position Type` of a contact (:guilabel:`End customer (B2C)`
or :guilabel:`Company (B2B)`) is also taken into account: if it is set, only the fiscal positions
with the same :guilabel:`Type` are detected automatically for the contact. The fiscal positions
created for the OSS are of the :guilabel:`End customer (B2C)` type. The default for new contacts is
set in the :guilabel:`Default Partner Fiscal Position Type` field of the company.

.. important::
   The two features cannot be used together. :guilabel:`EU Distance Sales (OCA)` is not shown while
   :guilabel:`EU Intra-community Distance Selling` is enabled.

.. seealso::
   - `European Commission: OSS | Taxation and Customs Union
     <https://ec.europa.eu/taxation_customs/business/vat/oss_en>`_
