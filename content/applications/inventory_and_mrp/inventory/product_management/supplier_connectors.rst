===================
Supplier connectors
===================

The supplier connector brings the catalog, the purchase prices, the stock levels, and the images of
a wholesaler into eYssen, keeps them up to date, and can send purchase orders to the supplier and
read back its order confirmations, shipping notices, and invoices. It is a single configurable
connector: the connections, their feeds, and the field mappings are set up on the user interface,
for any supplier. It works on top of :doc:`Supplier stock and data <supplier_products>`: the
connector fills the same vendor lines and supplier stock that are described on that page.

Ready-made templates are available for the suppliers *Audiospecialista*, *DRO*, *Hurtel*, *Partner
Telekom*, *Rodeshop*, *Thomax*, and *Vision Software* (see :ref:`supplier-connectors/templates`).
Each of them is an ordinary connection created from a template.

.. note::
   - To switch the connector on, enable :guilabel:`Supplier Feeds` in the :guilabel:`Products` section
     of :menuselection:`Purchase --> Configuration --> Settings`. The setting is displayed once
     :guilabel:`Supplier Product Management` is enabled. It also installs the *Inventory* and
     *eCommerce* apps.
   - Its menus are under :menuselection:`Purchase --> SPM --> Connector`.
   - Purchase users can consult the connections, items, runs, and documents. Setting up the
     connections, feeds, and field mappings, launching runs, and seeing the credentials is reserved
     for the members of the :guilabel:`Supplier Connector Manager` group (it includes the purchase
     user rights; the administrator is a member by default).
   - Three settings run code or read the server: a :ref:`Python expression
     <supplier-connectors/transforms>` transform, a feed of the :guilabel:`File on the server`
     transport, and the :guilabel:`Message Template` of an outgoing feed. Only a system
     administrator can create or change them.
   - In a multi-company database, each user only sees the connections of the companies selected
     in the company switcher.

The :menuselection:`Purchase --> SPM --> Connector` menu contains:

- :guilabel:`Connections`: the suppliers connected, with their settings. The list also shows the
  archived connections, greyed, with an :guilabel:`Active` column; the :guilabel:`Active` and
  :guilabel:`Archived` filters narrow it down;
- :guilabel:`Supplier Items`: the products of the suppliers as their feeds describe them (the
  *staging* data);
- :guilabel:`Runs`: the log of every feed load and product synchronization;
- :guilabel:`Supplier Categories`: the categories of the suppliers, and where they are mapped;
- :guilabel:`Supplier Documents`: the order confirmations, shipping notices, and invoices received;
- :guilabel:`Sent Messages`: the purchase orders and product listings sent to the suppliers;
- :guilabel:`Value Maps` and :guilabel:`Load Template` (managers only).

.. _supplier-connectors/principle:

How the connector works
=======================

#. **Feed load.** An incoming *feed* of a connection downloads a file or calls a web service, reads
   its records, and turns each of them into an *item* according to its :ref:`field mapping
   <supplier-connectors/mapping>`. The items are stored in :menuselection:`Purchase --> SPM -->
   Connector --> Supplier Items`; the products are not touched at this stage. An item that did not
   change since the previous load is not written again, and a source that did not change at all
   (same file) is not read: the run ends with the :guilabel:`Source Unchanged` status.
#. **Product synchronization.** The changed items are carried over to the products: the item is
   matched with an existing product or a new product is created, then the product data, the
   vendor line, and the supplier stock are updated, according to the settings of the
   :ref:`Products <supplier-connectors/products>` and :ref:`Pricing <supplier-connectors/pricing>`
   tabs.
#. **Images.** The pictures of the items are downloaded in the background into the main image and
   the extra images of the products.

All of this is driven by one scheduled action, :guilabel:`Supplier Connector: run due feeds`, which
runs every five minutes. At each call, it starts the first feed whose :guilabel:`Next Run` is due,
sends the waiting purchase orders and listings, synchronizes the changed items, and downloads
images, within a fixed time budget; it calls itself again as long as work remains. Two feeds of the
same connection never run at the same time.

.. _supplier-connectors/templates:

Create a connection from a template
===================================

Go to :menuselection:`Purchase --> SPM --> Connector --> Load Template`. In the dialog:

- select a :guilabel:`Template`, or upload a :guilabel:`Template File` (a template exported from
  another connection or database);
- choose the :guilabel:`Supplier` of the new connection;
- optionally, enter a :guilabel:`Connection Name` (empty: the name of the template).

Click :guilabel:`Create Connection`. The new connection is created **archived**: it appears greyed
in the :guilabel:`Connections` list. Fill in its access data, its purchase currency, and its
default supplier location, then activate it with the :guilabel:`Active` toggle. The
:guilabel:`Notes` tab of the connection repeats the instructions of the template, i.e., what has to
be filled in.

The templates delivered with the connector:

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Template
     - Content
   * - :guilabel:`Audiospecialista`
     - One XML file loaded over HTTP, with the master data, the net prices, and the stock. The feed
       has no images and no categories. Fill in the address of your feed (the :guilabel:`Location`
       of the feed), the purchase currency, and the default supplier location. The purchase price is
       the promotional transfer price when the feed gives one, otherwise the transfer price.
   * - :guilabel:`DRO`
     - One combined XML file (master data, price, and stock), downloaded over FTP. The CN code of the
       feed is written to the HS code of the new products, and the producer becomes the brand.
   * - :guilabel:`Hurtel`
     - A full XML file (master data, prices, images, and stock per size) and a light XML file that
       refreshes the stock only. Every size is an item, and the sizes of one product are variants
       told apart by the *Size* attribute. The names and descriptions are read in English; Polish,
       Hungarian, and German are stored as translations when those languages are installed.
   * - :guilabel:`Partner Telekom`
     - One XML file with the master data, price, stock, and images. The names and descriptions are
       read in English.
   * - :guilabel:`Rodeshop`
     - A JSON web service: a feed of the products (master data, prices, stock, and the main image)
       and a feed that sends purchase orders. Fill in the :guilabel:`API Key / Token` of the
       connection, the e-mail address of your webshop as the value of the `email` parameter in the
       :guilabel:`Request Parameters` tab of both feeds, the purchase currency, and the default
       supplier location. The :guilabel:`Message Template` of the order feed needs the shipping and
       payment method numbers and the first and last name of the contact (only a system
       administrator can edit it). The supplier gives no order confirmation, shipping notice, or
       invoice.
   * - :guilabel:`Thomax`
     - A master / price CSV file and a separate stock CSV file, joined on the product ID.
   * - :guilabel:`Vision Software`
     - The SOAP web service of the supplier's *Vision Software* system: products, price list, stock
       changes, barcodes, images, and invoices, plus the sending of purchase orders and of the
       product listing. The product, stock, and barcode feeds ask for the changes since their last
       successful run. The *Vision prices by payment class* feed is archived: activate it instead of
       the price list when the prices depend on the payment class.

.. caution::
   The :guilabel:`Rodeshop` template follows the supplier's API documentation and has not been run
   against the live service. Check the first product load and the first purchase order it sends.

To reuse a connection elsewhere, click :guilabel:`Export Template` on the connection form and
download the file. The template holds the structure of the connection; the credentials, the
company, the supplier, the currencies, the locations, the markup bands, the schedules, and the
users are left out.

.. warning::
   Check the feed locations before sharing an exported template: an address may carry a
   customer-specific part.

.. screenshot:: inventory-supplier-connectors-load-template
   :menu: Purchase ‣ SPM ‣ Connector ‣ Load Template
   :shows: The Load Template dialog with the "Template" field set to "Hurtel", the "Template File"
      upload field empty, the "Supplier" and "Connection Name" fields, the note that the new
      connection is created archived, and the "Create Connection" button.
   :highlight: The "Template" and "Supplier" fields (red frame).
   :data: Template "Hurtel", supplier "Hurtel Sp. z o.o.".
   :notes: English UI, light theme, crop to the dialog.

A connection can also be created from scratch with :guilabel:`New` in :menuselection:`Purchase -->
SPM --> Connector --> Connections`.

.. _supplier-connectors/connection:

The connection
==============

The header of the connection form contains :guilabel:`Name`, :guilabel:`Active`,
:guilabel:`Supplier`, :guilabel:`Company`, and the :guilabel:`Last Run Status` and
:guilabel:`Last Run Date`. The smart buttons open the :guilabel:`Items` of the connection, the items
:guilabel:`Without Product`, and the :guilabel:`Runs`.

The :guilabel:`Access` group holds what the feeds of the connection use to log in (visible to the
managers only):

- :guilabel:`Base URL`: the prefix of the HTTP feeds whose location is not a full URL; for SOAP
  feeds, the WSDL address when the feed has none;
- :guilabel:`HTTP Authentication`: :guilabel:`User and password`, :guilabel:`API key in a header`,
  :guilabel:`API key in the URL`, :guilabel:`Bearer token`, or empty when the HTTP feeds need no
  authentication, with the matching :guilabel:`User` and :guilabel:`Password`, or
  :guilabel:`Key Name` (the name of the header or URL parameter) and :guilabel:`API Key / Token`;
- :guilabel:`FTP / SFTP Host`, :guilabel:`FTP / SFTP Port` (empty: the standard port), and
  :guilabel:`FTP over TLS`. FTP and SFTP always log in with the :guilabel:`User` and
  :guilabel:`Password`;
- :guilabel:`SFTP Host Key Fingerprint`: the `SHA256:...` fingerprint of the SFTP server's key. A
  connection attempt without it fails and reports the fingerprint the server presented;
- :guilabel:`Our Customer Number`: how the supplier identifies the company. It can be sent as a
  request parameter and used in the order templates.

The header buttons:

- :guilabel:`Synchronise Products`: queues the product synchronization of the changed items (see
  :ref:`supplier-connectors/products`);
- :guilabel:`Synchronise Everything Again`: marks every item of the connection as changed, and
  queues the synchronization, e.g., after changing the pricing or the field policies;
- :guilabel:`Send Listing`: see :ref:`supplier-connectors/listing`;
- :guilabel:`Export Template`: see :ref:`supplier-connectors/templates`.

.. _supplier-connectors/feeds:

Feeds
=====

A connection has one or more feeds, listed in its :guilabel:`Feeds` tab. An *incoming* feed reads
data from the supplier; an *outgoing* feed sends a message to the supplier.

.. screenshot:: inventory-supplier-connectors-feed-form
   :menu: Purchase ‣ SPM ‣ Connector ‣ Connections ‣ (a connection) ‣ Feeds tab ‣ (a feed)
   :shows: The form of an incoming CSV feed with the Source, Format, Role, Paging and Schedule
      groups, the "Run Now" and "Test Run" buttons in the header, and the Field Mapping tab with a
      few mapping lines (External key, Name, Purchase price, Stock quantity (total)).
   :highlight: The "Run Now" and "Test Run" buttons and the "Schedule" group (red frames).
   :data: Feed "Thomax stock", CSV, Encoding cp1250, Delimiter ";", Run Every 2 Hours.
   :notes: English UI, light theme, 1440px width.

Source
------

- :guilabel:`Direction`: :guilabel:`Incoming` or :guilabel:`Outgoing`.
- :guilabel:`Carries`: what the feed holds: :guilabel:`Products, prices, stock`, :guilabel:`Purchase
  order`, :guilabel:`Order confirmation / status`, :guilabel:`Shipping notice`,
  :guilabel:`Invoice`, or :guilabel:`Product listing (which items we sell)`.
- :guilabel:`Transport`: :guilabel:`HTTP(S)`, :guilabel:`FTP / FTPS`, :guilabel:`SFTP`,
  :guilabel:`SOAP web service`, :guilabel:`File on the server`, :guilabel:`E-mail to the
  supplier`, or :guilabel:`Sent by hand (status tracking only)`. The last two are meant for
  outgoing feeds.
- :guilabel:`Location`: for HTTP, a full URL or a path appended to the :guilabel:`Base URL` of the
  connection; for FTP / SFTP, the path of the file on the server (for an outgoing feed: the
  directory); for SOAP, the WSDL address (empty: the :guilabel:`Base URL`); for a file on the
  server, its absolute path.
- :guilabel:`SOAP Method`: the method called (SOAP only, required).
- :guilabel:`Error Element`: where the answer carries an error message, when it has one (e.g.,
  `error/message`). An answer with a value there fails the run with that message.

Format
------

- :guilabel:`Format`: :guilabel:`CSV`, :guilabel:`XML`, :guilabel:`JSON`, or :guilabel:`Form
  fields`. :guilabel:`Form fields` is only for an outgoing HTTP feed: the :guilabel:`Message
  Template` gives one `name=value` per line, and the request parameters are sent as form fields
  together with them.
- CSV: :guilabel:`Encoding` (e.g., `utf-8`, `utf-8-sig`, `cp1250`, `iso-8859-2`),
  :guilabel:`Delimiter` (a single character; write `tab` for a tabulator), :guilabel:`Quote
  Character` (empty when the file does not quote its values), and :guilabel:`First Row Is a
  Header` (the mapping then refers to the columns by their name).
- XML: :guilabel:`Record Element`, the name of the element holding one record, or a path ending in
  it (e.g., `offer/products/product`).
- JSON: :guilabel:`Record List`, the dotted path of the list holding the records (e.g.,
  `data.items`); empty when the document itself is the list.
- :guilabel:`Split Records On` (XML and JSON product feeds): the path of a repeating element inside
  a record (e.g., `sizes/size`). The record then gives one item per such element; a mapping source
  starting with `>` is read from that element, any other from the record.

Role
----

For a product feed:

- :guilabel:`Creates Items`: records with an unknown key become new items. When not set (e.g., a
  stock-only feed), such records are only counted (:guilabel:`Unknown Items` on the run).
- :guilabel:`Decides Which Items Exist`: the items of the connection that this feed no longer lists
  are marked as :guilabel:`Vanished` (see :ref:`supplier-connectors/safeguards`). A vanished item
  that comes back in the feed is :guilabel:`Present` again.

For every incoming feed, :guilabel:`Runs Only After` names another feed: this feed is not started
until the other one has completed at least once (e.g., a stock feed after the master data feed).

Paging and request parameters
-----------------------------

For paged HTTP sources, :guilabel:`Page Parameter` is the request parameter carrying the page
number; the pages are requested from the :guilabel:`First Page Number` until one holds no record.
:guilabel:`Page Size Parameter` and :guilabel:`Page Size` optionally set the number of records per
page.

The :guilabel:`Request Parameters` tab (HTTP and SOAP) lists the parameters sent with the request.
Each :guilabel:`Parameter` takes its value from:

- :guilabel:`Fixed value`: the :guilabel:`Value` entered;
- :guilabel:`API key / token of the connection`;
- :guilabel:`Our customer number at the supplier`;
- :guilabel:`Time of the last successful run (UTC)`: to ask for the changes since the previous run.
  The :guilabel:`Value` is sent until the feed has succeeded once, and :guilabel:`Date Format` is
  the `strftime` format of the time (e.g., `%Y-%m-%d %H:%M:%S`; empty: ISO 8601).

Schedule
--------

- :guilabel:`Run Every` and the unit (:guilabel:`Minutes`, :guilabel:`Hours`, or
  :guilabel:`Days`). Leave it empty to run the feed only by hand.
- :guilabel:`Next Run`: when the feed is started next. It moves on as soon as a run starts, and
  again when the run ends.
- :guilabel:`Maximum Runs` within a number of hours: a limit on the number of runs, e.g., when the
  supplier limits the number of calls per day. Empty: no limit.
- :guilabel:`Last Successful Run`.

The feeds of an archived connection, and archived feeds, are never started by the schedule.

.. _supplier-connectors/run:

Run and test a feed
-------------------

- :guilabel:`Run Now` queues the feed: it starts within a few minutes in the background, even if
  the source did not change since the previous run. It is refused when the feed it depends on has
  not completed yet, or when its run limit is reached.
- :guilabel:`Test Run` downloads the beginning of the source (at most 2 MB) and shows its first ten
  records, raw and mapped, without storing anything. Use it to check a new field mapping.

Before a run, the feed checks its configuration. A missing setting stops it with the message
*Feed (name) cannot run yet. Missing: ...*, followed by what is missing, e.g., the location of the
source, the encoding or the delimiter of the CSV file, the record element of the XML file, the
field mapping, a mapping line for the external key, the host or the credentials of the connection.

.. _supplier-connectors/mapping:

Field mapping
=============

The :guilabel:`Field Mapping` tab of an incoming feed tells where each value is read in a record.
Each line has:

- :guilabel:`Source`: for CSV, the column name of the header row, or `#3` for the third column; for
  XML, a path relative to the record, e.g., `price/@net` or `name[@lang='hu']`. Leave it empty for
  a constant (set by a transform);
- :guilabel:`Target`: where the value goes (see below);
- :guilabel:`Extra Key`: for the :guilabel:`Extra data` target, the name under which the value is
  kept;
- :guilabel:`Language`: for the name and the description, the language the line carries. Lines
  without a language give the product's own name and description; the others are stored as
  translations, for the languages installed in the database;
- :guilabel:`Required`: the record is rejected when this value is empty;
- :guilabel:`Repeating Path`: for image, stock line, and attribute targets read from a repeating
  element, the path of that element relative to the record; the source is then relative to each
  such element;
- :guilabel:`Group`: for image, stock line, and attribute targets read from flat columns, the lines
  sharing the same group build one entry together (e.g., the name and the value columns of an
  attribute);
- :guilabel:`Transforms`: the steps applied to the value, in order (see below).

Every product feed needs a line for the :guilabel:`External key`, the identifier of the item at the
supplier. The main targets of a product feed are:

- identification: :guilabel:`External key`, :guilabel:`Parent key (variants)`, :guilabel:`Supplier
  product code`, :guilabel:`Barcode`, :guilabel:`Manufacturer part number`, :guilabel:`Brand`;
- description: :guilabel:`Name`, :guilabel:`Description`, :guilabel:`Category`, :guilabel:`Unit of
  measure`, :guilabel:`VAT rate`, :guilabel:`Weight`, :guilabel:`Length`, :guilabel:`Width`,
  :guilabel:`Height`;
- price and stock: :guilabel:`Currency`, :guilabel:`Purchase price`, :guilabel:`Recommended sales
  price`, :guilabel:`Stock quantity (total)`, and, for a stock detailed per location,
  :guilabel:`Stock line: location`, :guilabel:`Stock line: type`, :guilabel:`Stock line:
  quantity`, :guilabel:`Stock line: expected date`;
- media and attributes: :guilabel:`Image: URL`, :guilabel:`Image: sequence`, :guilabel:`Attribute:
  name`, :guilabel:`Attribute: value`;
- :guilabel:`Extra data`: any other value, kept under its :guilabel:`Extra Key` (see
  :guilabel:`Extra Product Fields` below).

The document feeds use the :guilabel:`Document: ...` and :guilabel:`Document line: ...` targets (see
:ref:`supplier-connectors/documents`).

A record that cannot be read (e.g., an empty required value) is skipped and reported in the log of
the run; the other records are loaded.

.. _supplier-connectors/transforms:

Transforms
----------

The :guilabel:`How To Fill In` column of a transform explains its arguments.

.. list-table::
   :header-rows: 1
   :widths: 38 62

   * - Transform
     - Arguments
   * - :guilabel:`Trim spaces`, :guilabel:`Lower case`, :guilabel:`Upper case`, :guilabel:`Clean
       HTML`, :guilabel:`Read a number (comma or point decimals)`, :guilabel:`Keep only a valid
       barcode (GTIN)`
     - None.
   * - :guilabel:`Replace text`
     - :guilabel:`Argument 1`: the text to find; :guilabel:`Argument 2`: its replacement.
   * - :guilabel:`Extract with a regular expression`
     - The pattern. The first group is kept, or the whole match when the pattern has no group.
   * - :guilabel:`Add a prefix`, :guilabel:`Add a suffix`
     - The text put in front of or after the value.
   * - :guilabel:`Read a number`
     - The decimal separator of the source, and its thousands separator.
   * - :guilabel:`Append another field`
     - The source expression of the other field, and the separator.
   * - :guilabel:`Multiply`, :guilabel:`Divide`, :guilabel:`Round`
     - The multiplier, the divisor, or the number of decimals.
   * - :guilabel:`Read a date`
     - The format of the source, e.g., `%Y.%m.%d`.
   * - :guilabel:`Read a yes/no value`
     - The values meaning yes, comma separated, and the values meaning no.
   * - :guilabel:`Look up in a value map`
     - The code of the value map, and what to do with a value that is not in the map: `keep`,
       `empty` (the default), or `error`.
   * - :guilabel:`Constant`, :guilabel:`Default when empty`
     - The value used whatever the source holds, or only when the source is empty.
   * - :guilabel:`Take another field when empty`
     - The source expression of the other field, read when the source is empty (e.g., a promotional
       price, otherwise the regular price).
   * - :guilabel:`Python expression`
     - An expression: `value` is the current value, and `get('expression')` reads another field of
       the record. Only a system administrator can create or change it.

The value maps are maintained in :menuselection:`Purchase --> SPM --> Connector --> Value Maps`:
each line has a :guilabel:`Map` (the code that the transform refers to), a :guilabel:`Source Value`,
and a :guilabel:`Target Value`. A source value can only appear once in a map.

.. _supplier-connectors/products:

Products
========

The product synchronization runs after every feed load when :guilabel:`Synchronise Products
Automatically` is ticked in the :guilabel:`Products` tab of the connection; otherwise, only when
:guilabel:`Synchronise Products` is clicked. Only the items that changed are processed.

Matching and creation
---------------------

An item that is not linked to a product yet is looked up among the existing products with the
:guilabel:`Matching Rules (in this order)`. Each rule matches on:

- :guilabel:`The supplier's product code on a vendor line`: a vendor line of the connection's
  supplier with the same product code;
- :guilabel:`Barcode`: only when the code of the feed is a valid GTIN;
- :guilabel:`Manufacturer part number`;
- :guilabel:`Internal reference`: the supplier product code of the item compared with the internal
  reference of the products.

A rule only matches when exactly one product has the code: when two products share it, the item is
left for a person to decide. A connection without matching rules does not look up existing
products. The same article sold by several wholesalers can thus be a single product with several
vendor lines, when the connections match it, e.g., on the barcode.

When no product matches, :guilabel:`Create Missing Products` decides: :guilabel:`Always`,
:guilabel:`Only when the supplier has it in stock`, or empty to never create a product (the item
waits until a product is chosen by hand). A new product is a storable goods product that can be
sold and purchased. An item is not created as a product either when it has no name, or when
:guilabel:`Create Only With A Markup Band` is ticked and no markup band covers its price; the reason
is shown on the item in :guilabel:`Synchronisation Problem`.

To link an item by hand, open it in :menuselection:`Purchase --> SPM --> Connector --> Supplier
Items` (filter :guilabel:`Without Product`) and choose its :guilabel:`Product Variant`: the item is
then synchronized again with that product.

Field policies
--------------

The :guilabel:`Field Policies` say when a product field is written from the feed: :guilabel:`Always`
(at every synchronization), :guilabel:`Only when the product is created`, or :guilabel:`Never`. The
fields are :guilabel:`Name`, :guilabel:`Website description`, :guilabel:`Internal reference`,
:guilabel:`Barcode`, :guilabel:`Manufacturer part number`, :guilabel:`Weight`, :guilabel:`Sales
price`, :guilabel:`Cost`, :guilabel:`Categories`, :guilabel:`Attributes`, and :guilabel:`Images`.

.. important::
   A field without a policy is written when the connector creates the product and left alone
   afterwards. To keep, e.g., the sales price or the cost in step with the supplier's prices, give
   these fields the :guilabel:`Always` policy. A product matched with an existing one only receives
   the fields with the :guilabel:`Always` policy.

The barcode is only written when it is a valid GTIN. An empty value of the feed never clears a field
of the product.

Other product settings
----------------------

- :guilabel:`Delivery Lead Time (days)`: written on the vendor lines. Empty: left as it is.
- :guilabel:`When An Item Vanishes`: what happens when an item disappears from the feed:
  :guilabel:`Set the supplier stock to zero`, :guilabel:`Archive the vendor line` (and zero the
  stock), :guilabel:`Archive the product when it has no other vendor and no stock` (the vendor line
  is archived too), or empty to do nothing.
- :guilabel:`Variants`: :guilabel:`Items sharing a parent key are variants` turns the items with the
  same :guilabel:`Parent key (variants)` into the variants of one product; the
  :guilabel:`Variant Attributes` (comma separated, e.g., `Size, Colour`) are the item attributes
  that tell the variants apart. Empty: every item is a product of its own.
- :guilabel:`Brand Attribute`: the name of the product attribute that receives the brand of the item
  (e.g., `Brand`). Empty: the brand is not put on the product. The other attributes of the item
  become attributes of the product.
- :guilabel:`Set The Unit Of Measure`: a new product gets the unit of measure whose name matches the
  feed's. Units cannot be changed on existing products.
- :guilabel:`Set Taxes From The VAT Rate`: a new product gets the customer and vendor tax of the
  company whose percentage equals the feed's VAT rate. Only meaningful when the supplier's rate is
  the one of your own country.
- :guilabel:`Extra Product Fields`: writes a value of the :guilabel:`Extra data` of the item
  (:guilabel:`Extra Key`) into a :guilabel:`Product Field`, :guilabel:`Always` or :guilabel:`Only
  when the product is created`. Only text, number, and yes/no fields of the product can receive
  extra data.

Vendor line and supplier stock
------------------------------

Every linked item keeps a vendor line of the connection's supplier on its product, with the
supplier product code (or the external key), the supplier's product name, the purchase price and
its currency, and the delivery lead time.

The stock of the item is recorded as :doc:`supplier stock <supplier_products>` on this vendor line:

- a stock detailed per location goes to the supplier location of the supplier whose name is the
  location of the feed. When there is no such location, it is created if :guilabel:`Create Unknown
  Supplier Locations` is ticked, otherwise the stock goes to the default location;
- a single total goes to the :guilabel:`Default Supplier Location`. Without a default location, the
  stock is not stored, and the item reports *Stock not stored: the connection has no default
  supplier location.*;
- the stock lines that the feed no longer lists are archived.

Images
------

An image is downloaded into the main image of the product when it has none, otherwise into its extra
images. With the default policy of the :guilabel:`Images` field, only the products created by the
connector receive images. :guilabel:`Remove Images That Left The Feed` also deletes the extra image
of a picture that is no longer in the feed. :guilabel:`Retry Failed Images` (tab
:guilabel:`Categories, Stock, Images`) tries the failed downloads again.

.. _supplier-connectors/pricing:

Pricing
=======

The :guilabel:`Pricing` tab defines the prices written on the products:

- :guilabel:`Purchase Currency`: the currency of the purchase prices when the feed does not name one
  (or names one that is not active). The prices are converted to the company currency at the rate
  of the day;
- :guilabel:`Sales Price From`: :guilabel:`The supplier's recommended price`, :guilabel:`Purchase
  price plus the markup bands`, or empty to never touch the sales price;
- :guilabel:`Create Only With A Markup Band`: an item whose purchase price falls into no band is not
  created as a product;
- :guilabel:`Round Sales Price To` (e.g., `10` or `0.05`; empty: no rounding), with the
  :guilabel:`Rounding Direction` (:guilabel:`Nearest`, :guilabel:`Up`, or :guilabel:`Down`) and the
  :guilabel:`Rounding Shift`, added after rounding: rounding to `100` with a shift of `-10` gives
  prices ending in 90;
- the :guilabel:`Markup Bands`: :guilabel:`Purchase Price Below` (the upper bound of the band,
  exclusive, in the company currency; empty on the open-ended top band), :guilabel:`Markup Type`
  (:guilabel:`Percent` or :guilabel:`Fixed amount`), and :guilabel:`Markup`. The band with the
  lowest bound above the purchase price applies.

The :guilabel:`Cost` of the product is the purchase price converted to the company currency, without
markup.

.. example::
   With the bands *below 5,000: fixed 1,500*, *below 50,000: 35%*, and *(empty): 20%*, rounding to
   `100` :guilabel:`Up` with a shift of `-10`, a product bought for the equivalent of 12,000 gets a
   sales price of 12,000 × 1.35 = 16,200 → **16,290**.

.. screenshot:: inventory-supplier-connectors-pricing
   :menu: Purchase ‣ SPM ‣ Connector ‣ Connections ‣ (a connection) ‣ Pricing tab
   :shows: The Pricing tab with "Purchase Currency" EUR, "Sales Price From" set to "Purchase price
      plus the markup bands", the Rounding group (100, Up, -10), and three markup bands.
   :highlight: The markup bands list (red frame).
   :data: Bands: below 5,000 fixed 1,500; below 50,000 percent 35; empty percent 20.
   :notes: English UI, light theme, 1440px width.

.. _supplier-connectors/categories:

Categories
==========

The categories of the items are listed in :menuselection:`Purchase --> SPM --> Connector -->
Supplier Categories`, one line per :guilabel:`Supplier's Category` and connection, with the number of
its :guilabel:`Items`. In the :guilabel:`Categories, Stock, Images` tab of the connection:

- :guilabel:`Create eCommerce Categories Automatically`: the first time a category is met, an
  eCommerce category with the same name is created (with its parents, when a separator is set) and
  mapped;
- :guilabel:`Category Path Separator`: the text between the levels of the supplier's category path,
  e.g., ``>`` with a space on each side;
- :guilabel:`New Categories Reviewed By`: this user gets an activity *Map the new supplier category*
  for every new category that has no mapping.

In the list, choose the :guilabel:`eCommerce Category` and the :guilabel:`Product Category` of each
supplier category. A category without a mapping of its own uses the one of its parent; the
:guilabel:`eCommerce Category Used` and :guilabel:`Product Category Used` columns show the result,
and :guilabel:`Mapping` whether it is :guilabel:`Mapped` or :guilabel:`Not mapped` (filter
:guilabel:`Not Mapped`). Changing a mapping queues the products of the category, and of the
categories below it, for the next synchronization, and marks the review activities as done. The
eCommerce categories are added to the products; the ones added by hand are kept. The categories are
written according to the :guilabel:`Categories` field policy.

.. _supplier-connectors/safeguards:

Safeguards and log
==================

A feed that :guilabel:`Decides Which Items Exist` marks the items it no longer lists as vanished.
To protect against a truncated or broken file, the :guilabel:`Safeguards` tab of the connection
skips this step when:

- the feed holds fewer items than the :guilabel:`Minimum Share of Items Seen (%)` (default `50`) of
  the items currently present (`0`: no such check);
- more records than the :guilabel:`Maximum Share of Failed Records (%)` (default `5`) of the items
  currently present could not be read (`0`: no such check);
- the feed is empty (always).

The run then ends :guilabel:`Done With Warnings` with the message *Missing items were not marked as
vanished*, followed by the reason.

Every feed load (:guilabel:`Feed load`) and product synchronization (:guilabel:`Product
synchronisation`) creates a run in :menuselection:`Purchase --> SPM --> Connector --> Runs`, with
its feed, who started it (:guilabel:`Manual` or :guilabel:`Scheduled`), its status
(:guilabel:`Running`, :guilabel:`Done`, :guilabel:`Source Unchanged`, :guilabel:`Done With
Warnings`, or :guilabel:`Failed`), its duration, and counters: records read and failed, items
created, updated, unchanged, unknown, and vanished, products created, matched, and updated, prices
and stock lines updated, items left without product, and the documents received. The
:guilabel:`Log` lists the warnings and errors of individual records. A run cut short (e.g., by a
server restart) is marked :guilabel:`Failed` with *Interrupted before it could finish.* at the next
run of the connection.

:guilabel:`Keep Runs For (days)` deletes the finished runs older than this; empty keeps them forever.

.. screenshot:: inventory-supplier-connectors-run
   :menu: Purchase ‣ SPM ‣ Connector ‣ Runs ‣ (a finished feed load)
   :shows: The form of a feed load run with its status, start and finish time, duration, source size,
      the Result counters (records read, items created / updated / unchanged / vanished), and a few
      warning lines in the Log.
   :highlight: The status and the counters (red frames).
   :data: A run "Done With Warnings": 5,214 records read, 3 failed, 12 items created, 340 updated.
   :notes: English UI, light theme, 1440px width.

Supplier items
==============

:menuselection:`Purchase --> SPM --> Connector --> Supplier Items` shows the data of the suppliers as
read from the feeds: identification, price and stock, measures, the linked :guilabel:`Product`,
:guilabel:`Product Variant`, and :guilabel:`Vendor Line`, the :guilabel:`Stock Lines`, the
:guilabel:`Images` with their download status, and the :guilabel:`Extra Data`. The
:guilabel:`Waiting To Be Synchronised` group shows which parts changed since the last
synchronization. The filters :guilabel:`Present`, :guilabel:`Vanished`, :guilabel:`Without
Product`, :guilabel:`With A Problem`, :guilabel:`In Stock`, and :guilabel:`Waiting To Be
Synchronised` help to work through them.

.. _supplier-connectors/orders:

Sending purchase orders
=======================

A connection sends purchase orders through its outgoing feed carrying :guilabel:`Purchase order`.
Such a feed has, in its :guilabel:`Sending` group, depending on the transport: :guilabel:`HTTP
Method` (:guilabel:`POST` or :guilabel:`PUT`), :guilabel:`Payload Parameter` (HTTP: the form field
carrying the message, empty sends it as the request body; SOAP: the argument carrying the message;
not shown for the :guilabel:`Form fields` format),
:guilabel:`File Name` and :guilabel:`E-mail Subject` (`{order}` stands for the order number), and
:guilabel:`Order Number In The Answer` (where the answer carries the supplier's own order number,
e.g., `order/id`). The :guilabel:`Message Template` tab holds the QWeb template of the message.

In the :guilabel:`Orders` tab of the connection:

- :guilabel:`Send Orders`: :guilabel:`When the purchase order is confirmed`, or empty to send the
  orders only with the button on the purchase order;
- :guilabel:`Sending Attempts`: how many times a failed sending is tried (empty: once). The attempts
  are spaced out, from five minutes on, doubling each time;
- :guilabel:`Order E-mail Address`: where e-mailed orders go (empty: the supplier's own address).

On a purchase order of a supplier that has an active connection with an order feed, the
:guilabel:`Supplier Order Status` is displayed under the vendor reference: :guilabel:`Not sent`,
:guilabel:`Waiting to be sent`, :guilabel:`Sent`, :guilabel:`Confirmed`, :guilabel:`Partly
confirmed`, :guilabel:`Rejected`, or :guilabel:`Sending failed`, with the :guilabel:`Supplier's Order
Number` returned by the supplier. The :guilabel:`Send to Supplier` button queues the order;
:guilabel:`Send Again` sends an order already received by the supplier once more, after a
confirmation (this may create a second order on the supplier's side).

The order cannot be sent when a product has no product code at the supplier (*... has no product code
at ...: the order cannot be sent.*), when it was already sent (use :guilabel:`Send Again`), or when
it does not reach the supplier's :doc:`minimum order <supplier_products>`.

When the sending finally fails, the order gets the :guilabel:`Sending failed` status, and an activity
*The order could not be sent to the supplier* is created for the purchase representative of the
order, or else for the :guilabel:`Supplier Stock Manager` of the vendor. When the order was sent but
no answer arrived, it is **not** sent again automatically: the message is marked :guilabel:`No
answer: check with the supplier`, and the activity *Check whether the supplier received the order*
asks to check it with the supplier.

Every sending is listed in :menuselection:`Purchase --> SPM --> Connector --> Sent Messages`, with
its :guilabel:`Status` (:guilabel:`Waiting`, :guilabel:`Sent`, :guilabel:`No answer: check with the
supplier`, :guilabel:`Failed`, or :guilabel:`Cancelled`), its :guilabel:`Attempts`, the
:guilabel:`Message` sent, and the :guilabel:`Answer`.

.. _supplier-connectors/documents:

Order confirmations, shipping notices, and invoices
---------------------------------------------------

Incoming feeds carrying :guilabel:`Order confirmation / status`, :guilabel:`Shipping notice`, or
:guilabel:`Invoice` read documents, with the targets :guilabel:`Document: number` (required),
:guilabel:`Document: our order number or theirs`, :guilabel:`Document: status (confirmed, partial,
rejected)`, :guilabel:`Document: date`, :guilabel:`Document: tracking number`, :guilabel:`Document:
currency`, and the lines: :guilabel:`Document line: supplier's product code`, :guilabel:`Document
line: description`, :guilabel:`Document line: quantity`, :guilabel:`Document line: unit price`, and
:guilabel:`Document line: delivery date`.

The documents are listed in :menuselection:`Purchase --> SPM --> Connector --> Supplier Documents`.
Each one is matched with a purchase order of the supplier whose reference, supplier's order number,
or vendor reference is the order number of the document, then applied:

- an **order confirmation** writes the :guilabel:`Confirmed Quantity`, :guilabel:`Confirmed Price`,
  and :guilabel:`Confirmed Delivery` on the order lines (optional columns of the order lines), and
  sets the :guilabel:`Supplier Order Status`. Without a status in the document, the order is
  :guilabel:`Confirmed` when every line was confirmed as ordered, otherwise :guilabel:`Partly
  confirmed`;
- a **shipping notice** writes the confirmed figures too, moves the scheduled date of the open
  receipts of the order to the date of the notice, and posts a message with the tracking number on
  the order;
- an **invoice** creates a draft vendor bill for the order with the lines and prices of the
  document, or links the existing vendor bill with the same reference.

When the supplier's answer differs from the order (other quantity or price, unknown product, not
fully confirmed), a message is posted on the order and its purchase representative gets an activity
*The supplier's answer differs from the order*.

A document gets the :guilabel:`Status` :guilabel:`Applied`, :guilabel:`No purchase order found`, or
:guilabel:`Problem`, with a :guilabel:`Note`. For a document without an order, select the
:guilabel:`Purchase Order` by hand and click :guilabel:`Apply To The Order`. A document that comes
again unchanged is ignored; a changed one is applied again.

.. _supplier-connectors/listing:

Product listing
---------------

Some suppliers want to know which of their products are sold. Tick :guilabel:`We Sell It` on the
supplier items concerned (the column can be shown in the list), then click :guilabel:`Send Listing`
on the connection: the items whose mark changed are sent through the outgoing feed carrying
:guilabel:`Product listing (which items we sell)`.

.. note::
   The connections also feed the dashboard of :menuselection:`Purchase --> SPM`: the products per
   supplier, the image progress, the recent runs, the run statuses of the last 30 days, and the
   categories still to be mapped.

.. seealso::
   - :doc:`supplier_products`
   - :doc:`../../../websites/ecommerce/products`
