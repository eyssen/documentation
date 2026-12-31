=======================
Supplier stock and data
=======================

The **Inventory** app tracks what *your own* warehouses hold. When a large part of the catalog is
drop-shipped or bought to order, the decisive question is a different one: **how much does the
supplier have?** *Supplier Product Management* (usually shortened to *SPM*) records the supplier's
own stock next to each vendor line of a product, uses it to warn on purchase and sales orders, and
calculates the expected cost of the next purchase and the expected margin of the product and of
every sales order line.

To switch it on, go to :menuselection:`Purchase --> Configuration --> Settings`, enable
:guilabel:`Supplier Product Management` in the :guilabel:`Products` section, and click
:guilabel:`Save`. Two more settings are then displayed in the same section:

- :guilabel:`Expected Margin`: the :ref:`expected margin <inventory/supplier-products/expected-margin>`
  of the products and of the sales orders. It also installs the *Sales* app.
- :guilabel:`Supplier Feeds`: the :doc:`supplier connector <supplier_connectors>`. It also installs the
  *Inventory* and *eCommerce* apps.

.. screenshot:: inventory-supplier-products-settings
   :menu: Purchase ‣ Configuration ‣ Settings
   :shows: The "Products" section of the Purchase settings with Supplier Product Management, Expected Margin and Supplier Feeds enabled.
   :highlight: The three settings (red frame).
   :module: supplier_product_management
   :notes: English UI, light theme, 1440px width, crop to the section.

Supplier locations
==================

A **supplier location** is a warehouse or depot of a vendor, from which that vendor can ship.
Locations are maintained under :menuselection:`Purchase --> Configuration --> Supplier Locations`,
and each one has:

- a :guilabel:`Name` and a :guilabel:`Description`;
- the :guilabel:`Supplier` it belongs to;
- a :guilabel:`Location Address` — the contact holding the physical address; and
- an :guilabel:`Active` flag, plus a counter of the stock lines recorded for it.

A vendor's own contact form lists its :guilabel:`Locations` and its :guilabel:`Supplier Stocks`, and
shows a :guilabel:`Warehouse Stocks` summary of what that vendor currently holds.

.. screenshot:: inventory-supplier-products-location
   :menu: Purchase ‣ Configuration ‣ Supplier Locations ‣ (a location)
   :shows: A supplier location form with the Name, Supplier, Location Address and Description, and the
      counter of its stock lines.
   :highlight: The "Supplier" and "Location Address" fields (red frame).
   :data: Supplier "Azure Interior", location "Central depot".
   :notes: English UI, light theme, 1440px width, full form.

Supplier stock
==============

Supplier stock is recorded per **vendor line** of a product (the lines on a product's
:guilabel:`Purchase` tab), per supplier location, and per kind:

- :guilabel:`Free` — what the supplier can ship right now;
- :guilabel:`On-hand` — what the supplier physically holds; and
- :guilabel:`Expected` — what the supplier expects to receive, with an
  :guilabel:`Expected Date` and an :guilabel:`Expected Note`.

Every line carries its :guilabel:`Quantity` in the supplier's own unit of measure. The full list is
available under :menuselection:`Purchase --> SPM --> Supplier Stocks`.

.. screenshot:: inventory-supplier-products-stocks
   :menu: Purchase ‣ SPM ‣ Supplier Stocks
   :shows: The supplier stock list with the Supplier, Product, Supplier Location, Type (Free / On-hand /
      Expected), Quantity, unit of measure and Expected Date columns.
   :highlight: The "Type" column (red frame).
   :data: Three suppliers with free and expected quantities for several products.
   :notes: English UI, light theme, 1440px width, full list view.

Where supplier stock is shown
-----------------------------

- On a **vendor line** of a product: a :guilabel:`Supplier Quantity` total and a
  :guilabel:`Supplier Quantities` breakdown per location and kind; the form of the vendor pricelist
  line lists the stock lines in its :guilabel:`Supplier Stock` section.
- On a **product** (and product variant): a :guilabel:`Supplier Quantity` total across every
  vendor, and a :guilabel:`Supplier Stocks` action that opens the underlying lines.
- On a **sales order line**: the stock available at the supplier for that product, so a
  salesperson can promise a date for something that is not in the company's own stock.

.. screenshot:: inventory-supplier-products-on-product
   :menu: Inventory ‣ Products ‣ Products ‣ (a product) ‣ Purchase tab
   :shows: The vendor lines of a product with the "Supplier Quantity" column, and the per-location
      "Supplier Quantities" breakdown next to a line.
   :highlight: The "Supplier Quantity" column (red frame).
   :data: Two vendors, one with 40 free and 100 expected units.
   :notes: English UI, light theme, 1440px width, crop to the Purchase tab.

.. _inventory/supplier-products/expected-cost:

Expected cost
=============

The :guilabel:`Cost` of a product follows past purchases: it is right for accounting, but it says
little about the next purchase. The price on a vendor pricelist line is only the price of the goods:
shipping, import duty, the EPR fee and the vendor's later rebates come on top or are deducted. SPM
therefore calculates an **expected cost** on every vendor pricelist line:

| price after discount
| + shipping
| + import duty
| + EPR fee
| − rebate
| + safety margin (a percentage of the sum above)

The vendor pricelist form shows the inputs in its :guilabel:`Expected Cost` section on the left and
the result on the right: :guilabel:`Price after Discount`, :guilabel:`Expected Shipping`,
:guilabel:`Expected Import Duty`, :guilabel:`Expected EPR Fee`, :guilabel:`Expected Rebate`,
:guilabel:`Safety Margin`, and the :guilabel:`Expected Cost` in the vendor currency and, with
several currencies, :guilabel:`Expected Cost (Company Currency)` converted at today's rate. All
amounts are per unit of the pricelist line. The :guilabel:`Expected Cost` column can also be shown in
the vendor lists of the product, together with the optional :guilabel:`Shipping Cost Type`,
:guilabel:`Shipping Cost`, :guilabel:`Rebate Type`, :guilabel:`Rebate` and :guilabel:`EPR Fee per
Unit` columns, so the inputs of several vendor lines can be compared at a glance.

The expected cost can also be the cost basis of a pricing rule of the *Competitor Prices* app, so that a
recommended sales price never goes below the expected purchase cost plus the minimum margin (see
:ref:`pricing rules <sales/competitor-prices/pricing-rules>`).

.. screenshot:: inventory-supplier-products-expected-cost
   :menu: Purchase ‣ Configuration ‣ Vendor Pricelists ‣ (a line)
   :shows: The Expected Cost section of a vendor pricelist line with the shipping, rebate, EPR fee and
      import duty inputs on the left and the cost breakdown with the expected cost on the right.
   :highlight: The "Expected Cost" and "Expected Cost (Company Currency)" fields (red frame).
   :data: Steel plate from a Chinese vendor at 95.00 EUR, shipping 8%, rebate 2%, import duty from the
      customs tariff, safety margin 5%.
   :notes: English UI, light theme, 1440px width, crop to the Expected Cost section.

Shipping and rebate
-------------------

:guilabel:`Shipping Cost` and :guilabel:`Rebate` are each either a percentage of the price
(:guilabel:`% of Price`) or an :guilabel:`Amount per Unit` in the vendor currency. The rebate is a
later credit from the vendor, for example a monthly volume rebate that is used up in the next month.

Defaults per vendor are set on the vendor's contact form, :guilabel:`Sales & Purchase` tab, section
:guilabel:`Expected Cost Defaults`: :guilabel:`Default Shipping Cost`, :guilabel:`Default Rebate`
and :guilabel:`Preferential Origin`. New pricelist lines of the vendor take these values; existing
lines keep their own. :guilabel:`Apply to all pricelist lines of this vendor` overwrites the
shipping, rebate and preferential origin on every pricelist line of the vendor.

Import duty
-----------

:guilabel:`Import Duty` sets how the duty is estimated:

- :guilabel:`From Customs Tariff` (default): the EU duty of the product's customs tariff code for the
  origin of goods, see :doc:`../../purchase/products/customs_tariff`. The origin is the product's
  :guilabel:`Origin of Goods`, or the vendor's country if the product has none.
- :guilabel:`Manual Rate`: a fixed percentage of the customs value.
- :guilabel:`No Import Duty`.

The duty is calculated on the customs value, the price after discount plus the shipping, as customs
value includes the transport to the EU border. With :guilabel:`Preferential Origin` (the vendor
provides a proof of preferential origin, such as a statement on origin under a free trade
agreement), the lower preferential duty applies. Specific duties (per kg, per 100 kg, per piece, per
litre) use the :guilabel:`Weight` and :guilabel:`Volume` of the product; EUR amounts are converted
into the vendor currency.

No duty is estimated when the vendor is in the EU, when the vendor has no country, when the product
has no tariff code, or when the company is outside the EU. :guilabel:`Import Duty Details` explains
the rate and these cases, and warns when a rate is only an estimate (conditions, quotas, minimum or
maximum amounts).

EPR fee
-------

:guilabel:`EPR Fee per Unit` is the extended producer responsibility fee of one unit in the company
currency. It can be entered by hand. With the Hungarian EPR feature, it is filled from the
EPR components of the product, see :ref:`EPR fee in the expected cost
<l10n_hu/epr/expected-cost>`.

Safety margin
-------------

The safety margin covers price, freight and exchange rate changes. It is set for the company in
:menuselection:`Purchase --> Configuration --> Settings`, section :guilabel:`Expected Cost`,
:guilabel:`Safety Margin`, as a percentage.

Expected purchase cost on the product
-------------------------------------

On the product form, :guilabel:`General Information` tab, :guilabel:`Expected Purchase Cost` under
the :guilabel:`Cost` shows the expected cost of one unit, in the company currency and in the unit of
measure of the product. Purchase users see it, and only for a product that has a vendor pricelist
line. It is taken from the vendor pricelist line with the **lowest expected cost** among the lines
that are valid today (a line outside its start and end dates is ignored). This is not always the
line a purchase order uses: purchase orders still choose the vendor and the price after the
discount, whereas the expected cost also counts the shipping, the import duty, the EPR fee and the
rebate. A line with a higher price but a rebate can therefore be the expected cost without changing
the vendor a purchase order selects.

.. _inventory/supplier-products/net-gross:

Net and gross expected purchase cost
------------------------------------

The price on a vendor pricelist line is either a net amount or a gross amount, depending on the
:guilabel:`Included in Price` setting of the :guilabel:`Purchase Taxes` of the product. The tax
form can set it to :guilabel:`Tax Included` or :guilabel:`Tax Excluded`; when the tax leaves it
empty, the :guilabel:`Prices` setting of the company applies (:menuselection:`Accounting -->
Configuration --> Settings`, section :guilabel:`Taxes`, :guilabel:`Default Taxes`). The expected
cost is calculated from the amount as entered, and the purchase taxes of the product give the other
figure.

The :guilabel:`Prices` setting of the company decides which figure the product form shows first:

- with :guilabel:`Tax Excluded`, :guilabel:`Expected Purchase Cost` is the net amount, followed by
  the gross amount in brackets, for example `(= 125.00 Incl. Taxes)`;
- with :guilabel:`Tax Included`, it is the gross amount, followed by the net amount, for example
  `(= 100.00 Excl. Taxes)`.

The figure in brackets is left out when both amounts are the same, for example when the product has
no purchase tax.

In the product list, both amounts can be added from the optional columns menu, next to the
:guilabel:`Cost` (purchase users; hidden by default): :guilabel:`Expected Purchase Cost (Net)` and
:guilabel:`Expected Purchase Cost (Gross)`.

.. example::
   A vendor line costs 100.00 and the product has a 25% purchase tax that is :guilabel:`Tax
   Excluded`. The net amount is 100.00 and the gross amount 125.00. With the :guilabel:`Prices`
   setting :guilabel:`Tax Excluded`, the product form shows `100.00 (= 125.00 Incl. Taxes)`.

.. _inventory/supplier-products/expected-margin:

Expected margin
---------------

This feature needs the :guilabel:`Expected Margin` setting of the *Purchase* app.

The expected margin compares the sales price of a product with its expected purchase cost, before
anything is bought or sold:

| expected margin = sales price without taxes − expected purchase cost
| expected margin (%) = expected margin ÷ sales price without taxes × 100

The sales price is the :guilabel:`Sales Price` of the product without the taxes included in it; the
cost is the expected purchase cost above, as entered on the vendor line. Both are per unit of the
product and in the company currency. The percentage is a margin on the sales price, not a markup on
the cost.

On the product form, :guilabel:`Expected Margin` is shown under the :guilabel:`Expected Purchase
Cost`, with the percentage in brackets; a negative margin is shown in red. Products without a vendor
pricelist line have no expected margin, and the field is hidden. The expected purchase cost described
above is used, that is, the vendor pricelist line with the lowest expected cost valid today. For a
product with several variants, only the lines that are not limited to one variant are considered.

In the product list, the :guilabel:`Expected Margin` and :guilabel:`Expected Margin (%)` columns can
be added from the optional columns menu; grouped lists show the average percentage. The search has
two filters: :guilabel:`Negative Expected Margin` and :guilabel:`No Expected Margin`. The fields are
visible to sales and purchase users.

.. screenshot:: inventory-supplier-products-expected-margin
   :menu: Inventory ‣ Products ‣ Products (list view)
   :shows: The product list with the optional Expected Margin and Expected Margin (%) columns, and the
      Negative Expected Margin filter in the search.
   :highlight: The two margin columns (red frame).
   :data: A few products with vendor pricelist lines; one of them with a negative margin in red.
   :notes: English UI, light theme, 1440px width.

The values are stored, so products can be sorted, filtered and grouped by them. They are
recalculated when the sales price, the taxes or the product change, when a vendor pricelist line or
one of its expected cost inputs changes, when the safety margin of the company changes, and after a
customs tariff update. They are also refreshed when an exchange rate is added or changed (for
example by the automatic rate update), and once a day by a scheduled action, :guilabel:`Refresh
expected margins for exchange rates and vendor line dates`, so that a vendor line that becomes
valid or expires today is taken into account. Archived sales taxes that are still linked to a
product are ignored. To refresh the values by hand, select the products in the list and use
:menuselection:`Actions --> Recompute Expected Margin`.

.. _inventory/supplier-products/expected-margin-sales:

Expected margin on quotations and sales orders
----------------------------------------------

Every line of a quotation or sales order shows the expected cost of its product and the margin the
line leaves, so a salesperson sees at once whether a price or a discount is still above the cost.
All internal users see these figures.

In the :guilabel:`Order Lines` tab, four columns are available from the optional columns menu:

- :guilabel:`Expected Cost`: the expected cost of one unit, in the currency of the order and in the
  unit of measure of the line. Shown by default.
- :guilabel:`Expected Cost (Gross)`: the current expected purchase cost of one unit of the product
  including the purchase taxes, in the currency of your company. Hidden by default: tick it in the
  optional columns menu to show it. It follows the vendor price, so it can differ from the
  :guilabel:`Expected Cost` of the line, which is saved. It is not used in the margin.
- :guilabel:`Expected Margin (%)`: the margin as a percentage of the untaxed subtotal of the line.
  Shown by default, in red when it is negative, and empty when the subtotal is 0.
- :guilabel:`Expected Margin`: the margin as an amount in the currency of the order, in red when it
  is negative. Hidden by default: tick it in the optional columns menu to show it.

The form of an order line shows :guilabel:`Expected Cost` and :guilabel:`Expected Margin`, with the
percentage in brackets.

| expected margin = untaxed subtotal after discount − expected cost × quantity
| expected margin (%) = expected margin ÷ untaxed subtotal × 100

.. example::
   A line sells 10 units at 20.00 with a 10% discount: the untaxed subtotal is 180.00. The expected
   cost of the product is 12.00 per unit. The expected margin is 180.00 − 12.00 × 10 = 60.00, that
   is 33.33%.

The expected cost of a line is the expected purchase cost of the product described above, as
entered on the vendor line. It is taken when the product is set on the line, and again when the
product of the line is changed. A new line, also on a duplicated quotation, takes the cost of the
day. A change of the discount, the unit price, the quantity, the unit of measure or the currency
recalculates the margin from the cost saved on the line.

The saved cost does not follow later changes: a new vendor price, a new exchange rate or the
daily refresh of the product margins leave the lines of existing quotations and orders as they
are. Lines of orders that were already confirmed when the feature was installed show no cost.

A line has no expected cost and no margin when its product has no vendor pricelist line. The
columns stay empty instead of showing a margin of 100%.

.. seealso::
   :doc:`/applications/sales/sales/sales_quotations/margin`

.. screenshot:: inventory-supplier-products-sale-line-margin
   :menu: Sales ‣ Orders ‣ Quotations ‣ (a quotation) ‣ Order Lines tab
   :shows: The order lines of a quotation with the Expected Cost and Expected Margin (%) columns,
      and the optional columns menu with the Expected Margin column.
   :highlight: The two margin columns (red frame).
   :data: Two lines with vendor pricelist lines; one with a negative margin in red.
   :notes: English UI, light theme, 1440px width, crop to the order lines.

Purchase order warnings
=======================

Minimum order amount
--------------------

On a vendor's contact form, a minimum order value can be agreed:

- :guilabel:`Minimum Order Amount` with its :guilabel:`Minimum Order Currency`; and
- :guilabel:`Minimum Order Policy` — :guilabel:`No Minimum`, :guilabel:`Warn Below Minimum` or
  :guilabel:`Block Below Minimum`.

A purchase order whose total falls under the agreed minimum shows a warning naming the missing
amount. With :guilabel:`Block Below Minimum` the order cannot be confirmed until the total reaches
the minimum; with :guilabel:`Warn Below Minimum` it is only a warning. The order total is converted
into the minimum-order currency with the rate of the order date.

.. screenshot:: inventory-supplier-products-min-order
   :menu: Purchase ‣ Orders ‣ Purchase Orders ‣ (a draft order)
   :shows: A draft purchase order with the "Below Minimum Order" warning above the order lines, naming the
      minimum amount agreed with the supplier and how much is missing.
   :highlight: The warning (red frame).
   :data: Supplier with a minimum order amount of 500.00 EUR and policy "Block Below Minimum"; order total
      320.00 EUR.
   :notes: English UI, light theme, 1440px width, crop to the warning and the totals.

Supplier stock shortage
-----------------------

While a purchase order is a :guilabel:`Draft` or :guilabel:`Sent`, each line compares its quantity
against the supplier's :guilabel:`Free` stock for that product, converted into the line's purchase
unit of measure, and flags a shortage when the order asks for more than the supplier has. A
:guilabel:`Supplier Stock Warning` on the order summarises the shortages.

.. note::
   When the supplier has **no** stock line at all for a product, its stock is treated as *unknown*
   rather than zero, so no shortage is reported.

A vendor's contact form can name a :guilabel:`Supplier Stock Manager`. When a draft order for that
vendor exceeds the available supplier stock, an activity is scheduled for that user. The activity is
not recreated while the same shortage persists, and a new shortage notifies again once the previous
one has cleared.

.. screenshot:: inventory-supplier-products-shortage
   :menu: Purchase ‣ Orders ‣ Purchase Orders ‣ (a draft order)
   :shows: A draft purchase order with the supplier stock warning listing the lines that ask for more than
      the supplier's free stock, and the "Supplier Available" quantity shown on those lines.
   :highlight: The warning and the "Supplier Available" column (red frames).
   :data: One line for 50 units where the supplier has 40 free.
   :notes: English UI, light theme, 1440px width, crop to the warning and the order lines.

Barcodes and manufacturer part numbers from supplier feeds
==========================================================

Supplier catalogs mix real barcodes with supplier SKUs and manufacturer codes in the same column.
The :doc:`supplier connector <supplier_connectors>` therefore validates every incoming barcode before
it is written to a product:

- only a value that is a valid **GTIN** — EAN-8, UPC-A (12 digits), EAN-13 or GTIN-14, with a
  correct check digit — is stored as the product's :guilabel:`Barcode`; and
- the manufacturer's own code is stored in the product's :guilabel:`Manufacturer Part Number`, from
  the field of the feed mapped to it.

Only a valid GTIN is used to match a supplier's product to an existing product by barcode, so a
non-barcode code can neither end up in the barcode field nor merge two unrelated products onto one
product record.

.. note::
   The supplier catalogs are fetched by the configurable :doc:`supplier connector
   <supplier_connectors>`: every connection has its own feeds, settings, and run log, and they all
   feed the same supplier stock and the shared **SPM Statisztika** dashboard under
   :menuselection:`Purchase --> SPM`.
