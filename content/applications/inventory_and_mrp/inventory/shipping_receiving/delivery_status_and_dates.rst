==========================
Delivery status and dates
==========================

The standard **Sales** app already tracks whether a confirmed order is *Not Delivered*,
*Started*, *Partially Delivered* or *Fully Delivered*, based purely on the state of its linked
delivery orders. In day-to-day operations this is not quite enough: warehouse and sales teams also
need to know *how much* of an order has physically gone out, *when* the last shipment left, and
what to do with a delivery that will never exactly match the ordered quantity (bulk or liquid
goods) or that was cancelled outright. The *Delivery Progress* option adds this information to the
sales orders and, if wanted, to the customer portal. On Hungarian companies, the accounting rules also
require the posting date and the delivery (fulfillment) date of an invoice to match; the last section
describes how eYssen keeps them together.

.. seealso::
   - :doc:`setup_configuration/gls`
   - :doc:`setup_configuration/foxpost`
   - :doc:`setup_configuration/mpl`
   - :doc:`cash_on_delivery`


.. _inventory/shipping_receiving/delivery-progress-settings:

Configuration
=============

Go to :menuselection:`Sales --> Configuration --> Settings`. There are two settings:

- :guilabel:`Delivery Progress`, in the :guilabel:`Shipping` section: the delivery percentage, the
  last delivery date, the :guilabel:`Cancelled` status, the manual override, the filters and the
  report described below. The existing orders are calculated when the setting is switched on;
- :guilabel:`Delivery Progress on the Portal`, in the :guilabel:`Quotations & Orders` section: the
  same information for the customers on the portal. It also installs the *Website* app and switches on
  :guilabel:`Delivery Progress`.

No access right beyond the usual access to the sales orders is needed.

.. screenshot:: delivery-status-and-dates-settings
   :menu: Sales ‣ Configuration ‣ Settings
   :shows: The Sales settings with "Delivery Progress" and "Delivery Progress on the Portal" enabled.
   :highlight: The two setting rows (red frames).
   :module: sale_stock, sale_delivery_status_ws
   :notes: English UI, light theme, 1440px width, crop to the settings.

Delivery status on the sales order
==================================

.. screenshot:: delivery-status-and-dates-order-form-status
   :menu: Sales ‣ Orders ‣ open a confirmed order that has been partially delivered ‣ Other Info tab
   :shows: A confirmed sales order form (state = "sale") with a partially delivered order, on the "Other Info" tab, "Delivery" group. Shows the Delivery Status badge/field, the Delivery % progress bar and the Last Delivery Date field together.
   :module: sale_stock, sale_delivery_status_ws, l10n_hu_sale_stock
   :notes: English UI, light theme, 1440px width.

On a confirmed order, the :guilabel:`Delivery` group of the :guilabel:`Other Info` tab shows two
complementary indicators, right after the standard :guilabel:`Delivery Status` field:

- :guilabel:`Delivery %` — the percentage of the ordered quantity that has actually been delivered,
  computed from the delivered and the ordered quantities of all order lines whose product is **not** a
  service. It is only shown while the order is confirmed.
- :guilabel:`Last Delivery Date` — the completion date/time of the most recent **done**, **outgoing**
  delivery linked to the order. It only reflects deliveries that already left the warehouse —
  not the *first* delivery (that is the standard :guilabel:`Effective Date`, still shown separately).

Both fields are stored and recompute automatically whenever the order lines or its transfers change,
so they can be used directly in filters, groupings and the reporting dashboard described below.

Cancelled deliveries
--------------------

The standard :guilabel:`Delivery Status` field only distinguishes *Not Delivered*, *Started*,
*Partially Delivered* and *Fully Delivered* — a fully cancelled order still shows as *Not Delivered*.
With :guilabel:`Delivery Progress`, there is a fifth value, :guilabel:`Cancelled`: whenever an order has at least one delivery
and **every** one of its transfers is in the :guilabel:`Cancelled` state, the order's delivery status
is shown as :guilabel:`Cancelled` instead.

.. note::
   The field's built-in help text ("Blue: Not Delivered/Started, Orange: Partially Delivered, Green:
   Fully Delivered") is the standard one and is not extended for the new state. In the list and
   Kanban views, :guilabel:`Cancelled` is shown with a red (danger) color to
   keep it visually distinct from the other three.

Manual "Fully Delivered" override
==================================

.. screenshot:: delivery-status-and-dates-force-full-delivery-button
   :menu: Sales ‣ Orders ‣ open a confirmed, not-fully-delivered order ‣ header
   :shows: The same order form, zoomed on the header, showing the "Fully Delivered" button next to the status bar (order not yet fully/cancelled delivered).
   :module: sale_stock, sale_delivery_status_ws, l10n_hu_sale_stock
   :notes: English UI, light theme, 1440px width.

For bulk or liquid goods, the delivered quantity almost never matches the ordered quantity to the
last decimal, so the computed status stays :guilabel:`Partially Delivered` forever even though the
delivery is, for all practical purposes, complete. The :guilabel:`Fully Delivered` header button lets
a user override this manually on a confirmed order:

#. Click :guilabel:`Fully Delivered` in the order's header. This sets the
   delivery status to :guilabel:`Fully Delivered`, regardless of the actual delivered quantities. A
   chatter message records that the status was manually forced.
#. The button is only available on confirmed orders whose current status is not already
   :guilabel:`Fully Delivered` or :guilabel:`Cancelled`, and disappears once the override is active.
#. A :guilabel:`Reset Delivery Status` button then appears in its place. Clicking it clears the
   override and lets the status recompute from the real delivered quantities again, also logging a
   chatter message.

.. screenshot:: delivery-status-and-dates-reset-button
   :menu: same order as above, after clicking "Fully Delivered" ‣ header + chatter
   :shows: An order where "Fully Delivered" has already been forced, showing the "Reset Delivery Status" header button and the chatter message logged by the override.
   :module: sale_stock, sale_delivery_status_ws, l10n_hu_sale_stock
   :notes: English UI, light theme, 1440px width.

.. important::
   The override never touches stock: no picking, move or backorder is created, cancelled or
   validated by either button. It only changes what the :guilabel:`Delivery Status` field reports. A
   :guilabel:`Cancelled` order always takes priority over the override — if every delivery on the
   order is cancelled, the status shows :guilabel:`Cancelled` even if
   it was set to :guilabel:`Fully Delivered` manually.

Delivery status in list and search views
========================================

.. screenshot:: delivery-status-and-dates-order-list-badges
   :menu: Sales ‣ Orders ‣ click the column-picker (sliders icon) at the top-right of the list and enable "Delivery %" and "Last Delivery Date"
   :shows: The Sales --> Orders list view with the Delivery Status column showing colored badges (green/orange/blue/red) and the Delivery % and Last Delivery Date optional columns enabled via the column-picker.
   :module: sale_stock, sale_delivery_status_ws, l10n_hu_sale_stock
   :notes: English UI, light theme, 1440px width.

The :guilabel:`Delivery Status` column is displayed by default in the :menuselection:`Sales --> Orders`
list, with a colored badge: green for :guilabel:`Fully Delivered`, orange for :guilabel:`Partially
Delivered`, blue for :guilabel:`Not Delivered`/:guilabel:`Started`, red for :guilabel:`Cancelled`. In the
:guilabel:`Quotations` list, it is an optional column. :guilabel:`Delivery %` and :guilabel:`Last
Delivery Date` are optional columns of both lists, toggled from the column-picker.

.. screenshot:: delivery-status-and-dates-search-filters
   :menu: Sales ‣ Orders ‣ click into the search bar ‣ Filters tab
   :shows: The search panel's Filters dropdown open on the Orders list, showing "Not Delivered", "Delivery Started", "Partially Delivered", "Fully Delivered", "Delivery Cancelled" and the "Group By: Delivery Status" option.
   :module: sale_stock, sale_delivery_status_ws, l10n_hu_sale_stock
   :notes: English UI, light theme, 1440px width.

The order search panel gains one filter per delivery status — :guilabel:`Not Delivered`,
:guilabel:`Delivery Started`, :guilabel:`Partially Delivered`, :guilabel:`Fully Delivered` and
:guilabel:`Delivery Cancelled` — plus a :guilabel:`Last Delivery Date` date filter and a
:guilabel:`Group By: Delivery Status` option.

Delivery-status dashboard
=========================

.. screenshot:: delivery-status-and-dates-dashboard-list
   :menu: Sales ‣ Reporting ‣ Delivery Status
   :shows: The "Delivery Status" reporting list view, showing Order, Partner, Order Date, Commitment Date, Expected, First Delivery, Last Delivery, Delivery Status badge, Delivery % bar and Total columns.
   :module: sale_stock, sale_delivery_status_ws, l10n_hu_sale_stock
   :notes: English UI, light theme, 1440px width.

A dedicated reporting menu, :menuselection:`Sales --> Reporting --> Delivery Status`, gives a
cross-order view limited to confirmed orders. Its list view combines the order
reference, customer, order date, :guilabel:`Commitment Date`, :guilabel:`Expected` date,
:guilabel:`First Delivery`, :guilabel:`Last Delivery`, the :guilabel:`Delivery Status` badge, the
:guilabel:`Delivery %` progress bar, the order total and the salesperson.

.. screenshot:: delivery-status-and-dates-dashboard-pivot
   :menu: Sales ‣ Reporting ‣ Delivery Status ‣ Pivot view button
   :shows: The same reporting action switched to the Pivot view, delivery status as columns and order month as rows, with Delivery % and Total as measures.
   :module: sale_stock, sale_delivery_status_ws, l10n_hu_sale_stock
   :notes: English UI, light theme, 1440px width.

The same action also offers :guilabel:`Pivot` and :guilabel:`Graph` views: the pivot breaks down
:guilabel:`Delivery %` and the order total by delivery status (columns) and order month (rows); the
graph shows total order value per delivery status as a bar chart.

Actual customer receipt date
============================

The moment the consumer actually takes delivery of the goods can be noticeably later than the validation
of the transfer in the warehouse. When the :doc:`GLS <setup_configuration/gls>`,
:doc:`Foxpost <setup_configuration/foxpost>` or :doc:`MPL <setup_configuration/mpl>` tracking reports the
delivery, eYssen records this date on the outgoing transfer. The first reported date is kept. The date is
not displayed on the transfer; the :doc:`returns and complaints <../../../sales/withdrawal/backend>` use
it to calculate the return period.

Hungarian invoice fulfillment-date consistency
==============================================

.. screenshot:: delivery-status-and-dates-invoice-delivery-date
   :menu: Accounting ‣ Customers ‣ Invoices ‣ open a HU corrective invoice ‣ Other Info tab
   :shows: A Hungarian customer invoice form, "Other Info" tab, showing the Delivery Date field next to the accounting Date field, both holding the same value; ideally a corrective invoice so the "Origin/Corrected invoice" link is also visible.
   :module: sale_stock, sale_delivery_status_ws, l10n_hu_sale_stock
   :notes: English UI, light theme, 1440px width.

Every invoice has a :guilabel:`Delivery Date`. When the *Sales* and *Inventory* apps are used, it follows
the :guilabel:`Effective Date` of the sales order (the completion date of its first delivery). With the
:doc:`Hungarian invoicing <../../../finance/fiscal_localizations/hungary>`, the :guilabel:`Date` and the
:guilabel:`Delivery Date` of an invoice must be identical when it is posted, and corrective invoices and
credit notes take both dates from the original invoice.

For Hungarian companies, eYssen keeps these dates together also when the invoice comes from a sales order
with deliveries:

- the dates of posted invoices are never recalculated;
- a corrective invoice or a credit note keeps the delivery date of the original invoice in both fields,
  whatever the effective date of the sales order is; and
- if :guilabel:`Delivery Date` and :guilabel:`Date` still differ on another invoice, :guilabel:`Date` is
  aligned to :guilabel:`Delivery Date`.

There is nothing to switch on for this.

Usage
=====

#. Confirm a sales order with a delivery route as usual. As transfers are validated, the standard
   :guilabel:`Delivery Status`, plus :guilabel:`Delivery %` and :guilabel:`Last
   Delivery Date`, update automatically on the order's :guilabel:`Other Info` tab.
#. If every delivery on the order ends up cancelled, the status switches to :guilabel:`Cancelled`
   instead of staying at :guilabel:`Not Delivered`.
#. For bulk/liquid goods that will never reach exactly 100%, click :guilabel:`Fully Delivered` in the
   header once the shipment is effectively complete; click :guilabel:`Reset Delivery Status` later if
   the override needs to be undone.
#. Use the :guilabel:`Filters` and :guilabel:`Group By: Delivery Status` options on
   :menuselection:`Sales --> Orders`, or the dedicated :menuselection:`Sales --> Reporting -->
   Delivery Status` dashboard, to review delivery progress across orders.
#. On Hungarian companies, correcting or reversing an invoice keeps its
   :guilabel:`Delivery Date` and :guilabel:`Date` aligned with the original invoice automatically —
   no manual date entry is needed on the corrective invoice itself.

Delivery status on the customer portal
======================================

The delivery indicators described above live on the sales order form, lists and reporting dashboard
— back-office screens a webshop customer never sees. With the :guilabel:`Delivery Progress on the Portal`
:ref:`setting <inventory/shipping_receiving/delivery-progress-settings>`, logged-in customers can follow
the progress of their own deliveries on the customer portal instead of asking support.

Orders list
-----------

When a customer signs in on the website and opens :menuselection:`My Account --> Your Orders`, the
order list gains two extra columns after :guilabel:`Total`:

- :guilabel:`Delivery Status` — a colored pill badge per order. The portal deliberately uses
  shorter, customer-friendly wording than the backend delivery-status labels:

  .. list-table::
     :header-rows: 1
     :widths: 40 30 30

     * - Backend delivery status
       - Portal badge
       - Badge color
     * - :guilabel:`Fully Delivered`
       - :guilabel:`Delivered`
       - Green
     * - :guilabel:`Partially Delivered`
       - :guilabel:`Partial`
       - Yellow
     * - :guilabel:`Started`
       - :guilabel:`Started`
       - Blue
     * - :guilabel:`Not Delivered`
       - :guilabel:`Pending`
       - Grey
     * - :guilabel:`Cancelled`
       - :guilabel:`Cancelled`
       - Red

- :guilabel:`Delivery %` — the order's delivery percentage, rounded down to a whole number.
  It is only shown for orders that have a delivery status at all.

.. note::
   Both columns are hidden on narrow (phone-width) screens, the same way standard portal lists (for
   example, the invoices list) already trim secondary columns to stay readable.

.. _delivery_status_and_dates/portal_detail_page:

Order detail page
-----------------

Opening an order from that list, the :guilabel:`Sale Information` table of the order's portal page
gains up to three extra rows:

- :guilabel:`Delivery Status:` — the same colored badge as in the orders list;
- :guilabel:`Delivered:` — a green progress bar labelled with the order's delivery percentage;
- :guilabel:`Last Delivery:` — the date (without time of day) of the most recent completed delivery.

Each row only appears once its underlying value is set: a quotation, or a confirmed order without
any delivery order yet, shows none of them, and the progress-bar row stays hidden while the
delivered percentage is still zero.

The portal always agrees with the back office — portal wording aside. An order manually forced with
:guilabel:`Fully Delivered` shows the green :guilabel:`Delivered` badge to the customer, and an
order whose every delivery was cancelled shows the red :guilabel:`Cancelled` badge.
