==========================
Invoicing from transfers
==========================

The standard flow invoices a sale or a purchase order as a whole (or through the order's own
*Create Invoice* wizard); it does not let a warehouse user turn a specific, already-validated
**delivery** or **receipt** into an invoice, and it does not keep an explicit record of exactly
which transfers ended up on which invoice line. eYssen customers who invoice per delivery note, who
group several deliveries for the same customer onto one collective invoice, or who need to trace an
invoice line back to the physical goods movement that justifies it, need both of these capabilities.
This feature adds an :guilabel:`Invoicing` action directly on stock transfers, an invoice-status
indicator per transfer, and a permanent two-way link between pickings and the invoices/vendor bills
generated from them.


Invoice status on stock transfers
==================================

.. screenshot:: invoicing-from-transfers-picking-list-status
   :menu: Inventory ‣ Deliveries ‣ Filters ‣ To be Invoice
   :shows: Inventory app, Deliveries list view, with the "Invoice Status" column visible (badges: Not invoiced / To Invoice / Fully Invoiced / Over Invoiced) and the "To be Invoice" filter applied.
   :module: eyssen_stock_picking_invoice_link, eyssen_purchase_stock_picking_invoice_link
   :notes: English UI, light theme, 1440px width.

Every :guilabel:`stock.picking` (delivery, receipt or internal transfer) gets an
:guilabel:`Invoice Status` field with five possible values: :guilabel:`Not invoiced`,
:guilabel:`To Invoice`, :guilabel:`Fully Invoiced`, :guilabel:`Over Invoiced`, and
:guilabel:`No need to invoice`. It is computed by comparing the total quantity moved on the
transfer's operations against the quantity already picked up by invoice lines, and is shown as a
colored badge on both the transfers list and the transfer form.

The list view also gets a :guilabel:`Direction` concept exposed as :guilabel:`Type of Operation`
(:guilabel:`Receipt`, :guilabel:`Delivery` or :guilabel:`Internal Transfer`), a
:guilabel:`To be Invoice` quick filter, and a :guilabel:`Group By: Invoice State` option, so
accounting can quickly find every completed transfer that is still waiting to be billed.

On the operations tab of the picking form, each line shows an :guilabel:`Invoiced` quantity column
next to the demand, color-coded green when the line is fully invoiced, orange when nothing has been
invoiced yet, blue when it is partially invoiced, and red when it is over-invoiced.

Creating an invoice directly from one or more transfers
==========================================================

.. screenshot:: invoicing-from-transfers-picking-form-button
   :menu: Inventory ‣ Deliveries ‣ open a Done transfer
   :shows: A validated (Done) outgoing delivery form, showing the "Számlázás" header button, the "Invoice Status" field next to Source Document, and the "Invoiced" quantity column on the operations list.
   :module: eyssen_stock_picking_invoice_link, eyssen_purchase_stock_picking_invoice_link
   :notes: English UI, light theme, 1440px width.

A completed transfer whose :guilabel:`Invoice Status` is :guilabel:`Not invoiced` or
:guilabel:`To Invoice` shows an :guilabel:`Invoicing` header button. The same action is also available as a bulk action from the transfers list, so several
transfers can be selected and invoiced together in one click.

.. screenshot:: invoicing-from-transfers-bulk-invoice-action
   :menu: Inventory ‣ Deliveries ‣ select rows ‣ Actions (gear icon)
   :shows: Deliveries list view with several Done rows for the same customer selected via checkboxes, and the gear/Actions menu open showing the "Számlázás" action.
   :module: eyssen_stock_picking_invoice_link, eyssen_purchase_stock_picking_invoice_link
   :notes: English UI, light theme, 1440px width.

When triggered — on one picking or on a multi-selection — the action:

- requires every selected transfer to belong to the **same partner**, be in the **Done** state, and
  share the **same currency**; otherwise it stops with a clear error;
- decides the target document type from the transfer's operation type: **outgoing** transfers create
  a customer invoice, any other direction (receipts, internal transfers used as vendor movements)
  creates a vendor bill;
- resolves a **fulfillment date** per transfer — for a delivery it prefers the actual completion
  date and falls back to the transfer's own delivery date; for a receipt it prefers the recorded
  delivery date (which may be earlier than the date the receipt was validated in eYssen) and falls
  back to the completion date;
- with the Hungarian localization, if the selected transfers do not all share the same fulfillment
  date, the partner must have the :guilabel:`Aggregate Invoice Agreement` box checked, otherwise the
  action is refused — a single invoice may not silently combine several fulfillment dates without
  that agreement in place;
- refuses to combine transfers whose fulfillment dates fall in **different calendar months**; and
- creates a new draft invoice/bill for the resolved partner, date and currency, and immediately fills
  it with one line per unbilled stock move on the selected transfers (see below), then opens the new
  document.

Adding delivery-note lines to an existing invoice
=====================================================

.. screenshot:: invoicing-from-transfers-add-from-deliveries
   :menu: Accounting ‣ Customer Invoices ‣ New ‣ set Customer
   :shows: A draft customer invoice (or vendor bill) form with a customer set, showing the "Add Products from Delivery Notes" button above the invoice lines table.
   :module: eyssen_stock_picking_invoice_link, eyssen_purchase_stock_picking_invoice_link
   :notes: English UI, light theme, 1440px width.

Invoices do not have to originate from a transfer. Any draft invoice or vendor bill that already has
a :guilabel:`Customer`/:guilabel:`Vendor` set shows an :guilabel:`Add Products from Delivery Notes`
button above the invoice lines. It opens a :guilabel:`Selection of Delivery Notes` wizard prefiltered
to that partner's **Done** transfers that are not yet fully invoiced (excluding internal transfers).

.. screenshot:: invoicing-from-transfers-select-deliveries-wizard
   :menu: from the invoice form, click "Add Products from Delivery Notes"
   :shows: The "Selection of Delivery Notes" popup wizard, listing candidate Done/unbilled transfers for the invoice's partner, with one or more rows selected and the "Loading Items" button visible.
   :module: eyssen_stock_picking_invoice_link, eyssen_purchase_stock_picking_invoice_link
   :notes: English UI, light theme, 1440px width.

After picking one or more transfers and clicking :guilabel:`Loading Items`, the wizard adds one
invoice line per remaining-to-invoice stock move, carrying over the product, the unbilled quantity,
the move's unit price (or the linked sales order line's price when the move has none), and a link
back to the sale order line and/or purchase order line where applicable. The sign of the quantity is
adjusted automatically so the same wizard also works when loading return/refund moves onto a credit
note. Unless the invoice is a reversal document (which must keep the original invoice's date), the
header accounting date and :guilabel:`Delivery Date` are updated to the latest line date, and the
contributing sale orders are appended to the invoice's :guilabel:`Origin`.

With the Hungarian localization, each line also receives the fulfillment date of its own transfer,
and the header dates of aggregate and corrective invoices are left unchanged.

With the Hungarian localization, the same rule is also enforced when a customer invoice is **posted**,
whichever way its lines were created. If the delivery notes linked to the invoice do not all fall on
the same day (days are compared in the company's time zone, so two deliveries on the same Hungarian day
are a normal invoice), posting is refused with a message listing each delivery note and its date. Such
an invoice can only be posted when the customer has the :guilabel:`Aggregate Invoice Agreement` (a
checkbox on the customer company is enough for its invoice addresses and contacts) **and**
:guilabel:`Aggregate Invoice` is enabled on the invoice. The delivery notes must then fall in the same
month, and every invoice line must belong to delivery notes of a single day. When the invoice is posted,
each line without a :guilabel:`Fulfillment Date / End of Period` receives the date of its delivery
note.

.. note::
   In a database with several companies, these Hungarian rules only apply to the companies that are
   Hungarian: the fiscal country of the company is Hungary, or, without a fiscal country, its address
   is in Hungary or it uses the Hungarian chart of accounts. The transfers of the other companies
   follow the standard behavior.

Picking–invoice traceability
================================

.. screenshot:: invoicing-from-transfers-invoice-lines-detail
   :menu: invoice form ‣ Invoice Lines tab, after loading lines from the wizard
   :shows: The resulting invoice's Invoice Lines tab, with the "Delivery Note" column and the green/red truck "fully delivered" icon column visible next to the product lines.
   :module: eyssen_stock_picking_invoice_link, eyssen_purchase_stock_picking_invoice_link
   :notes: English UI, light theme, 1440px width.

Every invoice line created from a transfer — whether through the :guilabel:`Invoicing` button above,
the :guilabel:`Add Products from Delivery Notes` wizard, or the standard sale/purchase order
invoicing — keeps a link to the exact stock move(s) it was invoiced from. This is exposed in several
places:

- invoice lines get a read-only :guilabel:`Delivery Note` column listing the name(s) of the picking(s)
  behind the line (with the partner's own document reference in brackets when one was recorded on the
  receipt), and an unlabeled icon column showing a green truck when the line's invoiced quantity
  matches what was actually delivered/received, or a red truck otherwise;
- the stock move form gets an :guilabel:`Invoice Lines` group listing the invoice line(s) it has been
  billed on (visible to the Invoicing group);
- the transfer form gets an :guilabel:`Invoices` smart button, and the invoice/bill form gets a
  matching :guilabel:`Pickings` smart button — both open the linked record(s) directly, as a form when
  there is only one, or as a filtered list when there are several;

.. screenshot:: invoicing-from-transfers-invoice-picking-smart-buttons
   :menu: open an already-invoiced transfer, and the invoice created from it
   :shows: Two linked records side by side (or two crops): the picking form with the "Invoices" smart button (pencil-square icon) in the button box, and the invoice form with the "Pickings" smart button (truck icon) in its button box.
   :module: eyssen_stock_picking_invoice_link, eyssen_purchase_stock_picking_invoice_link
   :notes: English UI, light theme, 1440px width.

- once a stock move is done and has an invoice line linked to it, its quantity can no longer be
  edited — eYssen refuses the change with an error, so an already-invoiced movement cannot silently
  drift out of sync with the invoice.

On the sale side, the standard :guilabel:`Create Invoice` flow is extended so that, for each sale
order line, only the done, non-scrapped, customer-facing stock moves that still have an unbilled
quantity (or, for a refund, only the moves flagged :guilabel:`To Refund`) are linked to the new
invoice line — so this traceability is populated automatically even when invoicing straight from the
sales order rather than from a transfer.

Purchase order invoicing
============================

.. screenshot:: invoicing-from-transfers-purchase-bill-link
   :menu: Purchase ‣ a confirmed order ‣ Create Bill ‣ post the bill ‣ open the bill form
   :shows: A posted vendor bill created from a confirmed purchase order, with the "Pickings" smart button in the button box.
   :module: eyssen_stock_picking_invoice_link, eyssen_purchase_stock_picking_invoice_link
   :notes: English UI, light theme, 1440px width.

The same traceability applies on the purchase side: creating a vendor bill from a purchase order
links each bill line to the receiving stock move(s) that cover its quantity, respecting the product's
invoicing policy — :guilabel:`Ordered quantities` uses the ordered-minus-invoiced quantity,
:guilabel:`Received quantities` uses the received-minus-invoiced quantity — and walking the moves
from most to least recent.

A vendor bill can also be created **before** the goods are received when the product is invoiced on
ordered quantities. In that case, once the corresponding receipt is later validated, the newly done
stock move is retroactively linked to the vendor bill line that was already posted for that purchase
order line, so the :guilabel:`Pickings` smart button and the delivery-note traceability stay correct
even when invoicing happens ahead of the physical receipt.

Excluding a transfer from invoicing
=======================================

.. screenshot:: invoicing-from-transfers-no-need-to-invoice
   :menu: open a transfer ‣ Other Info tab ‣ scroll to the Számlázás group
   :shows: Picking form, "Other Info" tab, "Számlázás" group, with "No need to invoice" checked and a "Reason" filled in.
   :module: eyssen_stock_picking_invoice_link, eyssen_purchase_stock_picking_invoice_link
   :notes: English UI, light theme, 1440px width.

A transfer that will never be billed — a sample shipment, an internal correction, and so on — can be
flagged :guilabel:`No need to invoice` on its :guilabel:`Other Info` tab, with a mandatory
:guilabel:`Reason` text. This sets its :guilabel:`Invoice Status` to :guilabel:`No need to invoice`
and removes it from the :guilabel:`To be Invoice` filter and from the :guilabel:`Invoicing` button's
scope.

.. important::
   Only users in the **Invoicing/Accounting Manager** group (``account.group_account_manager``) are
   allowed to set or clear this flag; anyone else attempting to edit it gets a permission error.

Delivery notes on the printed invoice
=====================================

.. screenshot:: invoicing-from-transfers-delivery-note-on-invoice
   :menu: Invoicing ‣ Configuration ‣ Settings ‣ Customer Invoices
   :shows: The "Display Delivery Notes on Invoices" setting enabled in the "Customer Invoices" block, next to a printed invoice whose lines show "Delivery Note: " followed by the delivery note number in small print under the product name.
   :highlight: The "Display Delivery Notes on Invoices" setting and the delivery note line on the PDF (red frames).
   :module: eyssen_stock_picking_invoice
   :notes: English UI, light theme, 1440px width; two crops side by side.

The :guilabel:`Delivery Note` column of the invoice lines can also be printed. Go to
:menuselection:`Invoicing --> Configuration --> Settings`, and in the :guilabel:`Customer Invoices`
block enable :guilabel:`Display Delivery Notes on Invoices` (*Show the delivery note numbers on each
invoice line*). The setting is per company. The printed invoice then shows, under the description of
each invoice line that has a delivery note, the text :guilabel:`Delivery Note:` followed by the
delivery note number(s) in a smaller font. Lines without a delivery note are printed as usual.

Blocking the invoicing of undelivered quantities
================================================

.. screenshot:: invoicing-from-transfers-prevent-undelivered
   :menu: Inventory ‣ Products ‣ Products ‣ open a product ‣ Accounting tab
   :shows: The Accounting tab of a product form with the "Prevent Invoicing of Undelivered Quantity" toggle enabled.
   :highlight: The "Prevent Invoicing of Undelivered Quantity" toggle (red frame).
   :module: eyssen_stock_picking_invoice
   :notes: English UI, light theme, 1440px width, crop to the tab.

On the :guilabel:`Accounting` tab of a product, the :guilabel:`Prevent Invoicing of Undelivered
Quantity` toggle stops customer invoices from running ahead of the warehouse: when a customer
invoice is posted, and one of its lines for such a product belongs to a sales order line, the
quantity invoiced on that sales order line must not exceed the quantity delivered. The quantity
invoiced counts all posted customer invoices of the sales order line minus its posted credit notes,
converted to the unit of measure of the sales order line.

If the limit is exceeded, posting is refused with the message *The following products cannot be
invoiced above their delivered quantity:*, followed by one line per product with the sales order,
the invoiced quantity and the delivered quantity. Deliver the goods first (or reduce the invoiced
quantity) and post the invoice again.

.. note::
   Credit notes are never blocked. Invoice lines that are not linked to a sales order line, and
   down payment lines, are not checked, because there is no delivered quantity to compare them
   with.

Configuration
================

The feature has no dedicated settings screen of its own, apart from the printing of delivery notes
on invoices and the per-product blocking described above. It activates automatically once the
modules described below are installed on top of ``sale_stock`` and/or ``purchase``. It does rely on
a couple of fields owned by other eYssen modules:

- with the Hungarian localization, the customer's :guilabel:`Aggregate Invoice Agreement` checkbox
  must be enabled on :menuselection:`Contacts` before that customer's transfers with different
  fulfillment dates can be combined onto one invoice;
- the receipt's own partner document reference (``eyssen_stock_deliveryslip``), when filled in, is
  appended to the :guilabel:`Delivery Note` label shown on invoice lines.

.. note::
   Only the **Invoicing/Accounting Manager** group can toggle :guilabel:`No need to invoice` on a
   transfer; no separate access right needs to be granted for the rest of the feature beyond the
   normal Inventory and Invoicing access groups.

Usage
========

#. Validate a delivery or a receipt as usual so it reaches the **Done** state.
#. From the transfer's list view or form, check its :guilabel:`Invoice Status`. If it is
   :guilabel:`Not invoiced` or :guilabel:`To Invoice`, click :guilabel:`Invoicing` (on the form) or
   select several same-partner transfers and run the bulk action from the list.
#. Review the draft invoice/bill eYssen opens: it is already filled with one line per unbilled stock
   move, complete with product, quantity, price and delivery-note reference. Adjust and post it as
   any other invoice.
#. To add more transfers to an invoice that already exists (for example a partially loaded draft, or
   an invoice created manually), open it, click :guilabel:`Add Products from Delivery Notes`, select
   the additional transfers in the wizard and click :guilabel:`Loading Items`.
#. From either side of the link, use the smart buttons to navigate: :guilabel:`Invoices` on a
   transfer to see what it was billed on, or :guilabel:`Pickings` on an invoice/bill to see which
   transfers it covers.
#. If a transfer should never be invoiced, open it, go to :guilabel:`Other Info`, tick
   :guilabel:`No need to invoice` and fill in the :guilabel:`Reason`.

Scope and modules
=====================

The feature is delivered by the following modules:

- ``eyssen_stock_picking_invoice`` — the :guilabel:`Invoicing` button and bulk action on transfers,
  the transfer :guilabel:`Invoice Status`/:guilabel:`No need to invoice` fields, the
  :guilabel:`Add Products from Delivery Notes` wizard, and the :guilabel:`Delivery Note` /
  fully-delivered columns on invoice lines.
- ``eyssen_stock_picking_invoice_link`` — the underlying many-to-many link between stock moves and
  invoice lines, the :guilabel:`Invoices`/:guilabel:`Pickings` smart buttons, the protection against
  editing an already-invoiced move, the automatic linking when invoicing from a sale order, and
  correct re-linking when a credit note is created (fork of the OCA
  ``stock_picking_invoice_link`` module).
- ``eyssen_purchase_stock_picking_invoice_link`` — extends the same link to purchase orders and
  vendor bills, including the retroactive link for goods invoiced before receipt (fork of the OCA
  ``purchase_stock_picking_invoice_link`` module).
- ``account_invoice_line_toolbar`` — the toolbar above the invoice lines that holds the
  :guilabel:`Add Products from Delivery Notes` button; installed automatically.
- ``eyssen_stock_picking_invoice_l10n_hu`` — the Hungarian rules (aggregate invoice agreement,
  fulfillment date of the invoice lines, unchanged dates of aggregate and corrective invoices);
  installed automatically when the Hungarian localization is installed.

.. seealso::
   :ref:`accounting/invoice-from-delivery/options`
