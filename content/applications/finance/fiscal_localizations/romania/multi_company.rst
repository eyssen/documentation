=====================================
Romanian and Hungarian companies
=====================================

The Hungarian and the Romanian localizations can be used in the same database,
together with companies of other countries (for example Spain). This page explains how the
companies coexist, and what to check before going live.

How eYssen decides that a company is Hungarian
==============================================

The Hungarian features (invoice layouts, NAV, *KVTD*, POS receipts, assets and so on) only apply to
a company if the :doc:`Hungarian invoicing <../hungary>` is enabled for it and the company is
considered Hungarian. eYssen checks, in this order:

#. the **fiscal country** of the company (:menuselection:`Accounting --> Configuration -->
   Settings`, :guilabel:`Taxes` section, :guilabel:`Fiscal Country`);
#. if it is empty, the **country of the registered office** of the company;
#. if both are empty, whether the company uses the Hungarian (`hu`) chart of accounts.

The Romanian features work the other way: they only apply to a company whose fiscal country is
Romania.

.. important::
   Set the fiscal country on every company. The address is only used as a fallback.

Effects on the Hungarian features
=================================

For a company that is not Hungarian:

- The Hungarian logic on invoices is skipped: the narration, the exchange rate note, the invoice
  appearance type, the electronic signature, the delivery date, the payment term details, the
  storno mirror, the NAV send and the foreign VAT journal rules.
- The Hungarian fiscal position checks and the goods/services tax mapping are skipped.
- The NAV export wizard does not apply.
- No *KVTD* lines are generated, and the fixed assets have no *TAO* board.
- The POS receipt does not show the *Not a fiscal document!* header.
- The :guilabel:`Cash Register Disabled` option (company setting, shown on the form of the cash
  journals for account managers) turns off the cash register. When the cash register is
  enabled together with the Romanian cash documents on an existing database, the option is ticked
  automatically for the non-Romanian companies that already have entries. Their cash journals work
  in the standard way. See :doc:`cash`.
- The default exchange rate provider is chosen from the fiscal country first, then from the address
  country. The MNB provider is only proposed for Hungarian companies (see :doc:`exchange_rates`).

Document layouts
================

The Hungarian layouts of the invoice, sales order, purchase order and portal are kept as they are
for Hungarian companies. The documents of the other companies are printed with the standard (*core*)
layout. If a print contains documents of Hungarian and non-Hungarian companies, each document uses
its own layout.

In the core layout, the Hungarian layout views and the customizations that extend them are
skipped. The Romanian mentions only apply to the core layout.

.. note::
   Custom views that extend the Hungarian layout templates, or that use an XPath on a node created
   by them, only apply to the Hungarian layout and are skipped in the core layout. A customization
   meant for the documents of all the companies must extend the standard template and must not
   depend on a Hungarian node.

Menus
=====

The Romanian menus are shown to the users who have the :guilabel:`Romanian Localization User`
group. It is granted automatically to the internal users who have access to a Romanian company, and
removed automatically (only if it was granted automatically) when they no longer have access.

.. caution::
   The menus are cached. After changing the fiscal country of a company, the menus are not
   refreshed immediately. Reload the page, or sign out and in again.

Checklist
=========

Before you start working with the companies, check the following points:

#. Each company has a fiscal country.
#. The fiscal country matches the chart of accounts and the address of the company. A Hungarian
   address with another fiscal country is only correct for a foreign VAT registration.
#. Users of the Romanian companies have the :guilabel:`Romanian Localization User` group, and the
   menus are reloaded.
#. A document of each company type (Hungarian, Romanian, other) is printed and checked.
#. A Hungarian partner invoiced from a Romanian company has a valid EU VAT number: the fiscal
   position detection of that company uses the standard VAT check, not the Hungarian rule.

.. seealso::
   - :doc:`../romania`
   - :doc:`../hungary`
