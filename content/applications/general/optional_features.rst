=================
Optional features
=================

Many features of eYssen are not needed by every company, so they are not installed at the start. You
switch them on in the :guilabel:`Settings`, on the page of the app they belong to.

.. _optional-features/switch:

Switch a feature on or off
==========================

#. Open the settings page of the app, for example :menuselection:`Sales --> Configuration -->
   Settings`, or open :menuselection:`Settings` and choose the app on the left.
#. Tick the option.
#. Click :guilabel:`Save`. The feature is installed, together with the apps it needs, and the page
   is loaded again. This can take a few minutes, so do it when nobody has urgent work in the
   database.

To switch a feature off, untick the option. A :guilabel:`Warning!` window lists everything that will
be uninstalled with it, also other features that depend on it. Nothing happens until you click
:guilabel:`Save`; click :guilabel:`Discard` to keep the feature.

.. warning::
   Uninstalling a feature deletes its data: the records and fields that belong to it are gone when
   you install it again. Make a backup first, or try it in a copy of the database.

.. note::
   Not every option installs something. Many options, for example :guilabel:`Variants` or
   :guilabel:`Discounts`, only show or hide a function that is already there. They can be switched
   off without losing data, and no warning appears.

.. screenshot:: general-optional-features-sales
   :menu: Sales ‣ Configuration ‣ Settings
   :shows: The Quotations & Orders section of the Sales settings with several options, one of them just ticked, the "Unsaved changes" text and the Save and Discard buttons at the top.
   :highlight: The ticked option and the Save button (red frames).
   :data: Option "Blanket Orders" ticked but not saved yet.
   :module: sale_management
   :notes: English UI, light theme, 1440px width.

.. screenshot:: general-optional-features-warning
   :menu: Sales ‣ Configuration ‣ Settings ‣ (untick an installed option)
   :shows: The Warning! window with the text "Disabling this option will also uninstall the following modules" and the list of names.
   :data: Option "Price List Validation by Tags" unticked, with a feature that depends on it installed.
   :module: product_pricelist_tag, website_sale_pricelist_tag_ribbon
   :notes: English UI, light theme, 1440px width. Do not save afterwards.

Find an option
==============

Type a word into the search bar of the :guilabel:`Settings`, for example `label` or `SEPA`. The
search looks through the pages of all apps at once and highlights the word. :guilabel:`No setting
found` means that no visible option contains the word.

If you do not find an option, check these points:

- **Your access rights.** The :guilabel:`General Settings` are for users with the
  :guilabel:`Administration: Settings` right. The page of an app is also visible to the
  administrators of that app. Only users with an :guilabel:`Administration` right can save changes.
- **The app.** The options of an app appear only when the app is installed.
- **The parent option.** Some options appear under another one, as soon as that one is ticked. In
  the tables below, they are marked with *Needs*.
- **The country.** The options of a country appear only when the fiscal localization of the company
  belongs to that country.
- **The developer mode.** A few technical options appear only in :ref:`developer mode
  <developer-mode>`.

An option whose feature is not part of eYssen is not displayed at all. If all options of a section
or an app are missing for this reason, the section or the app is not displayed either.

.. note::
   The same features can also be installed from :doc:`Apps <apps_modules>`.

Overview
========

The tables list the options that install a feature of eYssen. The standard options of each app are
described with the app.

General Settings
----------------

:menuselection:`Settings --> General Settings`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`Companies`
     - :guilabel:`Backend Theme`
     - Application bar, menu search, dark mode, company colors, and more comfort in lists, dialogs
       and the chatter. See :doc:`/applications/general/backend_interface`.
   * - :guilabel:`Emails`
     - :guilabel:`Email Tracking`
     - Shows for every message if it was delivered, opened or bounced; part of the mailbox, so
       switching it off removes the mailbox too. See
       :doc:`/applications/productivity/discuss/mailbox`.
   * -
     - :guilabel:`Preview of Attached Emails`
     - Opens attached email files on the screen. See
       :doc:`/applications/productivity/discuss/chatter`.
   * - :guilabel:`Discuss`
     - :guilabel:`Activities of All Allowed Companies`
     - Opens activities whose document belongs to an allowed company that is not selected. See
       :doc:`/applications/productivity/activities`.
   * - :guilabel:`Contacts`
     - :guilabel:`ZIP Code Database`
     - Choosing a ZIP code or city fills in the address; switching it off deletes the ZIP codes.
   * -
     - :guilabel:`Import of ZIP Codes`
     - Loads the ZIP codes and cities of a country from GeoNames. Needs :guilabel:`ZIP Code
       Database`.
   * -
     - :guilabel:`Secondary Industries`
     - A company can have more than one industry.
   * - :guilabel:`Permissions`
     - :guilabel:`Access Management`
     - Roles that give groups to users, hide menus and records, and limit logins to networks. See
       :doc:`/applications/general/users/access_roles`.
   * - :guilabel:`Integrations`
     - :guilabel:`Dashboard`
     - Your own dashboards with charts and key figures. See
       :doc:`/applications/productivity/dashboards/custom_dashboards`.
   * -
     - :guilabel:`Electronic Signature`
     - Electronic signature of PDF reports. See :doc:`/applications/productivity/sign`.
   * -
     - :guilabel:`eYssen Cloud Token Login`
     - Login as any user, without a password, from the hosting platform. See
       :ref:`optional-features/token-login`.
   * -
     - :guilabel:`No Quick Creation`
     - Typing a name in a field no longer creates a record.
   * -
     - :guilabel:`PrintNode`
     - Sends documents straight to a local printer, and reads scales. See
       :doc:`/applications/general/printnode`.
   * -
     - :guilabel:`Export of Long Lists in the Background`
     - You can go on working while a long list is exported. See
       :doc:`/applications/essentials/background_jobs`.
   * -
     - :guilabel:`Printing of Many Documents in the Background`
     - You can go on working while many documents are printed. See
       :doc:`/applications/essentials/background_jobs`.
   * -
     - :guilabel:`Scheduled Value Changes`
     - Changes the fields of any record, for example prices, at a planned time; also installs the
       sales. See :doc:`/applications/general/value_scheduler`.
   * -
     - :guilabel:`Import Knowledge Articles`
     - One-time import of the articles of another database; the option appears when the Knowledge
       app is installed. See :doc:`/applications/productivity/knowledge`.
   * - :guilabel:`Performance`
     - :guilabel:`Attachments in Object Storage`
     - Keeps the attachment files in an S3-compatible bucket; only visible in :ref:`developer mode
       <developer-mode>`. See :doc:`/applications/general/integrations/cloud_storage`.

CRM
---

:menuselection:`CRM --> Configuration --> Settings`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`CRM`
     - :guilabel:`Multi Currency`
     - Leads and opportunities in different currencies. See
       :doc:`/applications/sales/crm/pipeline/multi_currency`.

.. _optional-features/sales:

Sales
-----

:menuselection:`Sales --> Configuration --> Settings`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`Product Catalog`
     - :guilabel:`Attribute Collection`
     - Adds a whole set of attributes to a product in one step. Needs :guilabel:`Variants`; also in
       the settings of Inventory, Purchase and Website. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/product_attributes`.
   * -
     - :guilabel:`Product Stages`
     - Stages of a product that decide what can be done with it. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/product_data`.
   * -
     - :guilabel:`Show Pricelist Price on Product`
     - The prices of chosen price lists on the products. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/pricing_extensions`.
   * -
     - :guilabel:`Price List Validation by Tags`
     - Tags decide which price list rules apply to a product. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/pricing_extensions`.
   * -
     - :guilabel:`Product Reference Functions`
     - Rules that generate the internal reference. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/product_data`.
   * -
     - :guilabel:`Barcode Generator`
     - Generates barcodes on the product form. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/labels`.
   * -
     - :guilabel:`Bulk Update`
     - Changes several fields of many products at once. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/bulk_editing`.
   * -
     - :guilabel:`Dimensions`
     - Length, width, height and weight. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/product_data`.
   * -
     - :guilabel:`Pricelist Price Pair`
     - Price pairs, for all price lists or for one. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/pricing_extensions`.
   * -
     - :guilabel:`Custom Product Label`
     - Product labels in your own layout. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/labels`.
   * -
     - :guilabel:`Product Material`
     - The materials of a product. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/product_data`.
   * -
     - :guilabel:`Season Management`
     - Products by season. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/product_data`.
   * -
     - :guilabel:`Product Sales Report`
     - Revenue, cost and margin of each product; also installs the web shop and the inventory. See
       :doc:`/applications/sales/sales/product_sales_reports`.
   * -
     - :guilabel:`Legal Guarantee Notice of the EU`
     - Official notice of the legal guarantee and the durability label. See
       :doc:`/applications/sales/sales/consumer_guarantees`.
   * - :guilabel:`Pricing`
     - :guilabel:`Sale Price Calculator`
     - Rules calculate the price on the order lines. See
       :doc:`/applications/sales/sales/order_extensions`.
   * -
     - :guilabel:`Prices in Foreign Currency`
     - The sales price is entered in a foreign currency and follows the rate.
   * -
     - :guilabel:`Price History`
     - Records every price change; switching it off deletes the history.
   * -
     - :guilabel:`Competitor Prices`
     - Follows the prices of your competitors and recommends a sales price. See
       :doc:`/applications/sales/sales/products_prices/competitor_prices`.
   * -
     - :guilabel:`Import from Priceva`
     - Loads the competitor prices from an Excel export of Priceva. Needs :guilabel:`Competitor
       Prices`. See :doc:`/applications/sales/sales/products_prices/competitor_prices`.
   * - :guilabel:`Quotations & Orders`
     - :guilabel:`Versioning`
     - Keeps the changes of a sales order in separate versions. See
       :doc:`/applications/sales/sales/order_extensions`.
   * -
     - :guilabel:`Sale Out of Stock Ordering (Preorder, Backorder)`
     - Sells products that are out of stock. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/out_of_stock_ordering`.
   * -
     - :guilabel:`Delivery Progress on the Portal`
     - Shows the delivery progress of orders on the customer portal. See
       :doc:`/applications/inventory_and_mrp/inventory/shipping_receiving/delivery_status_and_dates`.
   * -
     - :guilabel:`Settlement Period`
     - Period of the settlement on the order lines.
   * -
     - :guilabel:`Blanket Orders`
     - Quantities and prices agreed with a customer in advance. See
       :doc:`/applications/sales/sales/blanket_orders`.
   * -
     - :guilabel:`Quotation Calculator`
     - Calculates a quotation in a workbook. See
       :doc:`/applications/productivity/spreadsheets/quotation_calculator`.
   * -
     - :guilabel:`Comments on Quotations and Orders`
     - Texts from templates above or below the lines of the printed order.
   * -
     - :guilabel:`Ordered Quantity as Delivered`
     - A button sets the delivered quantity of service lines to the ordered one.
   * - :guilabel:`Order Details`
     - :guilabel:`Partner Groups`
     - Tree of partner groups for the sales and invoice reports.
   * -
     - :guilabel:`Logo by Sales Team`
     - The printed documents show the logo of the sales team.
   * - :guilabel:`Shipping`
     - :guilabel:`GLS Shipping Provider`
     - Parcel labels and tracking of GLS. See
       :doc:`/applications/inventory_and_mrp/inventory/shipping_receiving/setup_configuration/gls`.
   * -
     - :guilabel:`Foxpost Shipping Provider`
     - Parcel labels and parcel lockers of Foxpost. See
       :doc:`/applications/inventory_and_mrp/inventory/shipping_receiving/setup_configuration/foxpost`.
   * -
     - :guilabel:`MPL (Magyar Posta) Shipping Provider`
     - Parcel labels and tracking of MPL. See
       :doc:`/applications/inventory_and_mrp/inventory/shipping_receiving/setup_configuration/mpl`.
   * -
     - :guilabel:`Own Delivery Labels`
     - Delivery methods without a carrier service that print your own labels.
   * -
     - :guilabel:`Sale Multiple Warehouse`
     - Serves an order from several warehouses. See
       :doc:`/applications/sales/sales/order_extensions`.
   * -
     - :guilabel:`Returns and Complaints (RMA)`
     - Registers and follows the returns, repairs and complaints of customers.
   * -
     - :guilabel:`Consignment Sales`
     - Products are left at a customer, and what is sold is invoiced. See
       :doc:`/applications/inventory_and_mrp/inventory/warehouses_storage/consignment`.
   * -
     - :guilabel:`Deliveries Wait for the Payment`
     - Holds deliveries until the order is paid. See
       :doc:`/applications/inventory_and_mrp/inventory/shipping_receiving/payment_gated_delivery`.
   * -
     - :guilabel:`Returned GLS Parcels`
     - A parcel that GLS brings back creates a return. Needs :guilabel:`Returns and Complaints
       (RMA)`.
   * - :guilabel:`Commissions and Targets`
     - :guilabel:`Commissions of the Salespeople`
     - Plans and rules calculate the commission. See :doc:`/applications/sales/sales/commissions`.
   * -
     - :guilabel:`Sales Targets`
     - Targets of salespeople and teams with the achieved values. See
       :doc:`/applications/sales/sales/sales_targets`.
   * - :guilabel:`Connectors`
     - :guilabel:`Shopify`
     - Synchronizes products, stock, orders and deliveries with a Shopify web shop. See
       :doc:`/applications/websites/ecommerce/connectors`.
   * -
     - :guilabel:`UNAS`
     - Synchronizes products and orders with a UNAS web shop. See
       :doc:`/applications/websites/ecommerce/connectors`.

The GLS, Foxpost, MPL and own label options appear when :guilabel:`Delivery Methods` is enabled.

Calendar
--------

:menuselection:`Settings --> Calendar`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`Calendar Settings`
     - :guilabel:`Appointment`
     - Appointment types, bookings, time slots and approvals; marked as under development. See
       :doc:`/applications/productivity/appointments`.
   * -
     - :guilabel:`Video Calls Only on Request`
     - Meetings without a location no longer get a video call automatically. See
       :doc:`/applications/productivity/calendar`.
   * - :guilabel:`Appointment`
     - :guilabel:`CRM`, :guilabel:`eLearning`, :guilabel:`Project`, :guilabel:`Time Off`,
       :guilabel:`Passes`, :guilabel:`Payment`, :guilabel:`Reports`, :guilabel:`Website`,
       :guilabel:`SMS Messages of Bookings`, :guilabel:`WhatsApp Messages of Bookings`
     - Connections of the appointments with other apps; the section appears when
       :guilabel:`Appointment` is installed. See :doc:`/applications/productivity/appointments`.

Sign
----

:menuselection:`Settings --> Sign`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`More Documents`
     - :guilabel:`SEPA Mandates`
     - Customers sign their direct debit mandates online. See
       :doc:`/applications/finance/accounting/payments/sepa_mandate_signature`.

Activities
----------

:menuselection:`Settings --> Activities`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`More Documents`
     - :guilabel:`Activity History of Leads and Opportunities`
     - All activities of a lead, also the completed ones. See
       :doc:`/applications/productivity/activities`.
   * -
     - :guilabel:`Activity History of Repair Orders`
     - All activities of a repair order, also the completed ones. See
       :doc:`/applications/productivity/activities`.

AI
--

:menuselection:`Settings --> AI`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`More AI Features`
     - :guilabel:`Shared Work Memory`
     - Colleagues and AI agents share what was done and decided; switching it off deletes the
       memories. See :doc:`/applications/productivity/ai/task_memory`.
   * -
     - :guilabel:`Work Memory of Projects`
     - History of the work on the project tasks. Needs :guilabel:`Shared Work Memory`. See
       :doc:`/applications/productivity/ai/task_memory`.
   * -
     - :guilabel:`Work Memory for External AI Apps`
     - Approved AI apps read the work memory and add to it. Needs :guilabel:`Work Memory of
       Projects`. See :doc:`/applications/productivity/ai/task_memory`.
   * -
     - :guilabel:`AI in Workbooks`
     - The AI proposes formulas and changes in a workbook. See
       :doc:`/applications/productivity/spreadsheets/ai`.
   * -
     - :guilabel:`eYssen Catalog in the AI Website Assistant`
     - Adapts the building blocks of the catalog with the website assistant. See
       :doc:`/applications/productivity/ai/website`.

Website and eCommerce
---------------------

:menuselection:`Website --> Configuration --> Settings`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`Shop - Checkout Process`
     - :guilabel:`Company Checkout`
     - Creates the company of a customer who enters a company name. See
       :doc:`/applications/websites/ecommerce/checkout`.
   * -
     - :guilabel:`Private Person or Company`
     - New customers choose how they buy. Needs :guilabel:`Company Checkout`. See
       :doc:`/applications/websites/ecommerce/checkout`.
   * -
     - :guilabel:`Returns on the Portal`
     - Customers ask for a return or make a complaint on the portal.
   * -
     - :guilabel:`Payment Terms by Payment Provider`
     - The payment provider sets the payment terms of the order. See
       :doc:`/applications/websites/ecommerce/payments`.
   * -
     - :guilabel:`Payment Fee`
     - Adds a fee for a chosen payment provider. See
       :doc:`/applications/websites/ecommerce/payments`.
   * - :guilabel:`Shop - Products`
     - :guilabel:`Argep Feed`, :guilabel:`Arukereso Feed`
     - Product feeds of the Árgép and Árukereső price comparison sites. See
       :doc:`/applications/websites/ecommerce/product_feeds`.
   * -
     - :guilabel:`Product Feeds`
     - Product lists for Google Merchant Center, Meta catalogs and price comparison sites. See
       :doc:`/applications/websites/ecommerce/product_feeds`.
   * -
     - :guilabel:`Árukereső Trusted Shop`
     - Sends confirmed orders to the Trusted Shop program.
   * -
     - :guilabel:`Ribbons by Price List Tags`
     - Products get a ribbon by the tags of the price lists. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/pricing_extensions`.
   * -
     - :guilabel:`Bulk Update of Shop Data`
     - Changes the shop data of several products at once. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/bulk_editing`.
   * -
     - :guilabel:`Stock Rules of the Shop`
     - Rules decide which warehouses count and what the shop shows about the stock.
   * -
     - :guilabel:`Automatic Shop Categories`
     - Products get their shop categories by rules.
   * -
     - :guilabel:`Order of the Products in the Shop`
     - Rules by website and category decide the order.
   * -
     - :guilabel:`Mega Menu of the Shop Categories`
     - The menu of the website follows the shop categories.
   * -
     - :guilabel:`Hide Product Variants`
     - Chosen variants cannot be seen or bought.
   * -
     - :guilabel:`Upload of Many Product Pictures`
     - Uploads many pictures at once.
   * -
     - :guilabel:`Size Charts`
     - A size chart by category, attribute or product.
   * -
     - :guilabel:`Lowest Price of the Last 30 Days`
     - Reduced products show their lowest price, as the EU asks.
   * -
     - :guilabel:`Region Selector`
     - Visitors choose language, country and currency in one window.
   * -
     - :guilabel:`Shop outside the Sitemap`
     - Leaves the shop pages of chosen websites out of the sitemap.
   * - :guilabel:`Delivery`
     - :guilabel:`Store Locator`
     - Public page with your stores and their opening hours. See
       :doc:`/applications/websites/website/store_locator`.
   * - :guilabel:`Email & Marketing`
     - :guilabel:`Tracking and Consent`
     - Cookie banner with categories, and marketing events only with consent; switching it off
       removes the Google and Meta services too. See
       :doc:`/applications/websites/website/tracking`.
   * -
     - :guilabel:`Meta (Facebook and Instagram)`
     - Meta Pixel and Conversions API. See :doc:`/applications/websites/meta`.
   * -
     - :guilabel:`Facebook and Instagram Messages and Posts`
     - Answers messages in Discuss and publishes posts. Needs :guilabel:`Meta (Facebook and
       Instagram)`. See :doc:`/applications/websites/meta/social`.
   * -
     - :guilabel:`WhatsApp Messages`
     - Sends and receives WhatsApp messages from the documents. Needs :guilabel:`Meta (Facebook
       and Instagram)`. See :doc:`/applications/websites/meta/whatsapp`.
   * -
     - :guilabel:`Central Google and Meta Connection`
     - One central database holds the Google and Meta access of your other databases. See
       :doc:`/applications/general/tracking_broker`.
   * - :guilabel:`Blog`
     - :guilabel:`Table of Contents of a Blog`
     - A chosen blog opens like a handbook. See :doc:`/applications/websites/blog`.
   * -
     - :guilabel:`Meta Data of the Blog Page`
     - Title and description of the page with all blogs. See :doc:`/applications/websites/blog`.
   * -
     - :guilabel:`Blog Tags in the Sitemap`
     - Puts the pages of the blog tags into the sitemap. See :doc:`/applications/websites/blog`.
   * -
     - :guilabel:`Structured Data (Schema.org)`
     - Data of the company, pages and posts for search engines.
   * - :guilabel:`Website Builder`
     - :guilabel:`eYssen Catalog`
     - More building blocks; the blocks on the pages lose their style when it is switched off. See
       :doc:`/applications/websites/website/web_design/catalog`.
   * -
     - :guilabel:`Images per Language`
     - Every language can show its own picture.
   * -
     - :guilabel:`Media in the Code Editor`
     - Inserts the address of a media file into the code.
   * - :guilabel:`SEO`
     - :guilabel:`llms.txt`
     - Edits the files that tell AI services what the website is about.
   * -
     - :guilabel:`Google Services`
     - Google Tag Manager, Consent Mode, Google Ads and Search Console. See
       :doc:`/applications/websites/google`.

The options of the shop and the blog appear when these apps are installed.

Purchase
--------

:menuselection:`Purchase --> Configuration --> Settings`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`Invoicing`
     - :guilabel:`Price Difference of Issued Goods`
     - Posts the price difference of goods that were already issued to the stock output account.
   * - :guilabel:`Products`
     - :guilabel:`Supplier Product Management`
     - Stock, locations and expected costs of the products at the vendors. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/supplier_products`.
   * -
     - :guilabel:`Expected Margin`
     - Margin from the sales price and the best expected purchase cost. Needs :guilabel:`Supplier
       Product Management`. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/supplier_products`.
   * -
     - :guilabel:`Supplier Feeds`
     - Loads products, prices and stock of the suppliers and sends them the purchase orders. Needs
       :guilabel:`Supplier Product Management`. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/supplier_connectors`.
   * -
     - :guilabel:`Supplier Color Code`
     - Supplier codes for color attributes. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/product_attributes`.
   * -
     - :guilabel:`Vendor Bills of Receipts`
     - Links the vendor bills and the receipts.
   * -
     - :guilabel:`Customs Tariff (EU TARIC)`
     - Customs tariff codes and import duty rates. See
       :doc:`/applications/inventory_and_mrp/purchase/products/customs_tariff`.

Inventory
---------

:menuselection:`Inventory --> Configuration --> Settings`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`Operations`
     - :guilabel:`Priced Delivery Note`
     - Shows and manages prices on delivery notes. See
       :doc:`/applications/inventory_and_mrp/inventory/shipping_receiving/delivery_slips`.
   * -
     - :guilabel:`Invoicing from Picking`
     - Creates invoices from transfers. See
       :doc:`/applications/finance/accounting/customer_invoices/invoice_from_delivery_notes`.
   * -
     - :guilabel:`Barcode App`
     - Receipts, deliveries and transfers with a barcode scanner; marked as under development. See
       :doc:`/applications/inventory_and_mrp/barcode`.
   * -
     - :guilabel:`Invoices of Transfers`
     - Links the invoices and the transfers.
   * - :guilabel:`Transfers`
     - :guilabel:`Transfers Between Warehouses`
     - Moves goods between warehouses step by step. See
       :doc:`/applications/inventory_and_mrp/inventory/warehouses_storage/multi_warehouse`.
   * -
     - :guilabel:`Transfers Between Companies`
     - Ships to a warehouse of another company with a sales and a purchase order. See
       :doc:`/applications/inventory_and_mrp/inventory/warehouses_storage/multi_warehouse`.
   * -
     - :guilabel:`New Store Wizard`
     - Creates a warehouse with the steps of an existing one. See
       :doc:`/applications/inventory_and_mrp/inventory/warehouses_storage/multi_warehouse`.
   * - :guilabel:`Products`
     - The product options of the sales
     - The options from :guilabel:`Product Stages` to :guilabel:`Season Management` are the same
       as in :ref:`the Sales settings <optional-features/sales>`.
   * -
     - :guilabel:`Dangerous Goods (ADR)`
     - Danger class, UN number and packing instructions for transport by road. See
       :doc:`/applications/inventory_and_mrp/inventory/shipping_receiving/dangerous_goods`.
   * -
     - :guilabel:`Storage of Dangerous Goods`
     - Storage class, temperature and water hazard class. Needs :guilabel:`Dangerous Goods (ADR)`.
       See :doc:`/applications/inventory_and_mrp/inventory/shipping_receiving/dangerous_goods`.
   * - :guilabel:`Traceability`
     - :guilabel:`Confirm picked serial numbers`
     - The staff enters the serial number that was actually picked. Needs :guilabel:`Lots & Serial
       Numbers`.
   * - :guilabel:`Valuation`
     - :guilabel:`Stock Accounting`
     - Stock reports for the accounting. See
       :doc:`/applications/inventory_and_mrp/inventory/warehouses_storage/reporting/aging`.
   * -
     - :guilabel:`Data Audit`
     - Compares and corrects the stock valuation data. See
       :doc:`/applications/general/data_audit`.
   * - :guilabel:`Warehouse`
     - :guilabel:`Advanced Stock`
     - Stock data of the products for each warehouse. See
       :doc:`/applications/inventory_and_mrp/inventory/warehouses_storage/stock_control`.

Manufacturing
-------------

:menuselection:`Manufacturing --> Configuration --> Settings`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`Operations`
     - :guilabel:`Bills of Materials from CAD Drawings`
     - Reads the parts of steel structures from DWG and DXF drawings. See
       :doc:`/applications/inventory_and_mrp/manufacturing/cad_bom_import`.
   * -
     - :guilabel:`Bill of Materials on the Product`
     - Shows the bills of materials on the product form. See
       :doc:`/applications/inventory_and_mrp/inventory/product_management/product_data`.

Accounting
----------

:menuselection:`Accounting --> Configuration --> Settings`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`Taxes`
     - :guilabel:`EU Distance Sales (OCA)`
     - Taxes and fiscal positions for the One-Stop Shop; not together with :guilabel:`EU
       Intra-community Distance Selling`. See
       :doc:`/applications/finance/accounting/taxes/eu_distance_selling`.
   * - :guilabel:`Currencies`
     - :guilabel:`Currency Rate Live`
     - Updates the rates from online providers. See
       :doc:`/applications/finance/accounting/get_started/multi_currency`.
   * - :guilabel:`Customer Invoices`
     - :guilabel:`Pro Forma Invoices`
     - Pro forma invoices and their management.
   * -
     - :guilabel:`Approval`
     - Approval of invoices. See
       :doc:`/applications/finance/accounting/customer_invoices/invoice_approval`.
   * -
     - :guilabel:`Subscription Management`
     - Recurring invoices of subscriptions. See :doc:`/applications/sales/subscriptions`.
   * -
     - :guilabel:`Payment Follow-up`
     - Reminds customers of overdue invoices in several levels. See
       :doc:`/applications/finance/accounting/payments/follow_up`.
   * -
     - :guilabel:`Payment Warning on Invoices`
     - A warning on the invoice of a customer with overdue invoices. Needs :guilabel:`Payment
       Follow-up`. See :doc:`/applications/finance/accounting/payments/follow_up`.
   * -
     - :guilabel:`Price Lists on Invoices`
     - The price list of the customer sets the prices of an invoice.
   * -
     - :guilabel:`Credit Notes Linked to Invoices`
     - Invoices and credit notes show each other. See
       :doc:`/applications/finance/accounting/customer_invoices/credit_notes`.
   * -
     - :guilabel:`Comments on Invoices`
     - Texts from templates above or below the lines of the printed invoice.
   * - :guilabel:`Fixed Assets`
     - :guilabel:`Responsible Persons and Warehouse`
     - Responsible employees and the warehouse of an asset. See
       :doc:`/applications/finance/accounting/vendor_bills/assets`.
   * - :guilabel:`Vendor Payments`
     - :guilabel:`Check Layouts`
     - The format of the checks is chosen for the company or the journal. Needs :guilabel:`Checks`.
       See :doc:`/applications/finance/accounting/payments/pay_checks`.
   * -
     - :guilabel:`Promissory Notes`
     - A payment can be a promissory note with its own due date.
   * - :guilabel:`Payment Orders`
     - :guilabel:`Payment and Debit Orders`
     - Collects the open items into an order for the bank; switching it off removes the SEPA files
       and mandates too. See :doc:`/applications/finance/accounting/payments/payment_orders`.
   * -
     - :guilabel:`SEPA Transfer Files`, :guilabel:`Debit Mandates`, :guilabel:`Debit Mandates on
       Sales Orders`, :guilabel:`SEPA Direct Debit Files`
     - Files and mandates of the payment orders. Needs :guilabel:`Payment and Debit Orders`; the
       option for sales orders also needs :guilabel:`Debit Mandates`. See
       :doc:`/applications/finance/accounting/payments/payment_orders`.
   * -
     - :guilabel:`Returned Payments`, :guilabel:`Import of Returned Payments`
     - Payments that the bank returned. The import needs :guilabel:`Returned Payments`. See
       :doc:`/applications/finance/accounting/payments/payment_orders`.
   * - :guilabel:`Accounting`
     - :guilabel:`Full Accounting`
     - Bank reconciliation, assets, budgets, fiscal years and the accounting reports in one step.
       See :doc:`/applications/finance/accounting/bank/reconciliation`.
   * -
     - :guilabel:`Bank Reconciliation`, :guilabel:`Assets and Depreciation`, :guilabel:`Budgets`,
       :guilabel:`Fiscal Years and Lock Dates`, :guilabel:`Recurring Payments`,
       :guilabel:`Accounting Reports in PDF`
     - Parts of the full accounting: switching off one of them also removes the full accounting.
   * -
     - :guilabel:`Cash, Bank and Day Books`, :guilabel:`Accounting Reports in Excel`
     - More accounting reports. Needs :guilabel:`Accounting Reports in PDF`. See
       :doc:`/applications/finance/accounting/reporting/pdf_reports`.
   * -
     - :guilabel:`Accounting Menus`
     - The accounting menu with journals, account groups and bank statements.
   * -
     - :guilabel:`Bank Statement Import`, :guilabel:`Import of CAMT Statements`, :guilabel:`Import
       of OFX Statements`, :guilabel:`Import of Statements in CSV and Excel`
     - File formats of the bank statements. See
       :doc:`/applications/finance/accounting/bank/statement_import`.
   * -
     - :guilabel:`Online Bank Synchronization`
     - Fetches the bank transactions online. See
       :doc:`/applications/finance/accounting/bank/bank_synchronization`.
   * -
     - :guilabel:`Bank Synchronization by Enable Banking`, :guilabel:`Bank Synchronization by
       Wise`
     - The providers of the synchronization. Needs :guilabel:`Online Bank Synchronization`. See
       :doc:`/applications/finance/accounting/bank/bank_synchronization`.
   * -
     - :guilabel:`Cash Register`
     - Cash registers with closing and denominations. See
       :doc:`/applications/finance/accounting/bank/cash_register`.
   * -
     - :guilabel:`Analytic Cost Control`
     - Cost plan, actual cost and margin of each analytic account. See
       :doc:`/applications/finance/accounting/reporting/analytic_cost_control`.
   * -
     - :guilabel:`Batch Bank Transfers`
     - Collects vendor bills into batches, with a cash forecast. See
       :doc:`/applications/finance/accounting/payments/batch_bank_transfers`.
   * -
     - :guilabel:`Dynamic Financial Reports`
     - Financial reports on the screen, down to the entries. See
       :doc:`/applications/finance/accounting/reporting/dynamic_reports`.
   * -
     - :guilabel:`Partner Balances`
     - Open items of the partners on any day, and balance letters. Needs :guilabel:`Dynamic
       Financial Reports`. See :doc:`/applications/finance/accounting/reporting/partner_balance`.
   * -
     - :guilabel:`Tax Balances`
     - Base and amount of every tax in a period.
   * -
     - :guilabel:`Management Reports (MIS Builder)`
     - Your own reports of key figures.
   * - Hungarian Invoicing and Human Resources
     - All options of these sections
     - For companies in Hungary: tax returns, eVAT, EKAER, product charge, EPR, year-end closing,
       audit export, employee data and salary sheet. See
       :doc:`/applications/finance/fiscal_localizations/hungary`.
   * - :guilabel:`Romanian Accounting`
     - All options of these sections
     - For companies in Romania: registers, declarations (D300, D390, D394, SAF-T, D101), stock
       accounting and fixed assets. See :doc:`/applications/finance/fiscal_localizations/romania`.
   * - Spanish Tax Declarations, Spanish Banks and Payments, More Spanish Features
     - All options of these sections
     - For companies in Spain: AEAT forms, SII, record books, bank files and fixed assets. See
       :doc:`/applications/finance/fiscal_localizations/spain`.

Project and Timesheets
----------------------

:menuselection:`Project --> Configuration --> Settings`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`Tasks Management`
     - :guilabel:`Project SLA`
     - Service level agreements on the tasks. See :doc:`/applications/services/project/sla`.
   * -
     - :guilabel:`Project Product`
     - Products used on the tasks. See
       :doc:`/applications/services/field_service/product_management`.
   * -
     - :guilabel:`Project Worksheet`
     - Worksheets of the tasks. See :doc:`/applications/services/field_service/worksheets`.
   * -
     - :guilabel:`Gantt Chart of the Tasks`
     - Tasks on a timeline with their dependencies. See
       :doc:`/applications/services/project/gantt_planning`.
   * - Time Encoding (Timesheets)
     - :guilabel:`Invoice from Timesheet`
     - Creates invoices from timesheets. See :doc:`/applications/services/timesheets/services`.
   * -
     - :guilabel:`Prepaid Hours`
     - Customers buy hour packages, and the time spent is taken from them. Needs
       :guilabel:`Invoice from Timesheet`. See :doc:`/applications/sales/sales/service_credits`.

The last two options are in :menuselection:`Timesheets --> Configuration`.

Equipment
---------

:menuselection:`Equipment Management --> Settings --> Configuration`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`Equipment Types`
     - :guilabel:`Printers`
     - Printers with counters and cartridges. See
       :doc:`/applications/services/equipment/equipment_printer`.
   * -
     - :guilabel:`Measuring Devices`
     - Measuring devices with calibration and sensors. See
       :doc:`/applications/services/equipment/equipment_measuring`.

Email Marketing
---------------

:menuselection:`Email Marketing --> Configuration --> Settings`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`Email Marketing`
     - :guilabel:`Recurring Newsletters`
     - Weekly newsletters from calendars, menus and website content. See
       :doc:`/applications/marketing/email_marketing/recurring_newsletters`.

Employees
---------

:menuselection:`Employees --> Configuration --> Settings`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`Employees`
     - :guilabel:`Extra Personal Data`
     - Birth name, mother's name, mailing address, dependants and more emergency contacts. See
       :doc:`/applications/hr/employees/new_employee`.
   * - :guilabel:`Reviews`
     - :guilabel:`Performance Reviews`
     - Review cycles, questionnaires and sign-off. See :doc:`/applications/hr/performance`.
   * -
     - :guilabel:`Competencies in Reviews`
     - Expected behaviour for each skill, and the gaps of the employees. See
       :doc:`/applications/hr/performance/competencies`.
   * -
     - :guilabel:`Objectives`
     - Objectives and key results; switching it off removes the performance reviews too. See
       :doc:`/applications/hr/performance/objectives`.
   * -
     - :guilabel:`Reviews from Several Sides (360)`
     - Feedback of colleagues, direct reports and external persons. Needs :guilabel:`Performance
       Reviews`. See :doc:`/applications/hr/performance/multi_rater`.
   * - :guilabel:`Contract`
     - :guilabel:`Salary Sheet`
     - Monthly salary sheets from the contracts. See :doc:`/applications/hr/salary`.
   * -
     - :guilabel:`Reviews by the Contract`
     - Plans the reviews from the contract, with the decision on the trial period. See
       :doc:`/applications/hr/performance`.

Fleet
-----

:menuselection:`Fleet --> Configuration --> Settings`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`Fleet Management`
     - :guilabel:`Fleet More Features`
     - More features for the vehicles. See :doc:`/applications/hr/fleet/extensions`.
   * -
     - :guilabel:`Stock Management`
     - A warehouse location for each vehicle. See :doc:`/applications/hr/fleet/extensions`.
   * -
     - :guilabel:`Parts Management`
     - Replacement and storage of parts. See :doc:`/applications/hr/fleet/extensions`.

Point of Sale
-------------

:menuselection:`Point of Sale --> Configuration --> Settings`

.. list-table::
   :header-rows: 1
   :widths: 22 33 45

   * - Section
     - Option
     - What it adds
   * - :guilabel:`Restaurant Mode`
     - :guilabel:`Table Booking on the Website`
     - Guests book a table on your website. Needs :guilabel:`Table Booking`. See
       :doc:`/applications/sales/point_of_sale/restaurant/table_booking`.
   * -
     - :guilabel:`Table Booking from Google`
     - Guests book from Google Search and Maps. Needs :guilabel:`Table Booking on the Website`.
       See :doc:`/applications/websites/google/table_booking`.
   * - :guilabel:`Bills & Receipts`
     - :guilabel:`Receipt Designs`
     - Every point of sale can use its own receipt design; part of the grouping. See
       :doc:`/applications/sales/point_of_sale/receipts_invoices`.
   * - :guilabel:`More Features`
     - :guilabel:`Grouping`
     - Manages the products, prices and payment methods of several points of sale together. See
       :doc:`/applications/sales/point_of_sale/configuration/pos_groups`.
   * -
     - :guilabel:`PoS Hungarian`
     - Rules for Hungary; visible for Hungarian companies. See
       :doc:`/applications/finance/fiscal_localizations/hungary`.
   * -
     - :guilabel:`Price Lists by Tags`
     - The tags of the products decide which price list rules apply. See
       :doc:`/applications/sales/point_of_sale/pricing/pricelists`.
   * -
     - :guilabel:`Product Sales Report of the Point of Sale`
     - Revenue, cost and margin of each product sold. See
       :doc:`/applications/sales/sales/product_sales_reports`.
   * - :guilabel:`Connected Devices`
     - :guilabel:`Printing through PrintNode`
     - Prints receipts and kitchen orders through PrintNode. See
       :doc:`/applications/general/printnode`.

.. _optional-features/contacts:

Address data of the contacts
============================

After :guilabel:`ZIP Code Database` is switched on, go to :menuselection:`Contacts --> Configuration
--> Localization --> Zips` to see the ZIP codes, and to :guilabel:`Cities` for the cities. On a
contact, search for a ZIP code or city in the :guilabel:`Location completion` field: the city, ZIP
code, state and country are filled in.

To load the data of a country, also switch on :guilabel:`Import of ZIP Codes`, then open
:guilabel:`Import from Geonames` in the same menu, choose the :guilabel:`Countries` and start the
import. The data comes from geonames.org. Entries that are no longer in the downloaded file are
deleted.

.. _optional-features/token-login:

eYssen Cloud token login
========================

:guilabel:`eYssen Cloud Token Login`, in the :guilabel:`Integrations` section of the general
settings, lets the operator of the hosting platform open a session in the database **as any user,
without knowing the user's password**, for testing, development and support.

The feature has no menu and no other setting. The hosting platform registers a token for the chosen
user and opens the login address of the database with it. A token can be used only once, and only
within 10 seconds.

.. important::
   Enable this option only if you agree that your hosting or support provider can log in on behalf
   of your users. To withdraw the permission, untick the option and click :guilabel:`Save`.

.. _optional-features/about:

Version of the program
======================

The :guilabel:`About` section at the bottom of the :guilabel:`General Settings` shows the version of
the program.

External tools can read the version, without logging in, at `/web/webclient/version_info` and
through the `version` method of the `/xmlrpc/2/common` and `/jsonrpc` endpoints. It ends with
`+eyssen`, and the last element of the `server_version_info` list is `eyssen`. Tools that check the
edition should treat every value other than `e` as a non-Enterprise edition.

.. seealso::
   - :doc:`apps_modules`
   - :doc:`users/access_rights`
