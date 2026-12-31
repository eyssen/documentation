=================================
Scan products onto an order
=================================

A barcode-scan button on the request-for-quotation and quotation forms makes it possible to build
order lines by scanning products instead of searching for them one by one.

To display the button, enable :guilabel:`Barcode Scanner` in the :guilabel:`Document Line Tools`
section of :menuselection:`Purchase --> Configuration --> Settings` for the purchase orders, and of
:menuselection:`Sales --> Configuration --> Settings` for the sales orders.

Purchase orders
================

On a request for quotation (RFQ) still in the :guilabel:`Draft` state, a :guilabel:`(barcode-scan)`
button appears next to the order lines. Click it to reveal a scan field: type into it, scan with a
USB/Bluetooth/keyboard-wedge scanner, or use the :guilabel:`(camera)` button to scan with the
device's camera.

.. screenshot:: barcode-scan-orders-purchase-button
   :menu: Purchase ‣ Orders ‣ Requests for Quotation ‣ (a draft RFQ)
   :shows: A draft request for quotation with the barcode-scan button next to the order lines, and
      the scan field it opens.
   :highlight: The barcode-scan button and the scan field (red frame).
   :data: Draft RFQ for vendor "Azure Interior" with one product line already added.
   :module: purchase
   :notes: English UI, light theme, 1440px width, crop to the order-lines header.

Scanning a product's barcode adds it as a new order line with a quantity of one; scanning the same
barcode again increases the quantity of the existing line by one instead of adding a duplicate.
A code that matches no product's :guilabel:`Barcode` field leaves the order unchanged, and the message
*No product found for this barcode* is displayed.

Sales orders and quotations
=============================

The same behavior is available on quotations: on a sales order still in the :guilabel:`Quotation`
(draft) state, a :guilabel:`(barcode-scan)` button next to the order lines opens the same scan
field.

.. screenshot:: barcode-scan-orders-sale-button
   :menu: Sales ‣ Orders ‣ Quotations ‣ (a draft quotation)
   :shows: A draft quotation with the barcode-scan button next to the order lines, and the scan
      field it opens.
   :highlight: The barcode-scan button and the scan field (red frame).
   :data: Draft quotation for customer "Deco Addict" with one product line already added.
   :module: sale
   :notes: English UI, light theme, 1440px width, crop to the order-lines header.

Scanning a product's barcode adds it to the quotation with a quantity of one, or increases the
quantity of an existing line for that product by one. As on purchase orders, a barcode that does
not match a product's :guilabel:`Barcode` field leaves the order unchanged.

.. seealso::
   :doc:`../../inventory/product_management/configure` for setting a product's barcode.
