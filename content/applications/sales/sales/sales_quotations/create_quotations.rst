=================
Create quotations
=================

In eYssen **Sales**, quotations can be created and sent to customers. Once a quotation has been
confirmed, it officially turns into a *sales order*, which can then be invoiced and paid for.

.. _sales/quotation-settings:

Quotation settings
==================

To access these setting options, navigate to :menuselection:`Sales app --> Configuration -->
Settings`, and scroll to the :guilabel:`Quotations & Orders` section.

.. screenshot:: sales-create-quotations-settings
   :menu: Sales ‣ Configuration ‣ Settings
   :shows: The Settings page scrolled to the "Quotations & Orders" section, showing the Online Signature, Online Payment, Default Quotation Validity, Quotation Templates, Sale Warnings, PDF Quote builder, Lock Confirmed Sales and Pro-Forma Invoice settings.
   :highlight: No highlight; the whole section is the subject.
   :data: Demo company; Online Signature, Online Payment and Quotation Templates enabled.
   :module: sale, sale_management
   :notes: English UI, light theme, 1440px width, crop to the section. Only the settings listed above are shown.

- :guilabel:`Quotation Templates`: Enable this option to create quotation templates featuring
  standard product offers, which are then selectable on quotation forms. When this checkbox is
  ticked, an additional field, :guilabel:`Default Template`, appears, along with a link to the
  :guilabel:`Quotation Templates` page.
- :guilabel:`Online Signature`: Request an online signature to confirm orders.
- :guilabel:`Online Payment`: Request an online prepayment from customers to confirm orders. Request
  a full or partial payment (via down payment). When this checkbox is ticked, an additional field,
  :guilabel:`Prepayment amount (%)`, appears. There is also a link to the :guilabel:`Payment
  Providers` page.
- :guilabel:`Default Quotation Validity`: Determine a set amount (in :guilabel:`days`) that
  quotations can remain valid for.
- :guilabel:`Sale Warnings`: Get warning messages about orders that include specific products or
  customers.
- :guilabel:`PDF Quote builder`: Customize the look of quotations with header pages, product
  descriptions, footer pages, and more.
- :guilabel:`Lock Confirmed Sales`: Ensure no further edits can be made to confirmed orders.
- :guilabel:`Pro-Forma Invoice`: Send pro-forma invoices to customers.

To activate any of these settings, tick the checkbox beside the desired option(s). Then, click
:guilabel:`Save`.

Quotations dashboard
====================

The *Quotations* dashboard is the page that appears when the :menuselection:`Sales app` is opened.

By default, the :guilabel:`Quotations` dashboard displays all quotations in the database related to
the current user, as indicated by the default :guilabel:`My Quotations` filter present in the search
bar.

.. screenshot:: sales-create-quotations-dashboard
   :menu: Sales ‣ Orders ‣ Quotations
   :shows: The Quotations list view with the "My Quotations" filter active in the search bar and the view switcher in the upper-right corner.
   :highlight: The "My Quotations" filter facet (red frame).
   :data: Six demo quotations in different states.
   :module: sale
   :notes: English UI, light theme, 1440px width, crop to the search bar and the list.

.. note::
   To view *all* quotations in the database, remove the :guilabel:`My Quotations` filter from the
   search bar.

Quotations on this page appear in a default list view, but can also be viewed in a
:icon:`oi-view-kanban` :guilabel:`Kanban` view, :icon:`fa-calendar` :guilabel:`Calendar`,
:icon:`oi-view-pivot` :guilabel:`Pivot` table, :icon:`fa-area-chart` :guilabel:`Graph`, or
:icon:`fa-clock-o` :guilabel:`Activity` view.

To view and/or modify any listed quotation from the :guilabel:`Quotations` dashboard, click on the
desired quotation line from the list, and eYssen reveals the specific form for that selected
quotation.

Create quotation
================

To create a quotation, open the :menuselection:`Sales app`, and click the :guilabel:`New` button,
located in the upper-left corner of the main :guilabel:`Quotations` dashboard.

.. important::
   The :guilabel:`New` button is **only** present if the :guilabel:`Quotations` dashboard is in list
   or Kanban view.

Clicking the :guilabel:`New` button reveals a blank quotation form, with various fields and tabs to
configure.

.. screenshot:: sales-create-quotations-blank-form
   :menu: Sales ‣ Orders ‣ Quotations ‣ New
   :shows: A blank quotation form: Customer, Invoice Address, Delivery Address, Quotation Template, Expiration, Pricelist and Payment Terms fields, and the Order Lines / Optional Products / Other Info / Notes tabs.
   :highlight: No highlight; the empty form is the subject.
   :data: New, unsaved quotation.
   :module: sale
   :notes: English UI, light theme, 1440px width, full form.

Begin by entering the customer's name in the :guilabel:`Customer` field at the top of the form. This
is a **required** field.

If the customer's information is already in the database, the :guilabel:`Invoice Address` and
:guilabel:`Delivery Address` fields auto-populate with the saved information for those respective
fields, based on the data from that customer's contact record (found in the **Contacts**
application).

Next, if they have not already been auto-populated with the customer's information, enter the
appropriate addresses in the :guilabel:`Invoice Address` and :guilabel:`Delivery Address` fields.
Both of these fields are **required**.

Then, if desired, choose a :guilabel:`Quotation Template` from the drop-down field to apply to this
quotation. It should be noted that some additional fields may appear, depending on the template
selected.

The default date that appears in the :guilabel:`Expiration` field is based on the number configured
in the :ref:`Default Quotation Validity setting <sales/quotation-settings>` (in
:menuselection:`Sales app --> Configuration --> Settings`).

.. tip::
   When using a quotation template, the date in the :guilabel:`Expiration` field is based off the
   :guilabel:`Quotation Validity` figure on the template form.

If desired, select a specific :guilabel:`Pricelist` to be applied to this quotation.

Lastly, select any specific :guilabel:`Payment Terms` to be used for this quotation.

Order Lines tab
---------------

The first tab on the quotation form is the :guilabel:`Order Lines` tab.

In this tab, select products, and quantities of those products, to add them to the quotation.

There are two ways to add products to the quotation from this tab.

Click :guilabel:`Add a product`, select the desired item from the :guilabel:`Product` drop-down
field, and proceed to adjust the quantity of that selected product, if necessary.

Or, click :guilabel:`Catalog` to reveal a separate page, showcasing every item (and every potential
product variant) in an organized catalog display, with items organizable by :guilabel:`Product
Category` and :guilabel:`Attributes`.

.. screenshot:: sales-create-quotations-product-catalog
   :menu: Sales ‣ Orders ‣ Quotations ‣ (a quotation) ‣ Catalog
   :shows: The product catalog opened from a quotation: product cards with Add buttons and quantity steppers, the Product Category side panel, and the "Back to Quotation" button.
   :highlight: The "Back to Quotation" button and one card with a quantity set (red frames).
   :data: Demo furniture products; "Conference Chair" quantity 2.
   :module: sale
   :notes: English UI, light theme, 1440px width, full page.

From here, simply locate the desired items, click the :icon:`fa-shopping-cart` :guilabel:`Add`
button on the product card, and adjust the quantity, if needed. When complete, click the
:guilabel:`Back to Quotation` button in the upper-left corner to return to the quotation, where the
newly-selected catalog items can be found in the :guilabel:`Order Lines` tab.

The catalog can also be shown as a list: use the view switcher at the top right of the catalog. The
list has the columns :guilabel:`Image`, :guilabel:`Internal Reference`, :guilabel:`Name`,
:guilabel:`Sales Price` and :guilabel:`Attribute Values`, and the optional columns :guilabel:`Product
Type`, :guilabel:`Product Category` and :guilabel:`Cost`; with the Inventory app the quantities
:guilabel:`On Hand` and :guilabel:`Free to Use` are shown too. Set the quantity of a product directly
on its row. In the search options, the :guilabel:`On Hand` and :guilabel:`Free to Use` filters show
only the products that are in stock or that have free stock.

If multiple items should be presented in a more organized way on the quotation, click :guilabel:`Add
a section`, enter a name for the section, and drag-and-drop that section heading in the desired
location amongst the items in the :guilabel:`Order Lines` tab. The section heading appears in bold.

If needed, click :guilabel:`Add a note` beneath a certain product line to add a custom note about
that specific product. The note appears in italics. Then, if needed, proceed to drag-and-drop the
note beneath the desired product line.

Beneath the product lines, there are buttons that can be clicked to apply any of the following:
:guilabel:`Coupon Code`, :guilabel:`Promotions`, :guilabel:`Discount`, and/or :guilabel:`Add
shipping`.

.. seealso::
   - :doc:`../products_prices/ewallets_giftcards`
   - :doc:`../products_prices/loyalty_discount`
   - :doc:`../products_prices/prices/pricing`

Optional Products tab
---------------------

Open the :guilabel:`Optional Products` tab to select related products that can be presented to the
customer, which may result in an increased sale.

For example, if the customer wants to buy a car, an optional product that could be offered is a
*Trailer Hitch*.

.. seealso::
  :doc:`optional_products`

Other Info tab
--------------

In the :guilabel:`Other Info` tab, there are various quotation-related configurations separated into
four different sections: :guilabel:`Sales`, :guilabel:`Delivery`, :guilabel:`Invoicing`, and
:guilabel:`Tracking`.

.. note::
   Some fields **only** appear if specific settings and options have been configured.

Sales section
~~~~~~~~~~~~~

In the :guilabel:`Sales` section of the :guilabel:`Other Info` tab, there are sales specific fields
that can be configured.

.. screenshot:: sales-create-quotations-other-info-sales
   :menu: Sales ‣ Orders ‣ Quotations ‣ (a quotation) ‣ Other Info
   :shows: The Sales section of the Other Info tab: Salesperson, Sales Team, Online signature, Online payment, Customer Reference and Tags.
   :highlight: No highlight; the whole group is the subject.
   :data: Quotation S00021; salesperson "Mitchell Admin", sales team "Europe".
   :module: sale
   :notes: English UI, light theme, 1440px width, crop to the Sales group.

- :guilabel:`Salesperson`: Assign a salesperson from the drop-down menu to be associated with this
  quotation. The user who originally created the quotation is selected in this field, by default.
- :guilabel:`Sales Team`: Assign a specific sales team to this quotation. If the selected
  :guilabel:`Salesperson` is a member of a sales team, that team is auto-populated in the field.
- :guilabel:`Company`: Select a company from the drop-down menu this quotation should be associated
  with. This field only appears when working in a multi-company environment.
- :guilabel:`Online signature`: Tick this checkbox to request an online signature from the customer
  to confirm the order. This field only appears if the *Online Signature* setting has been enabled.
- :guilabel:`Online payment`: Tick this checkbox, and enter a desired percentage in the adjacent
  field, to request an online payment from the customer (for that designated percentage of the total
  amount) to confirm the order. This field only appears if the *Online Payment* setting has been
  enabled.
- :guilabel:`Customer Reference`: Enter a custom reference ID for this customer. The entered
  reference ID can contain letters, numbers, or a mix of both.
- :guilabel:`Tags`: Add specific tags to the quotation for added organization and enhanced
  searchability in the eYssen **Sales** application. Multiple tags can be added, if necessary.
- :guilabel:`Deal Salesperson`: The salesperson who earns the commission on this order. It follows
  the :guilabel:`Salesperson` field while the order is still a quotation, and is frozen on
  confirmation. This field only appears if :guilabel:`Commissions of the Salespeople` is enabled. See
  :ref:`sales/commissions/deal-salesperson`.

Delivery section
~~~~~~~~~~~~~~~~

In the :guilabel:`Delivery` section of the :guilabel:`Other Info` tab, there are delivery-specific
fields that can be configured.

.. screenshot:: sales-create-quotations-other-info-delivery
   :menu: Sales ‣ Orders ‣ Quotations ‣ (a quotation) ‣ Other Info
   :shows: The Delivery section of the Other Info tab: Shipping Weight, Incoterm, Incoterm Location, Shipping Policy and Delivery Date with the Expected date beside it.
   :highlight: No highlight; the whole group is the subject.
   :data: Quotation S00021; Shipping Policy "As soon as possible".
   :module: sale_stock
   :notes: English UI, light theme, 1440px width, crop to the Delivery group.

- :guilabel:`Shipping Weight`: Displays the weight of the items being shipped. This field is not
  modifiable. Product weight is configured on individual product forms.
- :guilabel:`Incoterm`: Select an Incoterm (International Commerical Term) to use as predefined
  commerical terms for international transactions.
- :guilabel:`Incoterm Location`: If an Incoterm is being used, enter the international location in
  this field.
- :guilabel:`Shipping Policy`: Select a desired shipping policy from the drop-down menu. If all
  products are delivered at once, the delivery order is scheduled, based on the greatest product
  lead time. Otherwise, it is based on the shortest lead time. The available options are:
  :guilabel:`As soon as possible` or :guilabel:`When all products are ready`.
- :guilabel:`Delivery Date`: Click into the empty field to reveal a calendar popover, from which a
  customer delivery date can be selected. If no custom date is required, refer to the
  :guilabel:`Expected` date listed to the right of that field.

Invoicing section
~~~~~~~~~~~~~~~~~

In the :guilabel:`Invoicing` section of the :guilabel:`Other Info` tab, there are invoicing specific
fields that can be configured.

.. screenshot:: sales-create-quotations-other-info-invoicing
   :menu: Sales ‣ Orders ‣ Quotations ‣ (a quotation) ‣ Other Info
   :shows: The Invoicing section of the Other Info tab: Fiscal Position with the "Update Taxes" link, Payment Terms and Analytic Account.
   :highlight: The "Update Taxes" link (red frame).
   :data: Quotation S00021 with a fiscal position selected.
   :module: sale
   :notes: English UI, light theme, 1440px width, crop to the Invoicing group.

- :guilabel:`Fiscal Position`: Select a fiscal position to be used to adapt taxes and accounts for
  particular customers or sales orders/invoices. The default value comes from the customer. If a
  selection is made in this field, an :icon:`fa-refresh` :guilabel:`Update Taxes` clickable link and
  icon appear. When clicked, the taxes for this partiuclar customer and quotation are updated. A
  confirmation window appears, as well.
- :guilabel:`Analytic Account`: Select an analytic account to apply to this customer/quotation.

Tracking section
~~~~~~~~~~~~~~~~

In the :guilabel:`Tracking` section of the :guilabel:`Other Info` tab, there are tracking specific
fields that can be configured.

.. screenshot:: sales-create-quotations-other-info-tracking
   :menu: Sales ‣ Orders ‣ Quotations ‣ (a quotation) ‣ Other Info
   :shows: The Tracking section of the Other Info tab: Source Document, Opportunity, Campaign, Medium and Source.
   :highlight: No highlight; the whole group is the subject.
   :data: Quotation S00021 created from an opportunity.
   :module: sale, sale_crm
   :notes: English UI, light theme, 1440px width, crop to the Tracking group.

- :guilabel:`Source Document`: Enter the reference of the document that generated the
  quotation/sales order, if applicable.
- :guilabel:`Opportunity`: Select the specific opportunity (from the **CRM** app) related to this
  quotation, if applicable.
- :guilabel:`Campaign`: Select the marketing campaign related to this quotation, if applicable.
- :guilabel:`Medium`: Select the method by which this quotation originated (e.g. *Email*), if
  applicable.
- :guilabel:`Source`: Select the source of the link used to generate this quotation (e.g.
  *Facebook*), if applicable.

.. seealso::
   :doc:`../../../websites/website/reporting/link_tracker`

Notes tab
---------

In the :guilabel:`Notes` tab of the quotation form, enter any specific internal notes about the
quotation and/or customer, if desired.

.. _sales/sales_quotations/send-and-confirm:

Sending and confirming quotations
=================================

Once all the necessary fields and tabs have been configured, it is time to send the quotation to the
customer for confirmation. Upon confirmation, the quotation turns into an official sales order.

At the top of the form, there is a series of buttons:

- :guilabel:`Send by Email`: When clicked, a pop-up window appears with the customer's name and
  email address in the :guilabel:`Recipients` field, the quotation (and reference ID) in the
  :guilabel:`Subject` field, and a brief default message in the body of the email, which can be
  modified, if needed.

  Below that, a PDF copy of the quotation is attached. When ready, click :guilabel:`Send` to send
  the quotation, via email, to the customer, so they can review and confirm it.
- :guilabel:`Send PRO-FORMA Invoice`: This button **only** appears if the *Pro-Forma Invoice*
  setting has been enabled. When clicked, a pop-up window appears with the customer's name and email
  address in the :guilabel:`Recipients` field, the *Proforma* invoice (and reference ID) in the
  :guilabel:`Subject` field, and a brief default message in the body of the email, which can be
  modified, if needed.

  Below that, a PDF copy of the quotation is attached. When ready, click :guilabel:`Send` to send
  the quotation, via email, to the customer, so they can review and confirm it.
- :guilabel:`Confirm`: When clicked, the quotation is confirmed, and the status changes to
  :guilabel:`Sales Order`.
- :guilabel:`Preview`: When clicked, eYssen reveals a preview of the quotation the customer sees
  when they log into their customer portal. Click the :icon:`fa-arrow-right` :guilabel:`Back to edit
  mode` link at the top of the preview page, in the blue banner, to return to the quotation form.
- :guilabel:`Cancel`: When clicked, the quotation is canceled.

.. note::
   If the *Lock Confirmed Sales* setting is enabled, the sales order becomes :guilabel:`Locked`, and
   is indicated as such on the sales order form.

At this point, the quotation has been confirmed, turned into a sales order, and is now ready to be
invoiced and paid for.

For more information about invoicing, refer to the :doc:`Invoice based on delivered or ordered
quantities <../invoicing/invoicing_policy>`

.. seealso::
   - :doc:`quote_template`
   - :doc:`deadline`
   - :doc:`get_signature_to_validate`
   - :doc:`get_paid_to_validate`
   - :doc:`pdf_quote_builder`
   - :doc:`../invoicing/proforma`
