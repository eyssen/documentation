=======================
Product and lot labels
=======================

Labels are printed from eYssen for two different things: a **product** (its name, internal
reference, barcode and optionally a price) and a **lot or serial number**. Both are produced from
the record lists themselves, so no separate label application is needed.

Print product labels
====================

Select one or more products in :menuselection:`Inventory app --> Products --> Products` (or open a
single product) and click :guilabel:`Print Labels`. The pop-up that appears offers:

- :guilabel:`Format`: the label sheet layout — :guilabel:`Dymo`,
  :guilabel:`2 x 7 with price`, :guilabel:`4 x 7 with price`, :guilabel:`4 x 12` or
  :guilabel:`4 x 12 with price`.
- :guilabel:`Quantity`: how many labels to print per product.
- :guilabel:`Pricelist`: the pricelist whose price is shown on the formats that include a price.
- :guilabel:`Extra Content`: free text added to every label.

.. screenshot:: inventory-labels-print-product-labels
   :menu: Inventory ‣ Products ‣ Products ‣ (select products) ‣ Print Labels
   :shows: The product label pop-up with the Format, Quantity, Pricelist and Extra Content fields, the
      Format drop-down open showing all layout choices.
   :highlight: The "Format" and "Pricelist" fields (red frame).
   :data: Three selected products; format "4 x 12 with price"; pricelist "Public (HUF)".
   :module: product
   :notes: English UI, light theme, 1440px width, crop to the pop-up.

.. seealso::
   :ref:`Print lot labels <inventory/product_management/lot-labels>`

.. _inventory/product_management/custom-labels:

Custom label designs
====================

Enable :guilabel:`Custom Product Label` in the :guilabel:`Products` section of
:menuselection:`Inventory --> Configuration --> Settings`, or in the :guilabel:`Product Catalog`
section of :menuselection:`Sales --> Configuration --> Settings`, to add label layouts of your own
next to the built-in ones, so a company can print labels that match its own shelf edges, label rolls
or legal requirements.

Label designs are maintained under :menuselection:`Sales app --> Configuration --> Label
Designs`. Each design has:

- :guilabel:`Name` — what the design is called in the :guilabel:`Format` drop-down of the product
  label pop-up.
- :guilabel:`Paper Format` — the paper format used when the label sheet is rendered.
- :guilabel:`Barcode Size`, :guilabel:`Table Style` and :guilabel:`Padding Page` — CSS style values
  applied to the barcode image, the label table and the page margins.
- :guilabel:`Label XML` — the label body itself, written as a QWeb template. The design has access
  to the product, its barcode and the selected pricelist.

.. screenshot:: inventory-labels-design-form
   :menu: Sales ‣ Configuration ‣ Label Designs ‣ (a design)
   :shows: A label design form with the Name, Paper Format, Barcode Size, Table Style and Padding Page
      fields, and the "Label XML" editor below them holding a label template.
   :highlight: The "Name" and "Label XML" fields (red frames).
   :data: Design "Shelf label 40x20" with a small barcode and the product name, reference and price.
   :module: product_label_designer
   :notes: English UI, light theme, 1440px width, full form.

Once a design is saved, it appears as an extra entry in the :guilabel:`Format` field of the
:guilabel:`Print Labels` pop-up, and printing works exactly as with the standard layouts.

.. screenshot:: inventory-labels-custom-format
   :menu: Inventory ‣ Products ‣ Products ‣ (select products) ‣ Print Labels
   :shows: The product label pop-up with the "Format" drop-down open, showing the custom label designs listed
      after the built-in layouts.
   :highlight: The custom entries in the drop-down (red frame).
   :data: Two custom designs, "Shelf label 40x20" and "Warehouse bin label".
   :module: product_label_designer
   :notes: English UI, light theme, 1440px width, crop to the field and the open drop-down.

.. important::
   Saving a label design updates the program so the new format becomes selectable immediately.
   Create and rename designs outside of busy hours.

.. note::
   If a design's :guilabel:`Paper Format` is left empty, the default label paper format is used.

Barcode generator
=================

eYssen can generate the barcodes of the products in the barcode standard of the company, and display
them as an image.

#. Go to :menuselection:`Inventory --> Configuration --> Settings`, enable :guilabel:`Barcode
   Generator` in the :guilabel:`Products` section, and click :guilabel:`Save`. The same setting is
   in the :guilabel:`Product Catalog` section of :menuselection:`Sales --> Configuration -->
   Settings`.
#. Go to :menuselection:`Settings --> General Settings`, and scroll to :guilabel:`Barcode Generator`
   in the :guilabel:`Integrations` section. Set the :guilabel:`Barcode Type`, the symbology the
   company uses (for example :guilabel:`EAN-13`), and the :guilabel:`Barcode Length`, the number of
   characters of a generated barcode. Both are set per company.

.. screenshot:: inventory-labels-barcode-settings
   :menu: Settings ‣ General Settings
   :shows: The "Barcode Generator" setting in the Integrations section with the "Barcode Type" and "Barcode Length" fields.
   :highlight: The two fields (red frame).
   :data: Barcode type "EAN-13", length 12.
   :module: product_barcode_generator
   :notes: English UI, light theme, 1440px width, crop to the setting.

On the product form, click :guilabel:`Generate` next to the :guilabel:`Barcode` field to fill in a
random barcode of this length. The barcode is displayed as an image below the field, so a wrong or
missing code is spotted at a glance. To fill in the missing barcodes of several products, select them in
the list and click :menuselection:`Actions --> Generate Barcode`.

.. screenshot:: inventory-labels-barcode-image
   :menu: Inventory ‣ Products ‣ Products ‣ (a product) ‣ General Information tab
   :shows: A product form showing the "Barcode" field with the rendered barcode image generated next to it.
   :highlight: The barcode image (red frame).
   :data: A product with a valid EAN-13 barcode.
   :module: product_barcode_generator
   :notes: English UI, light theme, 1440px width, crop to the field.

.. seealso::
   :doc:`../../barcode`
