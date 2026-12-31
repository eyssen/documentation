============================
Delivery slip customizations
============================

eYssen can extend the standard **Delivery Slip** report and the underlying transfer: extra fields printed
on the slip (transport vehicle, partner document number, transport registration number), signature lines
for the handover, a dedicated tab with the sales order behind a receipt, prices on the transfer itself,
and the option to hide the "remaining quantities not yet delivered" table. Each feature has its own
setting, so a company only enables the pieces it needs.

.. _inventory/shipping_receiving/delivery-slip-settings:

Settings
========

All the settings are in :menuselection:`Inventory app --> Configuration --> Settings`:

.. list-table::
   :header-rows: 1
   :widths: 30 20 50

   * - Setting
     - Section
     - Effect
   * - :guilabel:`Delivery Slip Details`
     - :guilabel:`Delivery Slip`
     - :ref:`Extra fields <inventory/shipping_receiving/slip-details>` on the transfers and on the slip,
       and notes per product category.
   * - :guilabel:`Handover Signatures`
     - :guilabel:`Delivery Slip`
     - :ref:`Acknowledgment of receipt <inventory/shipping_receiving/slip-handover>` with two signature
       lines. Set per company.
   * - :guilabel:`Hide Remaining Quantities`
     - :guilabel:`Delivery Slip`
     - The slip does not list what is :ref:`not delivered yet
       <inventory/shipping_receiving/slip-remaining>`. Set per company.
   * - :guilabel:`Sales Orders on Receipts`
     - :guilabel:`Transfers`
     - Shows on a receipt for :ref:`which sales orders <inventory/shipping_receiving/slip-sales-orders>`
       the products were bought. Displayed when both the *Sales* and *Purchase* apps are installed.
   * - :guilabel:`Priced Delivery Note`
     - :guilabel:`Operations`
     - :ref:`Prices on the transfers <inventory/shipping_receiving/slip-prices>`. It also installs the
       *Sales* app. When it is enabled, the existing transfers created from a sales order receive their
       currency and unit prices.

.. screenshot:: delivery-slips-settings
   :menu: Inventory ‣ Configuration ‣ Settings
   :shows: The "Delivery Slip" section of the Inventory settings with Delivery Slip Details, Handover Signatures and Hide Remaining Quantities enabled.
   :highlight: The three setting rows (red frame).
   :module: stock
   :notes: English UI, light theme, 1440px width, crop to the section.

Key features
============

.. _inventory/shipping_receiving/slip-details:

Extra fields on the slip
------------------------

.. screenshot:: delivery-slips-picking-form-fields
   :shows: Delivery order form showing the Address for sending an Invoice, Delivery Date, Transport Vehicle and Transport Registration Number fields
   :module: stock, sale_purchase_stock, stock_picking_priced
   :notes: English UI, light theme, 1440px width.

With :guilabel:`Delivery Slip Details` enabled, every transfer has the following fields:

- :guilabel:`Address for sending an Invoice` — shown on outgoing transfers. It is auto-filled with the
  customer's contact of the follow-up address type, but can be changed manually;
- :guilabel:`Partner Delivery Note Number` — a free-text field for the delivery note number the
  customer or vendor uses on their own paperwork. It is shown on incoming transfers, is editable only
  while the transfer is not yet fully processed, and is **unique per partner** (enforced by a database
  constraint);
- :guilabel:`Transport Vehicle` and :guilabel:`Transport Registration Number` — free-text fields for the
  vehicle identifier and the number of the transport in a road transport control system, for example
  the Hungarian EKÁER number; and
- :guilabel:`Delivery Date` — an optional date to record when goods physically arrived, for cases where
  that differs from the date the transfer was validated in eYssen.

Both :guilabel:`Transport Vehicle` and :guilabel:`Transport Registration Number` are also added as
optional columns to the transfers list view and as search filters, and the main search box
additionally matches the :guilabel:`Partner Delivery Note Number`.

On the printed :guilabel:`Delivery Slip`, the partner delivery note number, the vehicle and the transport
registration number appear in the document header. The title of the report is :guilabel:`Delivery Note`,
with the transfer reference as a subtitle, and the electronic signature of the transfer is not printed.

Per-category note on the delivery note
--------------------------------------

.. screenshot:: delivery-slips-product-category-note
   :shows: Product category form with the Note on the Delivery Note field filled in
   :module: stock, sale_purchase_stock, stock_picking_priced
   :notes: English UI, light theme, 1440px width.

:guilabel:`Delivery Slip Details` also adds a rich-text :guilabel:`Note on the Delivery Note` field
to the product categories (:menuselection:`Inventory --> Configuration --> Product Categories`, in
the :guilabel:`Logistics` section). When a transfer contains products from one or more categories
that have this note filled in, every distinct note is concatenated and printed as its own block near
the bottom of the :guilabel:`Delivery Slip`, just above the signature area — for example to print
handling instructions or legal wording that only applies to certain product families.

.. _inventory/shipping_receiving/slip-handover:

Handover signatures
-------------------

With :guilabel:`Handover Signatures` enabled for the company, the slip ends with an acknowledgment of
receipt (*I acknowledge receipt of the goods in terms of quantity and quality.*) and a signature line for
the :guilabel:`Consignor` and the :guilabel:`Consignee`, followed by the note of the transfer, if any.

.. screenshot:: delivery-slips-report-pdf
   :shows: Printed Delivery Note PDF showing the header fields, the category note and the acknowledgment block with the Consignor and Consignee lines
   :data: Settings "Delivery Slip Details" and "Handover Signatures" enabled
   :module: stock, sale_purchase_stock, stock_picking_priced
   :notes: English UI, light theme, 1440px width.

.. _inventory/shipping_receiving/slip-sales-orders:

Sales orders on receipts
------------------------

.. screenshot:: delivery-slips-so-info-tab
   :shows: Receipt form showing the Order Information tab with the linked sale order and quantities
   :module: stock, sale_purchase_stock, stock_picking_priced
   :notes: English UI, light theme, 1440px width.

A receipt is linked to a *purchase* order, while the sales order that triggered the purchase is one step
removed. With :guilabel:`Sales Orders on Receipts` enabled, the transfer form has an :guilabel:`Order
Information` tab. It is displayed when the :guilabel:`Source Document` of the transfer names one or more
purchase orders.

For each of these purchase orders, eYssen looks for the sales orders it was created for, and if there are
none, for the sales orders named in the :guilabel:`Source Document` of the purchase order. The tab lists,
per sales order, the products and ordered quantities that are also on the transfer. Click
:guilabel:`Refresh` to update the information if the orders changed after the transfer was created.

.. _inventory/shipping_receiving/slip-prices:

Priced transfers
----------------

.. screenshot:: delivery-slips-priced-picking-form
   :shows: Delivery order Operations tab showing the currency, unit price column and untaxed totals
   :module: stock, sale_purchase_stock, stock_picking_priced
   :notes: English UI, light theme, 1440px width.

With :guilabel:`Priced Delivery Note` enabled, the transfer shows prices and a currency, so
warehouse and finance users can see the monetary value of what is being moved without leaving the
transfer:

- a :guilabel:`Currency` field on the transfer (defaults to the company currency, and is automatically
  set from the linked sales order's pricelist currency, or the linked purchase order's currency, when
  the transfer is created from an order);
- a :guilabel:`Unit Price` on every move line, auto-copied from the originating sales order line or
  purchase order line (converted into the transfer's currency) when the line is created. For lines
  added manually, the price defaults to the vendor-specific price (variant vendor pricing, then general
  vendor pricing) on incoming transfers, or otherwise to the product's cost;
- :guilabel:`Subtotal (Demand)` and :guilabel:`Subtotal (Completed)` columns per move line — the
  ordered quantity and the actually processed quantity, each multiplied by the unit price; and
- :guilabel:`Untaxed Amount (Demand)` and :guilabel:`Untaxed Amount (Completed)` totals for the whole
  transfer, shown in the :guilabel:`Operations` tab and available as optional columns on the transfers
  list.

.. note::
   These fields live on the transfer's backend :guilabel:`Form` and :guilabel:`List` views. The printed
   :guilabel:`Delivery Slip` PDF itself is not modified by this feature — pricing is a backend-only
   tool for internal valuation and for the invoice consistency check below.

Invoice price consistency check
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. screenshot:: delivery-slips-invoice-price-warning
   :shows: Customer invoice form showing the price mismatch warning banner above the invoice lines
   :module: stock, sale_purchase_stock, stock_picking_priced
   :notes: English UI, light theme, 1440px width.

On the customer invoice form, a warning banner is shown above the invoice lines whenever an invoice
line's unit price differs from the :guilabel:`Unit Price` recorded on the stock move(s) it was
generated from. This helps accounting catch cases where the invoiced price was changed after the goods
were already shipped at a different price.

.. _inventory/shipping_receiving/slip-remaining:

Hiding the "remaining quantities" section
-----------------------------------------

.. screenshot:: delivery-slips-report-no-backorder-section
   :shows: Printed Delivery Slip for a partial delivery with the remaining-quantities table hidden
   :module: stock, sale_purchase_stock, stock_picking_priced
   :notes: English UI, light theme, 1440px width.

By default, when a delivery is only partially fulfilled and a backorder remains, eYssen's
:guilabel:`Delivery Slip` prints an extra :guilabel:`Remaining quantities not yet delivered:` table
listing the products and quantities still pending on the open backorder(s). With :guilabel:`Hide Remaining
Quantities` enabled, the slips of the company never list them, for example because backorders are
tracked internally.

Usage
=====

#. Open or create a delivery or receipt under :menuselection:`Inventory --> Deliveries` /
   :menuselection:`Inventory --> Receipts`.
#. Fill in :guilabel:`Partner Delivery Note Number`, :guilabel:`Transport Vehicle` and/or
   :guilabel:`Transport Registration Number` as needed; the :guilabel:`Address for sending an
   Invoice` is pre-filled automatically when the customer has a follow-up contact.
#. If the transfer originates from a purchase order that itself came from a sales order, open the
   :guilabel:`Order Information` tab to see which sales order(s) and quantities are behind it, and use
   :guilabel:`Refresh` to update it if needed.
#. If pricing is enabled, check the :guilabel:`Currency` field and the per-line :guilabel:`Unit Price`
   in the :guilabel:`Operations` tab; the :guilabel:`Untaxed Amount (Demand)` / :guilabel:`(Completed)`
   totals update automatically.
#. Click :guilabel:`Print --> Delivery Slip` to generate the PDF. The printed document shows the header
   fields, any applicable category note, the acknowledgment of receipt, and the remaining quantities,
   depending on the settings.
#. When invoicing the delivery, review any price-mismatch warning shown on the invoice before posting
   it.
