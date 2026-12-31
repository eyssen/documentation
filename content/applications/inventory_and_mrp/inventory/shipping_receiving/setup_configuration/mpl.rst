.. _inventory/shipping_receiving/mpl:

===============
MPL integration
===============

**MPL** is the parcel service of Magyar Posta, the Hungarian postal operator. The integration
connects an eYssen webshop and warehouse directly to the MPL API v2: customers choose between home
delivery and pickup at an MPL *parcel point* (Csomagautomata, PostaPont or Postán maradó) during
checkout, the warehouse prints A6 PDF shipping labels straight from the delivery order, tracking
statuses are synchronized automatically against MPL's tracking-event catalogue, and a dedicated *MPL
COD* cash on delivery (COD) payment method transmits the amount to collect with every label. At the
end of the day, the shipments are closed in one step, and the posting list is stored.

To switch the integration on, go to :menuselection:`Sales --> Configuration --> Settings`, enable
:guilabel:`MPL (Magyar Posta) Shipping Provider` in the :guilabel:`Shipping` section, and click
:guilabel:`Save`. The setting is displayed once :guilabel:`Delivery Methods` is enabled in the same
section. It also installs the *eCommerce* and *Inventory* apps.

.. seealso::
   - :doc:`third_party_shipper`
   - :doc:`../cash_on_delivery`
   - :doc:`../delivery_payment`
   - :doc:`../delivery_status_and_dates`
   - :doc:`../payment_gated_delivery`

Account setup
=============

MPL shipping requires a business contract with Magyar Posta and access to the **MPL API v2**. The
integration authenticates with OAuth2 client credentials, so the following values must be obtained
from Magyar Posta before configuring eYssen:

- a *Client ID* / *Client Secret* pair for the **test** (sandbox) environment;
- a *Client ID* / *Client Secret* pair for the **production** environment;
- the customer accounting code (*Vevőkód*), sent with shipment and parcel-point API requests;
- the eight-character agreement number (*Megállapodásszám*) of the Magyar Posta contract.

.. tip::
   Start with the test credentials and the :guilabel:`Environment` toggle set to *Test*. eYssen
   then talks to Magyar Posta's sandbox, so labels and shipments created while testing never enter
   the real MPL network. Switch the carrier to *Production* only when the flow has been verified
   end to end.

.. _inventory/shipping_receiving/mpl-method:

Shipping method configuration
=============================

Two shipping methods are preconfigured: :guilabel:`MPL Parcel Shop` (pickup at a
parcel point) and :guilabel:`MPL Home delivery`. To review or create one, go to
:menuselection:`Inventory app --> Configuration --> Delivery Methods` and set the
:guilabel:`Provider` field to :guilabel:`MPL`. Doing so reveals two extra tabs on the form: the
:guilabel:`MPL Configuration` tab and a :guilabel:`Pricing` tab.

For the generic fields shared by every carrier — such as :guilabel:`Delivery Product`,
:guilabel:`Countries` availability or the free-over threshold — refer to
:doc:`third_party_shipper`.

.. note::
   To generate MPL shipping labels when a delivery order is validated, set the
   :guilabel:`Integration Level` option to :guilabel:`Get Rate and Create Shipment`. Labels can
   also be created manually at any time with the :guilabel:`Print MPL Label` button on the
   transfer.

.. screenshot:: setup-configuration-mpl-configuration-tab
   :menu: Inventory ‣ Configuration ‣ Delivery Methods ‣ MPL Home delivery
   :shows: An MPL shipping method form with Provider set to "MPL" and the "MPL Configuration" tab open, showing the Test and Production Client ID/Secret pairs, the Accounting Code and the Agreement Number.
   :highlight: The "MPL Configuration" tab (red frame).
   :data: Shipping method "MPL Home delivery"; use throw-away credentials.
   :notes: English UI, light theme, 1440px width.

Credentials
-----------

The fields on the :guilabel:`MPL Configuration` tab are only visible to users with
:guilabel:`Administration: Settings` rights:

- :guilabel:`Test Client ID` / :guilabel:`Test Client Secret`: the sandbox credential pair, used
  while the carrier's :guilabel:`Environment` is set to *Test*.
- :guilabel:`Production Client ID` / :guilabel:`Production Client Secret`: the live credential
  pair, used in *Production*. The secrets are masked on screen.
- :guilabel:`Accounting Code`: the Magyar Posta customer accounting code (*Vevőkód*), transmitted as
  a header with shipment registrations and parcel-point catalog queries.
- :guilabel:`Agreement Number`: the eight-character contract number (*Megállapodásszám*), transmitted
  as the sender's agreement on every shipment.

If a label is created, or a synchronization is triggered manually, without credentials for the
active environment, the operation stops with an explicit error message. The scheduled catalog
synchronization logs the failure and retries on its next run.

Delivery types
--------------

The :guilabel:`Delivery type` field on the :guilabel:`MPL Configuration` tab decides how the
carrier behaves:

.. list-table::
   :header-rows: 1
   :widths: 20 40 40

   * -
     - :guilabel:`Home delivery`
     - :guilabel:`Parcel Shop`
   * - Destination
     - The customer's delivery address.
     - An MPL parcel point chosen by the customer.
   * - Checkout
     - Behaves like any other carrier.
     - Opens the parcel-point selector; the order cannot be confirmed until a point is chosen.
   * - Label
     - Registered as a home-delivery shipment.
     - Registered for pickup at the selected point, using the point's service type.

A parcel point is one of three MPL service point types, all offered together in the selector:

- **Csomagautomata** (parcel locker) — an automated locker, typically available around the clock;
- **Postán maradó** (post office hold) — the parcel is held for collection at a post office;
- **PostaPont** — a staffed pickup location, usually operated by Magyar Posta's retail partners.

The type of the point the customer picks is stored on the sales order together with the point's
identifier and name, and is transmitted to MPL when the label is created.

The :guilabel:`Create Delivery Address for PS` option (off by default, parcel-point carriers only)
makes the webshop create a separate delivery address under the customer for the chosen parcel
point and set it as the order's shipping address. The same happens when staff pick the point with
the :guilabel:`Select on map` or :guilabel:`Search` button in the back office, so the label carries
the point's street address. When the customer later switches to another delivery method, or picks another point, the
shipping address reverts to the customer and the previous parcel-point address is archived rather
than deleted, so posted documents keep their address; archived points are never proposed as the
default delivery address of the next quotation.

Pricing
-------

The :guilabel:`Pricing` tab supports two pricing modes:

- **Banded pricing**: add one or more :guilabel:`Pricing Rules` (by weight, volume, price or
  quantity). Rules are evaluated in order and the *first* matching rule sets the shipping price; if
  no rule matches, the method remains listed at checkout but cannot be selected — eYssen shows *Not
  available for current order*.
- **Fixed fallback**: when no pricing rule is defined, the shipping price is the sales price of the
  method's :guilabel:`Delivery Product`, resolved through the order's pricelist; the
  :guilabel:`Fixed Price` field edits that product's base sales price, and pricelist rules on the
  delivery product override it per pricelist.

Standard carrier mechanics — the free-over threshold, margins and taxes — are applied on top of
both modes, exactly as for any other shipping method.

.. note::
   Selecting *any* MPL method at checkout also adds a :guilabel:`Handling service` product line to
   the order (default sales price: 2 000 in the company currency — i.e. 2 000 HUF on a Hungarian
   database — priced through the order's pricelist). The line is
   removed automatically when the customer switches to a non-MPL method. To disable this surcharge,
   set the sales price of the *Handling service* product to ``0``.

Cash on delivery
----------------

eYssen creates a payment provider named :guilabel:`MPL COD, with credit card at parcelshop or at
delivery`. Like every provider, it must be enabled and published before it appears at checkout,
and it is only offered when the website has a published MPL shipping method and the cart contains
physical products.

- The amount to collect is computed per outgoing delivery (transfer) — partial shipments, service
  lines and invoiced down payments are all handled by the shared computation described in
  :doc:`../cash_on_delivery`, and the result is stored in the :guilabel:`COD Amount` field of the
  transfer.
- The amount is transmitted as a whole number: orders in HUF are sent as-is; orders in another
  currency are converted to HUF at the current exchange rate when the label is created, and the
  order's currency code is transmitted alongside the amount. Verify foreign-currency COD orders
  with Magyar Posta before relying on this.
- The :guilabel:`COD Bank Account` field on the :guilabel:`MPL Configuration` tab is sent as the
  payout account for collected amounts.
- Which payment methods are offered together with each MPL shipping method — and the COD-specific
  checkout experience — is controlled by the per-carrier payment filtering described in
  :doc:`../delivery_payment`. Out of the box, the shipped MPL carriers only allow their own COD
  provider, so add the shop's card or wire-transfer providers to the carriers to offer a choice.
- The number of the posted invoice of the delivery, or the number of the sales order when there is no
  posted invoice, is sent with the shipment as the second customer reference (*Ügyféladat 2*).

.. important::
   When a COD shipment is split into several packages, the current integration transmits the *full*
   COD amount with every package. Ship COD orders as a single package, or verify with Magyar Posta
   how multi-package COD dispatches are collected, to avoid over-charging the customer.

Phone number validation
-----------------------

MPL requires a valid **Hungarian mobile or phone number** for every shipment. When a label is
created, eYssen takes the delivery address's :guilabel:`Mobile` number, then its
:guilabel:`Phone` number, then falls back to the parent contact, and normalizes the result to the
international ``+36`` format (numbers entered with the domestic ``06`` prefix are converted
automatically). If no number is found, or the number is not Hungarian, label creation stops with a
blocking error — the integration is domestic-only in this respect.

.. _inventory/shipping_receiving/mpl-catalog:

Parcel-point catalog
====================

The webshop selector does not query Magyar Posta on every page view. Instead, eYssen keeps a
**local catalog** of all MPL parcel points (name, address, coordinates and service point type),
kept up to date by the daily scheduled action :guilabel:`MPL: Sync Delivery Places`:

- the full list of Csomagautomata, Postán maradó and PostaPont locations is downloaded from the
  MPL API, using the credentials of a configured MPL shipping method;
- existing entries are updated in place, new ones are added, and points that no longer exist at
  Magyar Posta are removed;
- each entry records when it was last synchronized.

An order that already stores a chosen point keeps working even if that point later disappears from
the catalog — the point's identifier and name are copied onto the order at selection time.

.. tip::
   Right after installation the catalog is empty until the scheduled action first runs, so the
   searchable list of the website has nothing to show until then. The search of the back office
   does not depend on the catalog: it always asks Magyar Posta (see :ref:`below
   <inventory/shipping_receiving/mpl-backend-search>`).

Website checkout: choosing a parcel point
=========================================

When a customer selects an MPL parcel-point shipping method at checkout, a full-screen selector
opens immediately, and the checkout cannot continue until a point is chosen — a warning is shown
under the shipping method until then, and the payment step is refused with *"Sorry, we are unable
to ship your order."* and the message *"Please select an MPL parcel point before continuing."*
(home delivery is not affected). The selected point is displayed under the method, stored on
the order, and restored automatically when the customer returns to the checkout later.

The selector has two modes, decided by the website configuration:

.. list-table::
   :header-rows: 1
   :widths: 30 35 35

   * -
     - Map widget
     - Searchable list
   * - Requirement
     - :guilabel:`Google Maps API Key` set in the website settings
     - none (default)
   * - Interface
     - Magyar Posta's official *PostaPont* map widget on a Google map
     - Built-in list with type filters (Csomagautomata / Postán maradó / PostaPont), text search
       and paging
   * - Data source
     - Loaded live from Magyar Posta
     - The local :ref:`parcel-point catalog <inventory/shipping_receiving/mpl-catalog>`
   * - Service point type
     - Taken from the group the map reports for the point, and transmitted to MPL
     - Stored with the selection and transmitted to MPL

To enable the map mode, go to :menuselection:`Website --> Configuration --> Settings`, find the
:guilabel:`MPL` block and enter a :guilabel:`Google Maps API Key`. Leave the key empty to use the
searchable list, which needs no external service beyond the daily catalog synchronization.

Back-office users can pick or change the point without the webshop: the sales order and the
transfer both show an :guilabel:`MPL parcel point` field with two buttons next to it:

- :guilabel:`Select on map` opens Magyar Posta's *PostaPont* map in a full-screen
  :guilabel:`Select MPL parcel point` dialog (see :ref:`below <inventory/shipping_receiving/mpl-backend-map>`);
- :guilabel:`Search` opens the same dialog with a search by ZIP code or city (see :ref:`below
  <inventory/shipping_receiving/mpl-backend-search>`).

The field and both buttons lock once the shipment has been registered with MPL or the order is done
or cancelled. On the transfer the buttons are shown only when the transfer comes from a sales
order.

.. _inventory/shipping_receiving/mpl-backend-map:

Choosing a parcel point on the map in the back office
-----------------------------------------------------

The :guilabel:`Select on map` button shows the same *PostaPont* map as the webshop in map mode, so
it works only when a :guilabel:`Google Maps API Key` is set in the :guilabel:`MPL` block of the
website settings. Sales users do not need access to the website settings: the key of the website of
the current company is used, or, if that company has none, the key of any other website that has
one. Without a key a warning says that the map needs a Google Maps API key in the website settings
and that searching by ZIP or city still works, and the dialog closes.

Click a point on the map to select it. The point is saved on the order (the transfer uses the order
it comes from), the :guilabel:`MPL parcel point` field shows it, a confirmation is displayed, and
the page reloads. If :guilabel:`Create Delivery Address for PS` is on, the delivery address of the
order is set to the point as described above. The type of the point is taken from the group the map
reports for it: a parcel locker becomes *Csomagautomata*, a post office *Postán maradó*, and
anything else *PostaPont*. The ZIP code stored is the street ZIP code of the point, not the PO-box
code. If the map cannot be loaded, an error notification is shown.

.. _inventory/shipping_receiving/mpl-backend-search:

Searching for a parcel point in the back office
-----------------------------------------------

The :guilabel:`Select MPL parcel point` dialog has the :guilabel:`Parcel locker`, :guilabel:`Post
office hold` and :guilabel:`PostaPont` filters above a search box. All three types are selected;
click one to leave it out (at least one stays selected).

The box starts empty and the list shows *Type a ZIP or a city.* Type one of these:

- a **ZIP code** of exactly four digits, for example `1051`;
- the **name of a city** of at least three characters, written in full, for example `Szeged`.

Every search asks Magyar Posta, using the credentials of a configured MPL shipping method, and the
list shows only that answer: the points with that ZIP code, or the points of the city with exactly
that name, sorted by city and name. Each line gives the name of the point, its ZIP code, city and
address, and its type. Fifty points are listed at a time; click :guilabel:`Load more…` for the
next ones. Under the list, the count shows how many points are listed out of how many were found.
Changing a type filter searches again.

Anything else finds nothing and the list shows *No parcel points match the search.* This is the
case for a number that is not four digits long, a city of one or two characters, and a part of a
city name. A search by street address or by the name of a point is not possible. If Magyar Posta
cannot be reached or refuses the request, the message it sent is shown in the list and as a
notification.

Click a point to select it. The dialog closes and the point is stored on the order or on the
transfer.

Shipping labels
===============

Labels are generated in **A6 PDF** format, ready for label printers. Both address lines and the email
addresses of the sender and the recipient are sent to MPL. For a parcel point, the recipient on the label
is the customer, not the parcel point. If the type of the parcel point is missing and cannot be found in
the catalog, no label is created, and a message asks to select the parcel point again on the sales order.

- With the :guilabel:`Integration Level` set to :guilabel:`Get Rate and Create Shipment`,
  validating the delivery order registers the shipment with MPL automatically.
- The :guilabel:`Print MPL Label` button on the transfer creates the shipment manually at any
  time; it disappears once a label exists.
- On success, the transfer stores the :guilabel:`MPL parcel ID`, the :guilabel:`MPL parcel number`
  (when the shipment is registered by validating the transfer, the number is also copied to the
  standard tracking reference; the manual :guilabel:`Print MPL Label` button fills only the MPL
  fields) and the downloadable :guilabel:`MPL label`, and the label PDF is attached to the
  transfer's chatter together with the tracking number.

When the products are packed into several packages, one parcel is registered per package, and each
package's shipping weight is transmitted individually (weights are sent in grams, with a minimum
of 100 g and a default of 1 kg when no weight is set). When MPL returns per-package tracking
numbers, each package record stores its own number so parcels can be followed one by one;
otherwise, the packages share the shipment's tracking number.

.. important::
   :guilabel:`Print MPL Label` is not a reprint button. Pressing it clears the stored parcel data
   and registers a **new** shipment with MPL. For this reason it is hidden once a label exists;
   re-registering a shipment is only offered to users with developer mode enabled. To reprint an
   existing label, download the stored :guilabel:`MPL label` file or the chatter attachment
   instead.

.. note::
   The sender address transmitted to MPL is always the **company address**, not the warehouse
   address. Merchants shipping from several warehouses appear towards MPL under the company's
   registered address.

.. _inventory/shipping_receiving/mpl-manifest:

Closing the shipments of the day
================================

The shipments registered with MPL have to be closed before they are handed over. This creates the
posting list.

#. Go to :menuselection:`Inventory --> Operations --> MPL manifest close`, or click :guilabel:`MPL
   manifest close` on a transfer that is still open. The dialog lists all the transfers with an MPL
   parcel number that are not closed yet.
#. Clear the :guilabel:`Include` checkbox of the transfers that stay open.
#. Click :guilabel:`Close manifest`.

eYssen closes the shipments at MPL, and opens the new posting list with the PDF of the
:guilabel:`Posting list` and of the :guilabel:`Delivery note`. The PDF files are also attached to the
chatter of the transfers, and :guilabel:`MPL manifest closed` is ticked on them. All the posting lists
are found in :menuselection:`Inventory --> Operations --> MPL posting lists`.

If MPL does not confirm a shipment, it stays open, and a message in its chatter says so. Shipments with
different accounting codes cannot be closed together: close them one accounting code at a time. A label
that is created again is a new shipment, so it has to be closed again.

.. screenshot:: setup-configuration-mpl-manifest-close
   :menu: Inventory ‣ Operations ‣ MPL manifest close
   :shows: The "MPL manifest close" dialog with three open MPL shipments, their customer, carrier, tracking number and source document, and the Include checkbox cleared on one of them.
   :highlight: The "Include" column and the "Close manifest" button (red frames).
   :data: Three deliveries with an MPL parcel number that are not closed; throw-away tracking numbers.
   :module: delivery_mpl
   :notes: English UI, light theme, 1440px width, crop to the dialog.

Tracking and statuses
=====================

The tracking page of Magyar Posta can be opened from eYssen: enter its address in the :guilabel:`Tracking
Link` field of the shipping method, with `<shipmenttrackingnumber>` in place of the parcel number. The
:guilabel:`Tracking` button of the transfer, the customer portal and the shipping email then open the
page of the parcel.

eYssen contains MPL's tracking-event catalogue — 46 states across the pickup,
processing, transport and delivery phases — as editable records under
:menuselection:`Inventory app --> Configuration --> MPL Delivery States`, each with a
:guilabel:`State Code`, :guilabel:`State Category`, :guilabel:`MPL State Name` and a
:guilabel:`Delivered State` checkbox.

Statuses are refreshed automatically by two scheduled actions, each running every three hours:

- :guilabel:`Picking: Update MPL tracking information` polls every transfer that has an MPL parcel
  number and is not yet done or cancelled;
- :guilabel:`Package: Update MPL tracking information` polls individual packages, up to 50 per
  run, spacing repeat checks of the same package by the configured :guilabel:`Tracking Check
  Interval` (default: 60 minutes).

The latest state, its code and its timestamp are shown on the transfer (:guilabel:`Parcel state`,
:guilabel:`Parcel state code`, :guilabel:`Parcel state date`) and on each package; the transfer
also has an :guilabel:`Update MPL Status` button for an on-demand refresh.

Two automations build on the state catalogue:

- **Delivered date**: when a tracking event maps to a state whose :guilabel:`Delivered State` box
  is checked, the date the customer actually received the goods is stamped on the transfer (the
  actual customer receipt date), using the delivery timestamp reported by MPL. This feeds the
  order-level delivery progress described in :doc:`../delivery_status_and_dates`.
- **Auto-validation**: on the operation type (:menuselection:`Inventory app --> Configuration -->
  Operations Types`), the :guilabel:`Validation on MPL Delivery` group offers
  :guilabel:`Validate Picking on Delivery` together with a :guilabel:`Validate on MPL States`
  list. Once *every* package of a transfer reaches one of the selected states, the transfer is
  validated automatically. This enables a deferred-validation flow: leave the delivery order open
  after printing the label, let the scheduled actions follow the parcel, and have eYssen close the
  transfer when MPL reports delivery.

.. warning::
   When using the deferred-validation flow, set the shipping method's :guilabel:`Integration Level`
   to :guilabel:`Get Rate` (or untick :guilabel:`Generate Shipping Labels` on the operation type).
   With :guilabel:`Get Rate and Create Shipment`, the automatic validation registers the shipment
   with MPL a *second* time, because the :guilabel:`Print MPL Label` button does not fill the
   standard tracking reference that suppresses the validation-time registration.

.. important::
   None of the 46 shipped states is pre-flagged as delivered. Tick :guilabel:`Delivered State` on
   the terminal *Kézbesített* (delivered) rows after installation — otherwise neither the
   delivered-date stamping nor a delivery-based auto-validation setup has any effect.

.. note::
   The transfer-level scheduled action deliberately skips transfers that are already done. If
   deliveries are validated immediately at shipping time, tracking keeps refreshing only through
   the package-level action and the manual :guilabel:`Update MPL Status` button.

Configuration
=============

Checklist to take MPL live:

#. Enable :guilabel:`MPL (Magyar Posta) Shipping Provider` in :menuselection:`Sales --> Configuration
   --> Settings`.
#. On each MPL shipping method (:menuselection:`Inventory app --> Configuration --> Delivery
   Methods`), fill in the :guilabel:`MPL Configuration` tab: credentials for the chosen
   :guilabel:`Environment`, :guilabel:`Accounting Code`, :guilabel:`Agreement Number` and — for COD — the :guilabel:`COD Bank Account`.
#. Choose the :guilabel:`Delivery type` per method, set up the :guilabel:`Pricing` tab, and
   publish the methods on the website.
#. Enable and publish the :guilabel:`MPL COD, with credit card at parcelshop or at delivery`
   payment provider, and review each carrier's enabled payment providers (see
   :doc:`../delivery_payment`).
#. In :menuselection:`Website --> Configuration --> Settings`, :guilabel:`MPL` block: optionally
   set a :guilabel:`Google Maps API Key` for the map selector, and adjust the
   :guilabel:`Tracking Check Interval` if needed.
#. Under :menuselection:`Inventory app --> Configuration --> MPL Delivery States`, tick
   :guilabel:`Delivered State` on the delivered rows.
#. Optionally configure auto-validation on the outgoing operation type
   (:guilabel:`Validate Picking on Delivery` + :guilabel:`Validate on MPL States`).
#. Set the sales price of the :guilabel:`Handling service` product (``0`` disables the checkout
   surcharge).
#. Let the daily :guilabel:`MPL: Sync Delivery Places` scheduled action populate the parcel-point
   catalog that the website list uses, or run the scheduled action by hand. The back-office
   selector needs no catalog: it searches by ZIP code or city.

Usage
=====

#. A customer checks out on the website and picks an MPL shipping method. For a parcel-point
   method, the selector opens and the customer chooses a Csomagautomata, Postán maradó or
   PostaPont location; the checkout is blocked until a point is selected.
#. The customer pays — with the *MPL COD* method, or any other provider enabled for the carrier —
   and the chosen parcel point is stored on the sales order.
#. The warehouse processes the delivery order. Validating it (or pressing :guilabel:`Print MPL
   Label`) registers the shipment with MPL, computes the COD amount when applicable, and attaches
   the A6 PDF label — with per-package tracking numbers when MPL provides them.
#. At the end of the day, the warehouse :ref:`closes the shipments
   <inventory/shipping_receiving/mpl-manifest>` and prints the posting list.
#. The scheduled actions follow the parcel through MPL's tracking states. When a state flagged as
   :guilabel:`Delivered State` is reached, the customer receipt date is stamped, and — if
   configured on the operation type — the transfer is validated automatically.
