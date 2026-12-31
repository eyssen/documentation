==========================
Multi-warehouse operations
==========================

Companies that stock the same products in more than one warehouse need three things that the
standard setup does not fully provide out of the box: a controlled way to move goods *between*
warehouses through an arbitrary number of pick/pack/ship steps, the ability to source individual
sales order lines from different warehouses instead of one warehouse per order, and a webshop whose
availability is computed from several warehouses (or from explicit stock rules) instead of a single
warehouse. This page describes the features that add all three. Each one has its own switch, listed
under :ref:`multi_warehouse/configuration`.

Key features
============

Inter-warehouse transfers
--------------------------

.. screenshot:: inventory-multi-warehouse-transfer-draft
   :menu: Inventory ‣ Transfers ‣ Internal Transfers ‣ New
   :shows: A draft internal transfer form with the Source Warehouse, Destination Warehouse and Carrier
      filled in, and the "Create Picking" button in the header.
   :highlight: The "Create Picking" button (red frame).
   :data: Source "YourCompany HU", destination "Store", carrier "GLS"; transfer reference IT000001.
   :module: stock_internal_transfer
   :notes: English UI, light theme, 1440px width, crop to the header and the main fields.

An :guilabel:`Internal Transfer` record represents one shipment of goods from a **Source
Warehouse** to a **Destination Warehouse**, both of which must be flagged as usable for internal
transit (see :ref:`multi_warehouse/configuration`). The record is automatically classified as an
:guilabel:`Intracompany transfer` or an :guilabel:`Intercompany transfer` depending on whether the
two warehouses belong to the same company, and it carries a required :guilabel:`Carrier`, a
sequence-based transfer reference (``IT000001``, …), an optional :guilabel:`Description` and a
rollup of the transferred quantities (:guilabel:`Sum Qty`). Both warehouses must belong to the same
company, unless :guilabel:`Transfers Between Companies` is enabled in the settings.

An internal transfer moves through the following states: :guilabel:`Draft` →
:guilabel:`Waiting for Source Warehouse` → :guilabel:`Source Processing` → :guilabel:`In Transit`
→ :guilabel:`Destination Processing` → :guilabel:`Done` (with a :guilabel:`Reconciliation
Required` side state and a :guilabel:`Cancelled` state). Only draft transfers can be deleted.
:guilabel:`Cancel` is available as long as every picking of the transfer is a draft, cancelled or
waiting for another operation.

- For an **intracompany** transfer, :guilabel:`Create Picking` generates the first stock picking
  directly, using the first configured out-step of the source warehouse.
- :guilabel:`Start Transfer` confirms the first picking and moves the transfer to
  :guilabel:`Waiting for Source Warehouse`.
- For an **intercompany** transfer, :guilabel:`Create Orders` creates the orders of both companies
  instead, see :ref:`multi_warehouse/between-companies`.

.. screenshot:: inventory-multi-warehouse-transfer-list
   :menu: Inventory ‣ Transfers ‣ Internal Transfers
   :shows: The Internal Transfers list with records in different states (Draft, Waiting for Source Warehouse,
      In Transit, Done), so the coloured state badges are visible, next to the transfer reference, the source
      and destination warehouse and the carrier.
   :highlight: The "State" column (red frame).
   :data: Four internal transfers, one per state.
   :module: stock_internal_transfer
   :notes: English UI, light theme, 1440px width, full list view.

Multi-step routing between warehouses
--------------------------------------

.. screenshot:: inventory-multi-warehouse-warehouse-steps
   :menu: Inventory ‣ Configuration ‣ Warehouses ‣ (a warehouse) ‣ Inter Warehouse Transfer tab
   :shows: The "Inter Warehouse Transfer" tab with "Can be used for internal transit" ticked, a populated
      Out Steps list and In Steps list, and the validity banner below them.
   :highlight: The two step lists and the validity banner (red frames).
   :data: Two out steps (Pick, Ship) and two in steps (Receive, Store) on the warehouse "YourCompany HU";
      the banner reads "Step settings are valid."
   :module: stock_internal_transfer
   :notes: English UI, light theme, 1440px width, crop to the tab.

Each warehouse that can act as a source or destination of an internal transfer defines its own
chain of :guilabel:`Out Steps` (how goods leave the warehouse toward the transit location) and
:guilabel:`In Steps` (how goods arrive from the transit location into the warehouse). Every step
points to an :guilabel:`Operation Type`, and the step's source and destination location are read
from that operation type.

The system automatically renumbers and validates the chain whenever steps are added, edited or
removed:

- the **first** out step must start at the warehouse's stock location, and the **last** out step
  must end at a *transit* location;
- the **first** in step must start at a *transit* location, and the **last** in step must end at
  the warehouse's stock location;
- consecutive steps must connect (each step's destination must equal the next step's source), and
  the chain may not contain loops.

The warehouse form shows a live validity banner summarizing any problem found; the
:guilabel:`Inter Warehouse Transfer` fields other than the toggle stay hidden until
:guilabel:`Can be used for internal transit` is ticked. As the transfer's pickings are validated
one by one, the next picking in the chain is created automatically — carrying over the open moves
and the packages — until the goods reach the destination warehouse's stock location, at which point
the transfer is marked :guilabel:`Done`, or :guilabel:`Reconciliation Required` if any quantity was
under-delivered along the way.

.. screenshot:: inventory-multi-warehouse-pickings-chain
   :menu: Inventory ‣ Transfers ‣ Internal Transfers ‣ (an in-progress transfer) ‣ Pickings tab
   :shows: The Pickings tab of a confirmed internal transfer, listing one picking per step with different
      statuses, ending with a Done picking at the destination warehouse.
   :highlight: The chain of pickings and their statuses (red frame).
   :data: Four pickings: two Done at the source, one In Transit, one Ready at the destination.
   :module: stock_internal_transfer
   :notes: English UI, light theme, 1440px width, crop to the tab.

.. screenshot:: inventory-multi-warehouse-warehouse-steps-list
   :menu: Inventory ‣ Configuration ‣ Warehouse Steps
   :shows: The standalone "Warehouse Steps" list with rows for several warehouses, showing the Warehouse,
      Direction (In/Out), Operation Type, Source Location and Destination Location columns.
   :highlight: None.
   :data: Two warehouses, each with two out steps and two in steps.
   :module: stock_internal_transfer
   :notes: English UI, light theme, 1440px width, full list view.

.. note::
   The :guilabel:`Create Steps from Template` selector on the warehouse form does not fill in the
   steps. To reuse the steps of an existing warehouse, create the new one with the
   :ref:`New Store wizard <multi_warehouse/new-store>`.

.. _multi_warehouse/between-companies:

Transfers between companies
---------------------------

With :guilabel:`Transfers Between Companies` enabled in the settings, the destination can be a
warehouse of another company. The goods then change owner with a sales order and a purchase order:

#. A user of the sending company with access to the Inventory application clicks :guilabel:`Create
   Orders` on the draft transfer. This creates the :guilabel:`Source Order`, a quotation of the sending
   company, and the :guilabel:`Destination Order`, a request for quotation of the receiving company. Both
   are shown on the :guilabel:`Orders` tab of the transfer. The transfer moves to :guilabel:`Waiting for
   Source Warehouse`.
#. Add the products and prices to the sales order and confirm it. Its deliveries are linked to the
   transfer, which moves to :guilabel:`Source Processing`.
#. When the delivery to the customer location is validated, the lines of the sales order are copied to the
   purchase order, the purchase order is confirmed, and its receipt lists what was shipped, package by
   package. A further shipment gets a receipt of its own.
#. The receiving company validates the receipt, and the transfer moves on to :guilabel:`Done`.

Each company needs a contact for the other one. It is found by its name and ZIP code; if there is no
match, the button stops with a message that names the missing contact. The same applies to the address of
the destination warehouse.

.. screenshot:: inventory-multi-warehouse-transfer-orders
   :menu: Inventory ‣ Transfers ‣ Internal Transfers ‣ (an intercompany transfer) ‣ Orders tab
   :shows: An intercompany transfer in the state "Waiting for Source Warehouse" with the "Orders" tab open,
      showing the Source Order and the Destination Order.
   :highlight: The "Orders" tab with the two orders (red frame).
   :data: Setting "Transfers Between Companies" enabled; two companies with valid transfer steps on one
      warehouse each; "Create Orders" already clicked.
   :module: stock_internal_transfer_intercompany
   :notes: English UI, light theme, 1440px width, crop to the header and the tab.

Packaging, unpacking and reverse pickings
-------------------------------------------

The operation types of the transfer steps can use the general rules of the Inventory application:

- :ref:`Package In and Package Out <inventory/warehouses_storage/packaging-rules>` require that
  everything is packed or unpacked before a picking is validated. When :guilabel:`Package In` is ticked
  on the operation type of a step, the transfer's carrier is copied onto the picking automatically.
- :ref:`Return Shortages <inventory/warehouses_storage/return-shortages>` sends the quantity that could
  not be processed back with a **reverse picking** on the chosen :guilabel:`Return Operation Type`. The
  reverse picking belongs to the transfer and is listed on its :guilabel:`Pickings` tab. The products go
  back to the locations from which the first picking of the transfer took them. If a product came from
  more than one location, a to-do activity on the reverse picking asks to check where each quantity goes.

Shipping internal transfers with a carrier
------------------------------------------

.. screenshot:: inventory-multi-warehouse-picking-header
   :menu: Inventory ‣ Transfers ‣ Internal Transfers ‣ (a transfer) ‣ Pickings tab ‣ (a picking)
   :shows: A picking that belongs to an internal transfer, with the "Validate" and "Print" buttons and the
      "View Int.Transfer" smart button in the button box.
   :highlight: The "View Int.Transfer" smart button (red frame).
   :data: One leg of the transfer IT000001, in the Ready state.
   :module: stock_internal_transfer
   :notes: English UI, light theme, 1440px width, crop to the header and button box.

Pickings that belong to an internal transfer are confirmed, reserved and cancelled by the transfer.
Their :guilabel:`Mark as Todo`, :guilabel:`Check Availability`, :guilabel:`Return` and
:guilabel:`Cancel` buttons are therefore hidden, except that a reverse picking keeps :guilabel:`Mark as
Todo` and :guilabel:`Check Availability`. A :guilabel:`View Int.Transfer` smart button opens the
transfer; the sales order and the purchase order of a transfer between companies have the same button.

When a delivery method with **own labels** or with **GLS** prints the shipping label for a picking that
belongs to an internal transfer, the pickup and delivery addresses are the addresses of the *transfer's*
source and destination warehouses instead of the address of a customer. On GLS labels the name is
preceded by the warehouse's company (``<Company> - <Contact>``), so the label clearly shows which
company location is shipping or receiving. Nothing has to be enabled for this.

.. screenshot:: inventory-multi-warehouse-gls-package
   :menu: Inventory ‣ Transfers ‣ Internal Transfers ‣ (a transfer) ‣ Pickings tab ‣ (a GLS leg) ‣ (package)
   :shows: A package of an internal-transfer outgoing picking shipped through GLS, showing its GLS parcel
      number and tracking status.
   :highlight: The GLS parcel number and tracking status (red frame).
   :data: One package with a GLS parcel number; use a throw-away parcel number, not a real one.
   :module: stock_internal_transfer_delivery_gls
   :notes: English UI, light theme, 1440px width, crop to the package fields.

A leg shipped with GLS can validate itself: tick :guilabel:`Validate Picking on Delivery` on its
operation type and choose the :guilabel:`Validate on GLS States` that count, see
:doc:`../shipping_receiving/setup_configuration/gls`. In a transfer between companies, the GLS parcel
numbers are carried over to the packages of the receiving company. An internal transfer can be found by
its :guilabel:`Package Number` or :guilabel:`Tracking Number` in the transfer list.

Splitting sales orders across warehouses
------------------------------------------

.. screenshot:: inventory-multi-warehouse-so-line-warehouse
   :menu: Sales ‣ Orders ‣ Quotations ‣ New
   :shows: A quotation whose order-line list shows the per-line "Warehouse" column, with two lines set to
      two different warehouses.
   :highlight: The "Warehouse" column (red frame).
   :data: Line 1 from "YourCompany HU", line 2 from "Store".
   :module: sale_line_warehouse
   :notes: English UI, light theme, 1440px width, crop to the order lines. The column requires the Multiple
      Warehouses group.

With :guilabel:`Sale Multiple Warehouse` enabled, **sales order lines** have a required
:guilabel:`Warehouse` field of their own, defaulting to the warehouse of the order. This
lets a single order be delivered from several warehouses at once — for example, one order line
shipped from the main warehouse and another from a regional one — instead of forcing the whole order
onto a single :guilabel:`Warehouse` at header level:

- changing the order-level :guilabel:`Warehouse` field propagates that warehouse to every existing
  order line;
- each line generates its delivery from its own warehouse; and
- the :guilabel:`Make to Order` indicator on a line follows that line's own warehouse route, not
  the order's.

The :guilabel:`Warehouse` column is only shown to users in the **Multiple Warehouses** group, which
eYssen enables automatically once a company has more than one warehouse, and becomes read-only once
the order leaves the :guilabel:`Quotation` / :guilabel:`Quotation Sent` stage.

Webshop stock availability
--------------------------

The :guilabel:`Stock Rules of the Shop` feature decides what availability the webshop shows, based
on the pre-aggregated per-warehouse figures of :ref:`Advanced Stock
<inventory/warehouses_storage/advanced-stock>` (see :doc:`stock_control`). A :guilabel:`Stock Mode`
field on the website selects between two modes:

- :guilabel:`Per Warehouse` — availability is the total across the warehouses listed in the
  website's :guilabel:`Warehouses` field. This replaces the standard single
  :guilabel:`Warehouse` of the webshop, and falls back to it when the list is empty.
- :guilabel:`Rule-based` — availability is computed from explicit stock filters, which makes it
  possible to distinguish *what can be shipped now* from *what is on its way*.

.. screenshot:: inventory-multi-warehouse-website-stock-mode
   :menu: Website ‣ Configuration ‣ Settings
   :shows: The "Shop - Products" section of the website settings with the standard "Warehouse" field, the
      "Stock Mode" selector set to "Per Warehouse", and the "Warehouses" tags field below it holding
      two warehouses.
   :highlight: The "Stock Mode" selector and the "Warehouses" field (red frames).
   :data: Website "eYssen Shop"; warehouses "YourCompany HU" and "Store".
   :module: website_sale_stock_rule
   :notes: English UI, light theme, 1440px width, crop to the Shop - Products section. The Stock Mode
      selector is only visible to users in the Multiple Warehouses group.

Rule-based mode
~~~~~~~~~~~~~~~

In :guilabel:`Rule-based` mode the website defines up to four availability levels. Each level has
its own stock filter and its own :guilabel:`Quantity Type` — :guilabel:`Free to Use (On Hand -
Reserved)`, :guilabel:`On Hand` or :guilabel:`Forecasted`:

- :guilabel:`Available` — always active; this is the quantity the webshop treats as sellable.
- :guilabel:`Immediate`, :guilabel:`Short Term` and :guilabel:`Long Term` — each switched on
  separately, for showing longer delivery promises next to the immediately sellable quantity.

A fifth, independent rule covers business customers:

- :guilabel:`B2B Stock` — when enabled, a separate availability is computed from the selected
  :guilabel:`Storage Categories`, optionally narrowed further by a :guilabel:`Domain Override`.

.. screenshot:: inventory-multi-warehouse-website-stock-rules
   :menu: Website ‣ Configuration ‣ Settings
   :shows: The website settings with "Stock Mode" set to "Rule-based", showing the "Available" block with its
      Quantity Type and filter, the "Immediate", "Short Term" and "Long Term" toggles, the "B2B Stock"
      toggle with its Storage Categories field, and the "Recompute Stock" button at the bottom.
   :highlight: The "Available" block and the "Recompute Stock" button (red frames).
   :data: Available = Free to Use with no extra filter; Immediate enabled with Forecasted; B2B Stock enabled
      with the storage category "Wholesale".
   :module: website_sale_stock_rule
   :notes: English UI, light theme, 1440px width, crop to the rule blocks.

.. important::
   - A level whose filter is empty finds no stock, so set the filter of :guilabel:`Available` before
     the shop uses this mode.
   - Changing any of these settings does not recompute the stored figures. A warning banner appears
     in the settings until the :guilabel:`Recompute Stock` button is used.

.. note::
   The availability shown on a product page and the check performed when a quantity is added to the
   cart are both read live from stock, so a reservation made by a confirmed sales order is
   reflected immediately even between two recomputations.

.. _inventory/warehouses_storage/shop-filter-variant-stock:

Shop filters that follow the stock of the variants
--------------------------------------------------

By default, a shop filter finds every product that offers the selected value, even when that variant
is sold out: a visitor who filters on size `36` also sees shoes of which only size `37` is left. To
find only the products that are available in the selected value:

#. Go to :menuselection:`Website --> eCommerce --> Attributes` and open the attribute, for example
   `Size`.
#. Tick :guilabel:`Filter shop by variant stock`.

The option is set per attribute and is off by default.

.. important::
   Leave the option off for attributes that do not create variants, such as a brand. With the option
   on, their values would no longer find any product.

A value then matches a product when a variant with that value has an available quantity above zero
on the current website. The quantity follows the :guilabel:`Stock Mode` of the website: the free
quantity (on hand minus reserved) of its :guilabel:`Warehouses`, or the filter and the
:guilabel:`Quantity Type` of the :guilabel:`Available` level in :guilabel:`Rule-based` mode. These
products always match:

- products whose inventory is not tracked;
- products that can be sold when they are out of stock.

When several values of the attribute are selected, one of them in stock is enough. If the shop uses
the Theme Prime theme, the product counts next to the filter values follow the same rule.

Back-in-stock notifications per website
---------------------------------------

When a visitor subscribes to a *back in stock* notification on a product page, the subscription
remembers the website (shop) the visitor was on. A customer can subscribe once per product and
website. The scheduled availability check then sends the *The product is now available* email only
when the quantity available **on that shop** is positive, instead of judging every subscription by
the first website's stock.

.. _multi_warehouse/new-store:

Creating a store from a template warehouse
------------------------------------------

Opening a new shop of a chain means creating a warehouse, its address, the internal transfer steps
that supply it and, usually, a point of sale. The :guilabel:`New Store` wizard does this in one step
by copying a warehouse that is already set up correctly. Enable :guilabel:`New Store Wizard` in the
:guilabel:`Transfers` section of the inventory settings; it is then available to inventory managers
under :menuselection:`Inventory --> Configuration --> Warehouse Management --> New Store`.

.. screenshot:: inventory-multi-warehouse-new-store-wizard
   :menu: Inventory ‣ Configuration ‣ Warehouse Management ‣ New Store
   :shows: The New Store dialog with Store Name, Short Name, Store Company, Supplying Company and
      Template Warehouse on the left, the Address group on the right, and the Create Point of Sale
      option with the Point of Sale Template below.
   :highlight: The "Template Warehouse" field and the "Create" button (red frames).
   :data: Store "Marbella Store", short name "MBS", store company and supplying company "YourCompany HU",
      template warehouse "Budapest Store", point of sale template "Budapest Store".
   :module: stock_warehouse_setup, stock_warehouse_setup_pos
   :notes: English UI, light theme, 1440px width, crop to the dialog.

Fill in the dialog:

- :guilabel:`Store Name` and :guilabel:`Short Name`: the name and the short code of the new
  warehouse.
- :guilabel:`Store Company`: the company that owns the new warehouse (the current company by
  default).
- :guilabel:`Supplying Company`: the company that ships goods to the store. Keep it equal to the store
  company when the store belongs to the company that supplies it.
- :guilabel:`Template Warehouse`: a store whose internal transfer steps are already valid (the step
  settings banner of its :guilabel:`Inter Warehouse Transfer` tab is green). Only such warehouses
  are offered.
- The :guilabel:`Address` of the store: :guilabel:`Street`, :guilabel:`Street2`, :guilabel:`Zip`,
  :guilabel:`City`, :guilabel:`State / Province` and :guilabel:`Country`. ZIP and city are
  required.
- With the Point of Sale application installed, :guilabel:`Create Point of Sale` (on by default)
  and an optional :guilabel:`Point of Sale Template`, a point of sale of the store company whose
  payment methods, journals and settings are copied.

Click :guilabel:`Create`. The wizard then:

#. creates a delivery address for the store under the store company's contact;
#. creates the warehouse with the same reception and delivery steps as the template;
#. copies the operation types, the locations that belong to the template warehouse and the In and Out
   internal transfer steps of the template, so the new warehouse can be used immediately as a source or
   destination of internal transfers (see :ref:`multi_warehouse/configuration`);
#. when the store company differs from the supplying company, creates a delivery address for the
   store on the supplying company, under the contact of the store company. That contact is found by
   its name and ZIP code, so it has to exist on the supplying company first;
#. creates the point of sale of the store, using the new warehouse, when requested;
#. opens the new warehouse.

The wizard stops with an explanatory message when the template has no valid internal transfer steps,
when one of its operations uses a location outside the template warehouse, or when the contact of the
store company does not exist on the supplying company.

.. note::
   For a store that belongs to another company than the supplying one, consignment is switched on
   automatically for the new delivery address of the supplying company when the consignment feature is
   installed (see :doc:`consignment`): a consignment location is created for the store, and goods sent
   to it stay owned by the supplying company until the store sells them. The contact of the store
   company on the supplying company must have consignment enabled beforehand; otherwise the wizard asks
   you to turn it on. Without the consignment feature, no stock locations are created on the supplying
   company.

.. _multi_warehouse/configuration:

Configuration
=============

#. **Enable multi-warehouse mode.** Creating a second warehouse for a company
   (:menuselection:`Inventory --> Configuration --> Warehouses --> New`) automatically activates the
   :guilabel:`Storage Locations` setting and grants the **Multiple Warehouses** access group to
   internal users. The per-line :guilabel:`Warehouse` column on sales orders and the website's
   :guilabel:`Stock Mode` field are only visible to users in this group.
#. **Switch on the internal transfers.** Go to :menuselection:`Inventory --> Configuration -->
   Settings` and enable :guilabel:`Transfers Between Warehouses` in the :guilabel:`Transfers` section.
   For warehouses of different companies, also enable :guilabel:`Transfers Between Companies`; it
   installs the Sales and Purchase applications if they are not installed yet.
#. **Flag the warehouses used for internal transfers.** On each source and destination warehouse
   (:menuselection:`Inventory --> Configuration --> Warehouses`), open the
   :guilabel:`Inter Warehouse Transfer` tab and check :guilabel:`Can be used for internal
   transit`.
#. **Configure the Out/In step chain** for each of those warehouses in the same tab (or globally
   under :menuselection:`Inventory --> Configuration --> Warehouse Steps`), picking an
   :guilabel:`Operation Type` per step. The banner on the warehouse form must turn green
   (:guilabel:`Step settings are valid.`) before the warehouse can be used as a transfer source or
   destination: only warehouses with a valid, transit-enabled step chain are offered there.
#. **Set packaging behavior on the relevant operation types.** Enable :guilabel:`Packaging Rules` and
   :guilabel:`Return Shortages` in the settings, then open the operation types
   (:menuselection:`Inventory --> Configuration --> Operations Types`): tick :guilabel:`Package In` on
   outgoing steps that must be packed before shipping (e.g. before handing off to GLS),
   :guilabel:`Package Out` on incoming steps that must be fully unpacked, and :guilabel:`Return
   Shortages` (with an optional dedicated :guilabel:`Return Operation Type`) wherever short deliveries
   should generate a reverse picking automatically.
#. **Enable per-line warehouses on quotations.** Go to :menuselection:`Sales --> Configuration -->
   Settings` and enable :guilabel:`Sale Multiple Warehouse` in the :guilabel:`Shipping` section. The
   :guilabel:`Warehouse` order-line column appears as soon as the Multiple Warehouses group (step 1) is
   active.
#. **Configure webshop availability.** Go to :menuselection:`Website --> Configuration --> Settings`,
   scroll to the :guilabel:`Shop - Products` section and enable :guilabel:`Stock Rules of the Shop`; this
   also installs :ref:`Advanced Stock <inventory/warehouses_storage/advanced-stock>`. Then set
   :guilabel:`Stock Mode` and either list the website's :guilabel:`Warehouses` or define the availability
   rules and finish with :guilabel:`Recompute Stock`.

Usage
=====

Running an internal transfer
------------------------------

#. Go to :menuselection:`Inventory --> Transfers --> Internal Transfers` and create a new record.
#. Set the :guilabel:`Source Warehouse`, :guilabel:`Destination Warehouse` and :guilabel:`Carrier`.
   The :guilabel:`Type` (:guilabel:`Intracompany transfer` / :guilabel:`Intercompany transfer`) is
   computed automatically from the two warehouses' companies.
#. For an intracompany transfer, click :guilabel:`Create Picking`, then open the picking and add
   the products and quantities to move; for an intercompany transfer, click :guilabel:`Create
   Orders` and continue with the sales order as described in
   :ref:`multi_warehouse/between-companies`.
#. For an intracompany transfer, click :guilabel:`Start Transfer` to confirm the first picking. The transfer moves to
   :guilabel:`Waiting for Source Warehouse`.
#. Process and validate each picking in turn from the :guilabel:`Pickings` tab (or from the
   picking's own :guilabel:`View Int.Transfer` smart button). Each validated picking automatically
   spawns the next step's picking until the goods reach the destination warehouse, at which point
   the transfer reaches :guilabel:`Done`.
#. If a picking is under-delivered on an operation type with :guilabel:`Return Shortages` ticked, a
   reverse picking is created for the shortfall automatically; if it needs manual attention
   (multiple source locations), a to-do activity is scheduled on that reverse picking.

Selling from multiple warehouses on one order
-------------------------------------------------

#. On a sales order, add order lines as usual. Each line defaults to the :guilabel:`Warehouse` of the
   order.
#. Show or edit the :guilabel:`Warehouse` column on the order line list (or set it on each line's
   form) to route individual lines to a different warehouse, as long as the order is still a
   quotation.
#. Confirm the order — each line generates its delivery from its own warehouse.

Selling across several warehouses on the webshop
----------------------------------------------------

#. Set the website's :guilabel:`Stock Mode` and its :guilabel:`Warehouses` (or availability rules)
   as described in :ref:`multi_warehouse/configuration`. With availability rules, then click
   :guilabel:`Recompute Stock`.
#. On the shop, the availability shown for a storable product reflects the configured warehouses or
   rules instead of a single warehouse.
#. When a customer adds a quantity to the cart, it is validated against the same figure.
