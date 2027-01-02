======================
Sales order extensions
======================

Quotations and sales orders can be extended with additional fields, buttons and checks. Each of them
is switched on separately in :menuselection:`Sales app --> Configuration --> Settings`; enable only
the ones you need and click :guilabel:`Save`. Each section below names the switch.

.. _sales/order_extensions/order-information:

Order information
=================

The switches of this section are in the :guilabel:`Order Details` section of the settings.

Contact person
--------------

Enable :guilabel:`Customer Contact`.

The :guilabel:`Contact Person` field, next to :guilabel:`Customer`, records who at the customer this
order is handled with. Only child contacts of the customer are offered, and the value is carried
over to the customer invoice created from the order.

Company-creation warning
------------------------

:guilabel:`Customer Contact` also adds a check. When the invoice address has a company name, but no
company contact has been created for it, an orange banner appears at the top of the order:

   *Warning: The invoice address has company data (name/VAT) but the company has not been created
   yet. Open the contact and click "+Create Company".*

Settlement periods
------------------

Enable :guilabel:`Settlement Period` in the :guilabel:`Quotations & Orders` section of the settings.

Service lines that cover a period — support, hosting, a maintenance fee — can carry the period they
settle. The order holds a :guilabel:`Default Settlement Start` and :guilabel:`Default Settlement
End`, which new lines inherit, and every order line has its own :guilabel:`Settlement Period Start`,
:guilabel:`Settlement Period End` and the computed :guilabel:`Settlement Days` (the inclusive number
of days in the period). The three line fields are optional columns of the :guilabel:`Order Lines`
tab — switch them on with the column-options toggle at the right of the header.

Locking line data
-----------------

Enable :guilabel:`Lock Line Prices`.

The padlock toggle above the order lines, :guilabel:`Line Data Locked`, protects the manually agreed
prices and discounts from being recomputed. It is switched on automatically when the order is
confirmed. While it is on, :guilabel:`Update Prices` refuses to run and shows which orders must be
unlocked first.

Payment method
--------------

Enable :guilabel:`Payment Method`.

A :guilabel:`Payment Method` field is shown under :guilabel:`Payment Terms`. Only the methods
compatible with the order's company, customer and currency are offered.

The field is only displayed when the company of the order has at least one payment provider that is
not disabled (enabled or in test mode). Without it, the field is hidden, unless a payment method is
already set on the order.

When an order with a payment method is confirmed, a pending payment transaction is created for it.
Unfinished transactions of the order with another payment method are canceled.

A payment by wire transfer, on delivery, or in the store stays :guilabel:`Pending` until somebody
confirms it. If the invoice is paid in another way, for example by registering the payment on the
invoice, the pending payment transaction is set to :guilabel:`Confirmed` automatically, without
recording a second payment. If the transaction belongs to a sales order, this only happens once the
order is fully invoiced and all its invoices are paid, or once a paid down payment covers the whole
order.

.. _sales/order_extensions/required-data:

Data required to confirm an order
---------------------------------

Two settings refuse the confirmation of an order whose data are incomplete. Both apply to the current
company:

- :guilabel:`Require Delivery and Payment Method`, visible once :guilabel:`Payment Method` is
  enabled: an order with goods needs a delivery method, and every order needs a payment method. A
  payment started in the online store counts as a payment method. A quotation can still be saved and
  sent without them.
- :guilabel:`Require Payment Terms`: the order needs :guilabel:`Payment Terms`.

Other order fields
------------------

- :guilabel:`Delivery Deadline`: adds a free text field for the deadline agreed with the customer. It
  can be edited until the quotation is sent or confirmed.
- :guilabel:`Product Name without Description`: the sales description of the product is left out of
  the text of new order lines.
- :guilabel:`Payments`: shows the :guilabel:`Payment Transactions` of the order and the
  :guilabel:`Payment Transaction Methods` on the form, once there are any.
- :guilabel:`Order Date of Quotations`: adds the order date to the list of quotations.

When :guilabel:`Bank Account by Currency` is enabled in the Accounting settings, the order also has a
:guilabel:`Bank Account` field under the payment terms.

.. screenshot:: sales-order-extensions-eyssen-sale
   :menu: Sales ‣ Orders ‣ Quotations ‣ (a quotation)
   :shows: A quotation form showing the Contact Person field under Customer, the Default Settlement Start/End fields, the Payment Method field under Payment Terms, and the padlock "Line Data Locked" toggle above the order lines.
   :highlight: The Contact Person field and the padlock toggle (red frames).
   :data: Quotation for "Deco Addict", contact person "Jane Doe", settlement period for the current month.
   :module: sale
   :notes: Switch on Customer Contact, Lock Line Prices, Payment Method and Settlement Period first. English UI, light theme, 1440px width, crop to the order header and the top of the order lines.

Add items from a previous sale
==============================

With :guilabel:`Add Previous Items`, enabled in the :guilabel:`Document Line Tools` section of the
settings, the lines of an earlier order can be copied into a quotation. This helps with customers who
reorder the same products.

On a quotation that has not been sent or confirmed yet, click :guilabel:`Add Previous Items`. In the pop-up, pick the
:guilabel:`Previous Sale` and choose what to do with products that are already on the current order
in the :guilabel:`If Product Duplication` field:

- :guilabel:`Stop`: refuse the copy and report the conflict.
- :guilabel:`Skip`: leave the existing line untouched.
- :guilabel:`Replace`: overwrite the existing line with the one from the previous order.
- :guilabel:`Increase`: add the quantities together.

Click :guilabel:`Add` to copy the lines.

.. screenshot:: sales-order-extensions-previous-items
   :menu: Sales ‣ Orders ‣ Quotations ‣ (a quotation) ‣ Add Previous Items
   :shows: The "Add Previous Items" pop-up with the Previous Sale field and the "If Product Duplication" options.
   :highlight: The "If Product Duplication" field (red frame).
   :data: Previous order S00031; duplication set to "Increase".
   :module: sale
   :notes: English UI, light theme, 1440px width, crop to the pop-up.

.. _sales/order_extensions/bulk-products:

Add products in bulk
====================

With :guilabel:`Add Products in Bulk`, enabled in the :guilabel:`Document Line Tools` section of the
settings, many products can be added to a quotation at once.

On a quotation that has not been sent or confirmed yet, click :guilabel:`Add Bulk Products` and fill
in the pop-up:

- :guilabel:`Format`: :guilabel:`Copy/Paste`, :guilabel:`CSV` (with semicolons between the values), or
  :guilabel:`Excel`.
- :guilabel:`Is there a header?`: the first row holds the titles of the columns.
- :guilabel:`Based On`: whether the products are identified by :guilabel:`Default Code`,
  :guilabel:`Barcode`, or :guilabel:`Product Name`.
- :guilabel:`With Quantity` and :guilabel:`With Price`: the rows also contain the quantity and the
  price.
- :guilabel:`If Product Duplication`: what to do with products that are already on the order, as in
  the section above.

Scan products
=============

With :guilabel:`Barcode Scanner`, enabled in the :guilabel:`Document Line Tools` section of the
settings, products are added to a draft quotation by scanning their barcodes. Each scan adds one
piece.

.. _sales/order-versions:

Order versions
==============

With :guilabel:`Versioning`, enabled in the :guilabel:`Quotations & Orders` section of the settings,
the successive offers made to a customer are kept instead of overwriting one quotation.

Click :guilabel:`Create Version` on a quotation that has been sent to produce a copy. It is named
after the first order, followed by the version number, for example `S00042/2`. The
:guilabel:`Version Number` is one higher than the highest version so far, and
:guilabel:`Parent Version` links to the first order. The :guilabel:`Versions` smart button opens the whole family of versions.

.. important::
   Only one version of a family can be confirmed. Confirming a version cancels the sibling versions,
   so the pipeline never contains two confirmed variants of the same offer.

If a version already has a down payment invoice, the other versions cannot be confirmed. Confirm that
version, or cancel or credit its down payment invoice first.

.. screenshot:: sales-order-extensions-versions
   :menu: Sales ‣ Orders ‣ Quotations ‣ (a quotation)
   :shows: A quotation with the "Create Version" button in the header, the Version Number field and the "Versions" smart button in the button box.
   :highlight: The "Create Version" button and the Versions smart button (red frames).
   :data: Quotation S00042/2, state Quotation Sent, version 2, 3 versions in the family.
   :module: sale_order_version
   :notes: English UI, light theme, 1440px width, crop to the header and button box.

Quantity totals on the order
============================

With :guilabel:`Quantity Totals`, enabled in the :guilabel:`Document Line Tools` section of the
settings, the ordered quantities are totaled below the amounts of the order.

Because quantities of different units cannot simply be added up, the total is shown per unit of
measure. :guilabel:`Sum Qty (detailed)`, on the order, lists the number of goods and services and the
quantity of each unit. :guilabel:`Sum Qty`, a column of the order list, shows the same in a compact
form.

Copying ordered quantity to delivered
=====================================

:guilabel:`Ordered Quantity as Delivered`, enabled in the :guilabel:`Quotations & Orders` section of
the settings, speeds up service lines that are delivered manually.

On a confirmed order, a right-arrow button appears between the ordered and the delivered quantity of
a **service** line whenever the two differ. Clicking it copies the ordered quantity into
:guilabel:`Delivered`.

.. note::
   The button only appears on service lines whose delivery is set manually. Lines delivered through
   a stock operation or a timesheet keep their computed quantity.

Price calculator
================

:guilabel:`Sale Price Calculator`, enabled in the :guilabel:`Pricing` section of the settings, helps
the salesperson set a line price from the prices that are known for the product.

Click the calculator icon next to the unit price of a line on a draft quotation; the :guilabel:`Sale Price Calculator` pop-up shows four reference
groups:

- :guilabel:`Base Prices`: the product's sales price.
- :guilabel:`Pricelist Prices`: the price each pricelist would give.
- :guilabel:`Vendor Prices`: the supplier prices recorded on the product, with the supplier quantity
  and its unit.
- :guilabel:`Purchase Prices`: the prices actually paid on past purchase orders, with their dates.

Select a reference line, then adjust it with the :guilabel:`Percent Plus` / :guilabel:`Percent
Minus`, :guilabel:`Net Plus` / :guilabel:`Net Minus` and :guilabel:`Gross Plus` / :guilabel:`Gross
Minus` fields. The calculator shows the resulting :guilabel:`Calculated Net Price` and
:guilabel:`Calculated Gross Price`; prices in another currency are converted to the order currency.
The :guilabel:`Method` field decides whether :guilabel:`Set Price` writes the result as a
:guilabel:`Price` or as a :guilabel:`Discount` on the order line:

- :guilabel:`Price`: the calculated price becomes the unit price of the line, and the discount of
  the line is cleared, so that a pricelist discount is not added on top of the new price;
- :guilabel:`Discount`: the unit price stays the sales price, and the discount is computed from the
  calculated net price and the net sales price.

The net and gross prices follow the taxes of the order line. When the taxes of the line are
included in the price, the sales price and the pricelist prices are taken as gross prices and split
into net and gross; the vendor and purchase prices are always net prices.

.. screenshot:: sales-order-extensions-price-calculator
   :menu: Sales ‣ Orders ‣ Quotations ‣ (a quotation) ‣ Order Lines ‣ (a line) ‣ price calculator
   :shows: The "Sale Price Calculator" pop-up with the Base, Pricelist, Vendor and Purchase price groups, the plus/minus adjustment fields and the calculated net and gross prices.
   :highlight: The adjustment fields and the "Set Price" button (red frames).
   :data: Product "Conference Chair"; one vendor price and two past purchase prices.
   :module: sale_price_calculator
   :notes: English UI, light theme, 1440px width, crop to the pop-up.

.. note::
   Enabling the calculator also installs the *Purchase* app, which the vendor and purchase prices
   come from.

Overdue-payment warning
=======================

A banner appears on the quotation or sales order when the customer has overdue invoices, so the
salesperson sees the payment risk before confirming.

It comes with the payment warning on invoices: go to :menuselection:`Accounting --> Configuration -->
Settings`, enable :guilabel:`Payment Follow-up`, then :guilabel:`Payment Warning on Invoices`.

The banner has three levels — informational, warning and danger — depending on how much is overdue
and for how long.

.. note::
   For the thresholds, see :doc:`../../finance/accounting/payments/follow_up`.

Warehouse per order line
========================

With :guilabel:`Sale Multiple Warehouse`, enabled in the :guilabel:`Shipping` section of the settings,
the :guilabel:`Warehouse` can be chosen **per order line** instead of only once for the whole order,
so one order can be shipped from several warehouses.

Set the warehouse on each line in the :guilabel:`Order Lines` tab; the delivery orders generated on
confirmation are split accordingly.

.. seealso::
   :doc:`../../inventory_and_mrp/inventory/warehouses_storage/multi_warehouse`

Comment templates
=================

With :guilabel:`Comments on Quotations and Orders`, enabled in the :guilabel:`Quotations & Orders`
section of the settings, reusable comment texts can be printed on quotations and sales orders instead
of retyping the same conditions.

Maintain the texts in :menuselection:`Sales app --> Configuration --> Document Comments`. Each
template has a position (before or after the document lines) and can be set to apply automatically
to a partner or a document type.

Order quantity limits
=====================

:guilabel:`Quantity Limits`, enabled in the :guilabel:`Order Details` section of the settings, enforces
ordering rules per product.

Open a product and fill in the :guilabel:`Quantity Limitation` group of the :guilabel:`Sales` tab:

- :guilabel:`Minimum Quantity`: the smallest quantity that may be ordered.
- :guilabel:`Maximum Quantity`: the largest quantity that may be ordered.
- :guilabel:`Quantity Multiplier`: the quantity must be a multiple of this number — for example `6`
  for a product sold by the half-dozen.

The minimum and the maximum must be multiples of the multiplier.

A sales order line that breaks one of these rules is refused with an explanatory message. When the
product is added to an order, the smallest allowed quantity is proposed.

.. screenshot:: sales-order-extensions-quantity-limits
   :menu: Sales ‣ Products ‣ Products ‣ (a product) ‣ Sales
   :shows: The "Quantity Limitation" group of a product's Sales tab with the Minimum Quantity, Maximum Quantity and Quantity Multiplier fields.
   :highlight: The Quantity Limitation group (red frame).
   :data: Product "Conference Chair"; minimum 2, maximum 100, multiplier 2.
   :module: sale
   :notes: English UI, light theme, 1440px width, crop to the field group.

.. note::
   The same rules apply in the online store: the product page shows the minimum, the maximum and the
   multiples of the quantity, and the quantity selector and the cart respect them.

.. _sales/order-extensions/team-logo:

Report logo per sales team
==========================

The logo of the **sales team** can be printed instead of the company logo in the header of the PDF
documents, which is useful when several brands or business units sell under the same company. Enable
:guilabel:`Logo by Sales Team` in the :guilabel:`Order Details` section of the settings.

Go to :menuselection:`Sales --> Configuration --> Sales Teams`, open a team, and upload its image in
the :guilabel:`Report Logo` group at the bottom of the form.

From then on, every document that has a :guilabel:`Sales Team` field (quotations, sales orders, and
customer invoices) is printed with the logo of its team, in all the document layouts. Documents whose team has no logo, and documents without a sales team (e.g.,
purchase orders or delivery slips), keep the company logo.

The feature can be switched off without removing the logos: go to :menuselection:`Sales -->
Configuration --> Conditional Report Logos`, and turn off the :guilabel:`Active` toggle of the
:guilabel:`Sales Team` source. A source can also be limited to one :guilabel:`Company`. The menu is
reserved for the users with the :guilabel:`Sales: Administrator` access right.

.. screenshot:: sales-order-extensions-team-logo
   :menu: Sales ‣ Configuration ‣ Sales Teams ‣ (a team)
   :shows: The bottom of a sales team form with the "Report Logo" group and an uploaded logo image.
   :highlight: The "Report Logo" group (red frame).
   :data: Sales team "Website" with a brand logo different from the company logo.
   :module: report_conditional_logo
   :notes: English UI, light theme, 1440px width, crop to the lower part of the form.
