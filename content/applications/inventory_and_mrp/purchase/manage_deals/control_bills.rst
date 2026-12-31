=====================
Bill control policies
=====================

.. _purchase/manage_deals/control-bills:

.. |PO| replace:: :abbr:`PO (Purchase Order)`
.. |POs| replace:: :abbr:`POs (Purchase Orders)`

In eYssen's *Purchase* app, the *bill control* policy determines the quantities billed by vendors on
every purchase order (PO), for either ordered or received quantities.

The policy selected in the *Purchase* app settings acts as the default value, and is applied to any
new product created.

Configuration
=============

To configure the *bill control* policy, navigate to :menuselection:`Purchase app --> Configuration
--> Settings`, and scroll down to the :guilabel:`Invoicing` section. Under :guilabel:`Bill Control`,
select either :guilabel:`Ordered quantities` or :guilabel:`Received quantities`. Then, click
:guilabel:`Save`.

.. screenshot:: purchase-control-bills-selected-policy
   :menu: Purchase ‣ Configuration ‣ Settings
   :shows: Settings page scrolled to the "Invoicing" section, with the "Bill Control" field set to
           "Received quantities".
   :highlight: The "Bill Control" setting (red frame).
   :data: Demo company "YourCompany".
   :module: purchase
   :notes: English UI, light theme, 1440px width, crop to the setting block.

- :guilabel:`Ordered quantities`: creates a vendor bill as soon as a |PO| is confirmed. The products
  and quantities in the |PO| are used to generate a draft bill.
- :guilabel:`Received quantities`: a bill is created only *after* part of the total order has been
  received. The products and quantities received are used to generate a draft bill. An error message
  appears if creation of a vendor bill is attempted without receiving anything.

  .. screenshot:: purchase-control-bills-error-popup
     :menu: Purchase ‣ Orders ‣ Purchase Orders ‣ (open a PO) ‣ Create Bill
     :shows: The "Invalid Operation" error pop-up that appears when clicking Create Bill on a PO
             with the "Received quantities" policy before any product has been received.
     :highlight: The error message text.
     :data: Demo company "YourCompany"; a PO with 0 received quantities.
     :module: purchase
     :notes: English UI, light theme, 1440px width.

.. note::
   If a specific product should use a different control policy than selected in the *Purchase* app
   settings, the :guilabel:`Bill Control` policy for that product can be changed from its product
   form.

   To do that, navigate to :menuselection:`Purchase app --> Products --> Products`, and select a
   product. From the product form, click the :guilabel:`Purchase` tab. Under the :guilabel:`Vendor
   Bills` section, modify the selection in the :guilabel:`Control Policy` field.

View a purchase order's billing status
======================================

Once a |PO| is confirmed, its :guilabel:`Billing Status` can be viewed under the :guilabel:`Other
Information` tab on the |PO| form.

To view the :guilabel:`Billing Status` of a |PO|, navigate to :menuselection:`Purchase app -->
Orders --> Purchase Orders`, and select a |PO| to view.

Click the :guilabel:`Other Information` tab, and locate the :guilabel:`Billing Status` field.

.. screenshot:: purchase-control-bills-billing-status
   :menu: Purchase ‣ Orders ‣ Purchase Orders ‣ (open a PO) ‣ Other Information
   :shows: The "Other Information" tab of a confirmed PO, with the "Billing Status" field visible.
   :highlight: The "Billing Status" field (red frame).
   :data: Demo company "YourCompany"; a confirmed PO with the status "Waiting Bills".
   :module: purchase
   :notes: English UI, light theme, 1440px width.

The table below details the different values the :guilabel:`Billing Status` field could read, and
when they are displayed, depending on the *Bill Control* policy used.

.. list-table::
   :header-rows: 1
   :stub-columns: 1

   * - Billing Status
     - On received quantities
     - On ordered quantities
   * - Nothing to Bill
     - PO confirmed; no products received
     - *Not applicable*
   * - Waiting Bills
     - All/some products received; bill not created
     - PO confirmed
   * - Fully Billed
     - All/some products received; draft bill created
     - Draft bill created

.. _purchase/manage_deals/link-bill-lines:

Link a bill line to a purchase order line
=========================================

A vendor bill that was not created from the |PO| can be linked to it afterwards, line by line.

#. Go to :menuselection:`Purchase app --> Configuration --> Settings`, enable :guilabel:`Link Bill
   Lines to Orders` in the :guilabel:`Invoicing` section, and click :guilabel:`Save`.
#. Open the draft vendor bill. The lines with a product (not a service) have a :icon:`fa-link`
   :guilabel:`(Link to a purchase order line)` button.
#. Click it. The :guilabel:`Change Purchase Order Line` window lists the order lines of the same
   vendor that are not billed yet.
#. Click the :icon:`fa-link` :guilabel:`(Link to this order line)` button of the right line. To
   remove an existing link instead, click :guilabel:`Clear purchase order line`.

.. screenshot:: purchase-control-bills-link-line
   :menu: Accounting ‣ Vendors ‣ Bills ‣ (a draft bill) ‣ link button of a line
   :shows: The "Change Purchase Order Line" window over a draft vendor bill, listing two order lines with the order, product, quantity and unit price.
   :highlight: The link button of the first order line (red frame).
   :data: A draft bill entered by hand for vendor "Azure Interior", with two confirmed and unbilled purchase order lines of the same vendor.
   :module: purchase
   :notes: English UI, light theme, 1440px width, crop to the window.

Taxes of the order lines
========================

By default, order lines that are created by another process, for example by an import, keep the
taxes given to them. To replace these with the purchase taxes of the product and the fiscal
position, enable :guilabel:`Always Use the Taxes of the Product` in the :guilabel:`Invoicing`
section of the *Purchase* settings. The setting is saved per company, and applies to new order
lines.

Price difference of goods already issued
========================================

If a vendor bill differs from the price of the receipt, a part of the goods may have left the stock
already. With :guilabel:`Price Difference of Issued Goods` enabled in the :guilabel:`Invoicing`
section of the *Purchase* settings, the difference of that part is posted to the stock output
account. The setting is available when the *Inventory* app is installed. See
:doc:`../../../finance/accounting/get_started/avg_price_valuation`.

Vendor bills of the receipts
============================

Enable :guilabel:`Vendor Bills of Receipts` in the :guilabel:`Products` section of the *Purchase*
settings to show the vendor bills on the receipts, and the receipts on the vendor bills. It also
installs the *Sales* and *Inventory* apps.

.. seealso::
   - :doc:`manage`
   - :doc:`../../inventory/shipping_receiving/invoicing_from_transfers`
