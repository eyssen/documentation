=============================
Invoicing from delivery notes
=============================

The *Invoicing from Stock Picking* (`eyssen_stock_picking_invoice`) module allows invoicing
validated delivery orders (and billing validated receipts) directly, and keeps track of the
invoiced quantities of each transfer.

.. note::
   The module installs the delivery note modules it relies on (e.g., `eyssen_stock_deliveryslip`,
   `eyssen_stock_priced_delivery_note`) and the toolbar above the invoice lines
   (`account_invoice_line_toolbar`), as well as the *Sales* and *Inventory* apps. It does not
   require the Hungarian localization. When the
   Hungarian localization is installed, the *Invoicing from Stock Picking - Hungary* module
   (`eyssen_stock_picking_invoice_l10n_hu`) is installed automatically and adds the :ref:`Hungarian
   rules <accounting/invoice-from-delivery/hungary>` described below.

.. _accounting/invoice-from-delivery/status:

Invoice status of transfers
===========================

Validated transfers have an :guilabel:`Invoice Status`, computed from the quantities of the
transfer and the quantities already invoiced:

- :guilabel:`Not invoiced`: nothing has been invoiced yet.
- :guilabel:`To Invoice`: the transfer is partially invoiced.
- :guilabel:`Fully Invoiced`: all the quantities are invoiced.
- :guilabel:`Over Invoiced`: more than the transferred quantities are invoiced.
- :guilabel:`No need to invoice`: the transfer must not be invoiced.

The :guilabel:`Invoice Status` is displayed on the transfer form and in the list of transfers. Use
the :guilabel:`To be Invoice` filter to list the transfers still to invoice, or group the transfers
by :guilabel:`Invoice State`. On the transfer form, the :guilabel:`Invoiced` column of the
operations shows the invoiced quantity of each product (green: fully invoiced, orange: not invoiced,
blue: partially invoiced, red: over invoiced).

To exclude a transfer from invoicing, open its :guilabel:`Additional Info` tab and, in the
:guilabel:`Invoicing` section, tick :guilabel:`No need to invoice` and enter the
:guilabel:`Reason`. Only users with the :guilabel:`Advisor` accounting access right can change this
option.

For receipts, the vendor's delivery note number can be recorded in the :guilabel:`Partner Delivery
Note Number` field.

.. screenshot:: accounting-invoice-from-delivery-picking
   :menu: Inventory ‣ Operations ‣ Deliveries ‣ (open a validated delivery order)
   :shows: Validated delivery order with the "Invoicing" button in the header, the "Invoice Status" field ("Not invoiced"), and the "Invoiced" column in the Operations tab.
   :highlight: The "Invoicing" button, the "Invoice Status" field and the "Invoiced" column (red frames).
   :data: Demo company "YourCompany HU"; delivery order WH/OUT/00012 of 10 units, validated.
   :module: eyssen_stock_picking_invoice
   :notes: English UI, light theme, 1440px width.

.. _accounting/invoice-from-delivery/from-transfer:

Invoicing from the transfers
============================

To create an invoice (or a vendor bill for receipts) from transfers:

- open a validated transfer and click :guilabel:`Invoicing`; or
- select several validated transfers in the list view, and click :menuselection:`Actions -->
  Invoicing`.

A draft invoice is created with the not yet invoiced quantities. The accounting date and delivery
date are set to the latest delivery date of the transfers (the validation date for deliveries, the
recorded delivery date for receipts). The unit prices come from the stock moves or, if not set, from
the sales order lines.

The following conditions must be met to invoice several transfers together:

- the transfers belong to the same partner and use the same currency;
- the transfers are validated (:guilabel:`Done`);
- the delivery dates are in the same month.

.. _accounting/invoice-from-delivery/from-invoice:

Adding delivery notes to an invoice
===================================

On a draft invoice or bill with a selected partner, click :guilabel:`Add Products from Delivery
Notes` above the invoice lines. In the :guilabel:`Selection of Delivery Notes` window, select the
validated transfers that are not yet fully invoiced, and click :guilabel:`Loading Items`. The not yet
invoiced quantities are added to the invoice lines. Quantities of transfers in the opposite
direction (e.g., a customer return on a customer invoice) are added with a negative sign.

The accounting date and delivery date of the invoice are updated to the latest delivery date of the
loaded transfers, except on a credit note created by reversing an invoice, which keeps the date of the
original invoice.

The invoice lines display the related :guilabel:`Delivery Note` and an indicator showing whether the
line is fully delivered.

.. screenshot:: accounting-invoice-from-delivery-wizard
   :menu: Accounting ‣ Customers ‣ Invoices ‣ (open a draft invoice) ‣ Add Products from Delivery Notes
   :shows: "Selection of Delivery Notes" dialog listing two validated delivery orders of the customer (Reference, Source and Destination Location, Contact, Source Document), with the "Loading Items" button.
   :highlight: The "Loading Items" button (red frame).
   :data: Demo customer with two validated, not invoiced delivery orders.
   :module: eyssen_stock_picking_invoice
   :notes: English UI, light theme, crop to the dialog.

.. _accounting/invoice-from-delivery/options:

Invoicing options
=================

Delivery notes on the printed invoice
-------------------------------------

To print the delivery note numbers on the invoices, go to :menuselection:`Accounting -->
Configuration --> Settings`, enable :guilabel:`Display Delivery Notes on Invoices` in the
:guilabel:`Customer Invoices` section, and :guilabel:`Save`. The option is set per company. The
number of the delivery note(s) of each invoice line (and the partner's delivery note number, if
recorded) is then printed under the description of the line, as *Delivery Note: ...*.

Prevent invoicing undelivered quantities
----------------------------------------

To make sure a product is never invoiced to a customer before it is delivered, open the product
form and, in the :guilabel:`Accounting` tab, enable :guilabel:`Prevent Invoicing of Undelivered
Quantity`.

When a customer invoice is posted, its lines of such products that are linked to a sales order line
are checked: the quantity invoiced on the sales order line (posted invoices minus posted credit
notes, in the unit of measure of the sales order) must not exceed its delivered quantity.
Otherwise, the invoice is not posted and the message *The following products cannot be invoiced
above their delivered quantity* lists the products with the invoiced and the delivered quantities.
Credit notes, down payments and invoice lines without a sales order line are not checked.

.. _accounting/invoice-from-delivery/hungary:

Hungarian rules
===============

When the Hungarian localization is installed, the following rules also apply:

- Transfers with different delivery dates can only be invoiced together if the partner has an
  **aggregate invoice agreement** (:guilabel:`Aggregate Invoice Agreement`); the invoice is then
  marked as an aggregate invoice.
- Each invoice line keeps the delivery date of its transfer as its own fulfillment date, and the
  fulfillment dates of the invoice are recomputed from the lines.
- The same check is made when a customer invoice of a Hungarian company is confirmed, also for an
  invoice created from a sales order: if its delivery notes do not fall on the same day, it can only
  be confirmed when the customer (or its parent company) has an aggregate invoice agreement and
  :guilabel:`Aggregate Invoice` is enabled on the invoice. The delivery dates must fall in the same
  month (*The fulfillment dates must fall in the same month!*), and each invoice line must belong to
  delivery notes of a single day. The day of a delivery is the day the delivery note was validated
  (in the company's time zone), or the recorded arrival date of a receipt. On confirmation, an empty
  fulfillment date of an aggregate invoice line is filled in with the day of its delivery notes.
- The dates of aggregate invoices and corrective invoices are not overwritten by the delivery dates
  of the loaded transfers.

.. seealso::
   - :doc:`../customer_invoices`
   - :doc:`../../fiscal_localizations/hungary/invoicing`
