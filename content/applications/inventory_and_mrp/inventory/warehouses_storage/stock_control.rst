===============================
Stock control and availability
===============================

A set of optional features tightens up how transfers and on-hand quantities are guarded and reported:
putting a transfer on hold, resetting its reservation, packaging rules, returns of shortages, a hard
stop on negative stock, a per-warehouse breakdown of on-hand, free and forecasted quantities, and a
faster mode for warehouses with thousands of locations. Each one has its own switch in
:menuselection:`Inventory app --> Configuration --> Settings`.

.. _inventory/warehouses_storage/eyssen-stock:

Holding a transfer and clearing quantities
==========================================

Go to :menuselection:`Inventory app --> Configuration --> Settings` and enable :guilabel:`Hold
Transfers` in the :guilabel:`Transfers` section. It adds the two controls below to the transfers.

Hold
----

A :guilabel:`Hold` toggle on the transfer form marks a transfer as *not to be processed*. Holding a
transfer **releases its reservation**, so the stock becomes available for other orders again;
releasing the hold reserves it back. A red :guilabel:`On Hold` ribbon marks a held transfer, and a
read-only :guilabel:`Hold Reason` explains why — filled in automatically by whatever put the
transfer on hold. Both fields are tracked in the chatter.

A held transfer is not reserved by :guilabel:`Check Availability` or by the scheduler either.

The toggle is also available as a column on the :guilabel:`Transfers` list, and the search bar
gains :guilabel:`On Hold` and :guilabel:`Off Hold` filters. A transfer that is
:guilabel:`Done` or :guilabel:`Cancelled` can no longer be held.

.. screenshot:: inventory-stock-control-hold
   :menu: Inventory ‣ Transfers ‣ (a ready transfer)
   :shows: A transfer form with the "Hold" toggle enabled, the read-only "Hold Reason" next to it and the red
      "On Hold" ribbon in the top-right corner.
   :highlight: The "Hold" toggle and the "On Hold" ribbon (red frames).
   :data: Delivery WH/OUT/00003 held with the reason "Waiting for payment".
   :module: stock
   :notes: English UI, light theme, 1440px width, crop to the header and the ribbon.

Set quantities to zero
----------------------

A :guilabel:`Set Quantities to Zero` button above the operation lines clears the reserved
quantities of a :guilabel:`Ready` transfer in one click, which is the quickest way to start a pick
over. The :guilabel:`Demand` is kept, so the transfer can simply be reserved again; lines that are
already in a package are left untouched. The button is only available while the transfer is
:guilabel:`Ready` — on any other state it reports that quantities can only be cleared when the
transfer is ready.

.. screenshot:: inventory-stock-control-set-quantities-to-zero
   :menu: Inventory ‣ Transfers ‣ (a ready transfer) ‣ Operations tab
   :shows: A ready transfer with the "Set Quantities to Zero" button above the operation lines, whose
      quantities are still filled in.
   :highlight: The "Set Quantities to Zero" button (red frame).
   :data: Delivery WH/OUT/00004 with three reserved lines.
   :module: stock
   :notes: English UI, light theme, 1440px width, crop to the button and the lines.

Reserving from packages
-----------------------

Automatic reservation can be kept away from stock that is already inside a package:

#. Go to :menuselection:`Inventory app --> Configuration --> Settings`, make sure that
   :guilabel:`Packages` is enabled in the :guilabel:`Operations` section, and enable :guilabel:`Keep
   Packages Unreserved` in the :guilabel:`Stock Rules` section.
#. Open an operation type under :menuselection:`Inventory app --> Configuration --> Operations Types`
   and tick :guilabel:`Prevent Reservation from Packages`. Operation types that are created after the
   setting was enabled start with the option ticked.

Only unpackaged stock is then reserved for the transfers of this type. Moves for which a package was
chosen explicitly are unaffected. Leave the option off on operation types that are expected to break
open packages.

.. screenshot:: inventory-stock-control-prevent-package-reservation
   :menu: Inventory ‣ Configuration ‣ Operations Types ‣ (an operation type)
   :shows: An operation type form showing the "Prevent Reservation from Packages" checkbox next to "Show
      Entire Packs".
   :highlight: The "Prevent Reservation from Packages" checkbox (red frame).
   :data: Settings "Packages" and "Keep Packages Unreserved" enabled; operation type "YourCompany: Delivery
      Orders", option ticked.
   :module: stock
   :notes: English UI, light theme, 1440px width, crop to the packages options.

.. _inventory/warehouses_storage/packaging-rules:

Packaging rules
---------------

An operation type can require that everything is packed, or that everything is unpacked, before one of
its transfers is validated. Enable :guilabel:`Packaging Rules` in the :guilabel:`Transfers` section of
the inventory settings (the row is visible when :guilabel:`Packages` is enabled), then tick one of the
two options on the operation type:

- :guilabel:`Package In`: every product of the transfer has to be in a package. Otherwise validation
  stops with *You must create a package for all products*.
- :guilabel:`Package Out`: every package has to be unpacked. Otherwise validation stops with *You must
  unpack all packages*.

The two options exclude each other: ticking one clears the other. :guilabel:`Package In` is not checked
on operation types that also have :guilabel:`Return Shortages` ticked.

.. _inventory/warehouses_storage/return-shortages:

Returning shortages
-------------------

When an operation could not process everything, the missing quantity can go back to where it was picked
instead of staying on a backorder. Enable :guilabel:`Return Shortages` in the :guilabel:`Transfers`
section of the inventory settings, then open the operation type:

- tick :guilabel:`Return Shortages`; and
- optionally choose a :guilabel:`Return Operation Type`. When it is empty, the return uses the same
  operation type.

When a transfer of this type is validated with less than its demand, the demand is set to the processed
quantity and a new transfer is created for the missing quantity, back to the location the products were
taken from. If a product had been taken from more than one location, a to-do activity named *Check the
return locations* on the new transfer lists the locations and quantities, so that a user can decide
where each quantity goes.

.. screenshot:: inventory-stock-control-operation-type-rules
   :menu: Inventory ‣ Configuration ‣ Operations Types ‣ (an operation type)
   :shows: The operation type form with "Return Shortages" ticked, the "Return Operation Type" field below it,
      and the "Package In" and "Package Out" checkboxes next to "Show Entire Packs".
   :highlight: "Return Shortages", "Return Operation Type", "Package In" and "Package Out" (red frames).
   :data: Settings "Packages", "Packaging Rules" and "Return Shortages" enabled; operation type "YourCompany:
      Pick", Package In and Return Shortages ticked.
   :module: stock
   :notes: English UI, light theme, 1440px width, crop to the option block.

Forecast on product cards
=========================

Enable :guilabel:`Forecast on Product Cards` in the :guilabel:`Stock Rules` section of the inventory
settings to show the :guilabel:`Forecasted` quantity below the quantity on hand on the cards of the
product kanban view.

Preventing negative stock
==========================

By default eYssen allows a stock quant to go negative — useful for some workflows, but often a sign
of a data-entry mistake or a missed reservation. To refuse such operations, go to
:menuselection:`Inventory app --> Configuration --> Settings` and enable :guilabel:`No Negative Stock`
in the :guilabel:`Stock Rules` section. Any stock move or adjustment that would leave a quant with a
negative quantity in an **internal** or **transit** location is then rejected, unless an explicit
override has been switched on for that product, its product category, or the location itself.

.. screenshot:: inventory-stock-control-negative-stock-setting
   :menu: Inventory ‣ Configuration ‣ Settings
   :shows: The "Stock Rules" section of the Inventory settings with the "No Negative Stock" row enabled and its
      help text ("Refuse operations that would leave less than zero, except where a location, product or
      category allows it").
   :highlight: The "No Negative Stock" setting row (red frame).
   :data: Demo company "YourCompany HU"; the setting enabled.
   :module: stock
   :notes: English UI, light theme, 1440px width, crop to the Stock Rules section.

The guard only applies to **storable** products of type :guilabel:`Goods` with :guilabel:`Track
Inventory` enabled — services and consumable-but-non-storable products are never checked.

Overrides
---------

An :guilabel:`Allow Negative Stock` checkbox is added in three places, and **any one of them**
being enabled is enough to allow negative stock for that combination:

- the product's :guilabel:`Inventory` tab (visible only for storable goods);
- the product category's :guilabel:`Logistics` group; and
- the stock location's form.

.. screenshot:: inventory-stock-control-allow-negative-product
   :menu: Inventory ‣ Products ‣ Products ‣ (a storable product) ‣ Inventory tab
   :shows: The "Allow Negative Stock" checkbox on a storable product's Inventory tab, next to the other
      logistics fields.
   :highlight: The "Allow Negative Stock" checkbox (red frame).
   :data: A storable product of type Goods; the checkbox left unticked.
   :module: stock
   :notes: English UI, light theme, 1440px width, crop to the field group. The checkbox is only shown for
      storable goods.

If none of the three overrides is enabled and an operation would push the quantity below zero,
eYssen blocks the operation with a validation error naming the product, the location and the quantity
that the operation would leave there.

.. screenshot:: inventory-stock-control-negative-stock-error
   :menu: Inventory ‣ Delivery Orders ‣ (a delivery) ‣ Validate
   :shows: The validation error raised when an operation would push a quant negative: "There is not enough of
      <product> at <location>. This operation would leave <quantity> <unit> there."
   :highlight: The error text (red frame).
   :data: A product with no override enabled, delivering more than the quantity on hand at WH/Stock.
   :module: stock
   :notes: English UI, light theme, 1440px width, crop to the error dialog.

.. note::
   The check only looks at ``internal`` and ``transit`` location usages. Customer, vendor,
   inventory-loss and production locations are not covered by this guard.

.. _inventory/warehouses_storage/advanced-stock:

Per-warehouse stock data (Advanced Stock)
==========================================

Advanced Stock precomputes, per product variant, the **on-hand**, **free** and **forecasted**
quantity in every warehouse that has been opted in, and stores the result instead of recalculating it
on every page load. This keeps product list, kanban and sale-order
views fast even on large catalogs, while still reflecting stock changes automatically.

To switch it on, go to :menuselection:`Inventory app --> Configuration --> Settings` and enable
:guilabel:`Advanced Stock` in the :guilabel:`Warehouse` section. It also installs the Sales and Purchase
applications if they are not installed yet.

.. screenshot:: inventory-stock-control-advanced-stock-settings
   :menu: Inventory ‣ Configuration ‣ Settings
   :shows: The "Advanced Stock" row of the "Warehouse" section, with the "Use Background Jobs (queue_job)" checkbox and the
      "Recompute All" button that appear underneath it once it is enabled.
   :highlight: The "Use Background Jobs (queue_job)" checkbox and the "Recompute All" button (red frames).
   :data: Advanced Stock enabled; queue_job installed.
   :module: stock_warehouse_quantity
   :notes: English UI, light theme, 1440px width, crop to the setting rows.

Per-warehouse opt-in
---------------------

Stock data is only computed for warehouses that are explicitly enabled. On each warehouse's
:guilabel:`Warehouse Configuration` tab, a :guilabel:`Stock` group exposes two switches:

- :guilabel:`Calculate WH Stock on Product` — turns on the per-warehouse computation for that
  warehouse; and
- :guilabel:`Visible WH Stock on Product` — additionally exposes that warehouse's figures as
  dynamic optional columns and search filters on the product list and search views (only available
  once calculation is enabled).

.. screenshot:: inventory-stock-control-warehouse-config
   :menu: Inventory ‣ Configuration ‣ Warehouses ‣ (a warehouse) ‣ Warehouse Configuration tab
   :shows: The "Stock" group of the Warehouse Configuration tab with the "Calculate WH Stock on Product" and
      "Visible WH Stock on Product" checkboxes, and the red banner with the "Update All" button shown after
      a switch was toggled.
   :highlight: The two checkboxes and the "Update All" button (red frames).
   :data: Warehouse "YourCompany HU" with calculation just enabled, so the banner is visible.
   :module: stock_warehouse_quantity
   :notes: English UI, light theme, 1440px width, crop to the Stock group and the banner.

Enabling :guilabel:`Visible WH Stock on Product` offers three read-only optional columns per warehouse
(on hand, free and forecasted) in the lists of products and variants, together with
:guilabel:`<quantity kind> in <Warehouse>` search filters. Because changing the configuration does
not retroactively fill the figures, a red warning banner appears on the warehouse form until the
:guilabel:`Update All` button is used to recompute everything.

Viewing the data
-----------------

On the product form, a read-only :guilabel:`Stock Data` widget on the :guilabel:`General
Information` tab lists on-hand, free and forecasted quantities for every enabled warehouse, with a
small refresh button next to it to force an immediate recompute for that product. The same widget
is shown in the product kanban and list views (as an optional column).

.. screenshot:: inventory-stock-control-stock-data-widget
   :menu: Inventory ‣ Products ‣ Products ‣ (a product) ‣ General Information tab
   :shows: The read-only "Stock Data" widget on a product form, with one line per enabled warehouse showing
      the On Hand, Free and Forecasted quantity, and the small refresh icon next to it.
   :highlight: The "Stock Data" widget and its refresh icon (red frames).
   :data: Two warehouses opted in, both holding stock of the product.
   :module: stock_warehouse_quantity
   :notes: English UI, light theme, 1440px width, crop to the widget.

.. screenshot:: inventory-stock-control-product-list-columns
   :menu: Inventory ‣ Products ‣ Products
   :shows: The products list with two per-warehouse columns enabled (e.g. "<Warehouse> On Hand" and
      "<Warehouse> Free"), and the optional-column drop-down open showing the available per-warehouse
      columns.
   :highlight: The open optional-column drop-down (red frame).
   :data: Two warehouses with "Visible WH Stock on Product" enabled; five or six products.
   :module: stock_warehouse_quantity
   :notes: English UI, light theme, 1440px width, full list view with the drop-down open.

On a sale order, opening a confirmed line's :guilabel:`Qty at Date` popover shows an extra
:guilabel:`All Warehouses` table with the same on-hand/free/forecasted breakdown, in addition to
the line-level stock widget.

.. screenshot:: inventory-stock-control-qty-at-date-popover
   :menu: Sales ‣ Orders ‣ Orders ‣ (a confirmed order)
   :shows: The "Qty at Date" popover of a confirmed sales order line, extended at the bottom with the "All
      Warehouses" table listing the on-hand, free and forecasted quantity per warehouse.
   :highlight: The "All Warehouses" table (red frame).
   :data: A confirmed sales order line for a product stocked in two warehouses.
   :module: stock_warehouse_quantity
   :notes: English UI, light theme, 1440px width, crop to the popover.

Automatic recomputation
-------------------------

The precomputed figures are kept in sync automatically whenever stock changes:

- a stock quant is created, or its quantity or reserved quantity changes;
- a stock move is confirmed, cancelled, or has its demand quantity or source/destination location
  edited (this also catches quantity shifts that move no quant, such as a reservation at a
  zero-stock warehouse); and
- a purchase order is confirmed or cancelled.

Several changes of the same product within one operation lead to a single recompute. By default the
recompute runs right after the operation has been saved, so a failure never turns an otherwise
successful operation into an error: it is logged, and the figures are corrected on the next stock
change.

.. tip::
   Enabling :guilabel:`Use Background Jobs (queue_job)` in the settings moves the recompute into
   background jobs instead, which helps avoid timeouts on large transfers. The job queue module that
   the label names has to be installed first; the setting refuses to save otherwise.

Full recompute
----------------

Besides the automatic incremental updates, the data can be rebuilt for every storable product at
once with the :guilabel:`Recompute All` button in the settings, or with a warehouse's own
:guilabel:`Update All` button (which delegates to the same full recompute). Use this after bulk
data changes, or whenever the warning banner asks for it.

Warehouses with thousands of locations
======================================

In a database with many storage locations, computing stock levels and reserving large batches of moves
can become slow. Enable :guilabel:`Large Warehouse` in the :guilabel:`Stock Rules` section of the
inventory settings to compute the stock levels in a way that suits thousands of locations and to reserve
moves in batches. The results are the same; only the speed changes.

Short names of warehouses
=========================

The :guilabel:`Short Name` of a warehouse can be up to 32 characters long.

Usage
=======

#. **Allow negative stock where it is legitimate.** Before relying on the guard, review products,
   categories and locations that need an exception (for example a location used purely for
   corrective adjustments) and tick :guilabel:`Allow Negative Stock` on the appropriate record.
#. **Opt warehouses into per-warehouse stock data.** On each warehouse that should report separate
   figures, tick :guilabel:`Calculate WH Stock on Product`, and additionally
   :guilabel:`Visible WH Stock on Product` if the per-warehouse breakdown should appear as optional
   list columns and search filters.
#. **Run a full recompute after opting in.** Use the warehouse's :guilabel:`Update All` button (or
   :guilabel:`Recompute All` in the settings) so the new warehouse's figures are filled in
   immediately instead of waiting for the next stock movement.
#. **Check stock from the product or the sale order.** Use the :guilabel:`Stock Data` widget on
   the product form, the optional per-warehouse list columns, or the extended :guilabel:`Qty at
   Date` popover on a sale order line to see on-hand, free and forecasted quantities per warehouse
   without leaving the record.
