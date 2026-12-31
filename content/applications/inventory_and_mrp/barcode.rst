:nosearch:
:show-content:
:hide-page-toc:
:show-toc:

=======
Barcode
=======

Barcode scanning in eYssen consists of the standard barcode nomenclatures and of several scanning
screens in *Inventory*, *Purchase* and *Sales*. The nomenclatures decide what a scanned code means
(a product, a location, a lot, and so on); GS1-128 barcodes are supported too. See
:doc:`barcode/operations/barcode_nomenclature` and :doc:`barcode/operations/gs1_nomenclature`.

Each scanning screen has its own setting:

.. list-table::
   :header-rows: 1
   :widths: 30 35 35

   * - Setting
     - Where
     - What it adds
   * - :guilabel:`Barcode App`
     - :menuselection:`Inventory --> Configuration --> Settings`, :guilabel:`Operations`
     - The :menuselection:`Barcode` app: :doc:`product lookup <barcode/operations/product_lookup>`,
       :doc:`receipts, deliveries and transfers <barcode/operations/receipts_deliveries>`, and
       :doc:`inventory counting <barcode/operations/inventory_adjustment>`
   * - :guilabel:`Barcode Scanner`
     - :menuselection:`Purchase --> Configuration --> Settings` and :menuselection:`Sales -->
       Configuration --> Settings`, :guilabel:`Document Line Tools`
     - A scan button on :doc:`draft orders <barcode/operations/scan_on_orders>`
   * - :guilabel:`Barcode Scanner`
     - :menuselection:`Inventory --> Configuration --> Settings`, :guilabel:`Document Line Tools`
     - A scan button on :doc:`draft transfers <inventory/product_management/stock_helpers>`

The scan fields accept the input of a USB, Bluetooth, or keyboard-wedge scanner. The
:guilabel:`(camera)` button next to them scans a barcode with the camera of the device, so no
separate scanner is required.

The *Barcode* app is still under development, as its setting says. It has no batch, wave or cluster
transfer processing, and no RFID support.

.. screenshot:: barcode-app-setting
   :menu: Inventory ‣ Configuration ‣ Settings
   :shows: The "Operations" section of the Inventory settings with the "Barcode App" setting enabled.
   :highlight: The "Barcode App" setting (red frame).
   :module: warehouse_barcode_app
   :notes: English UI, light theme, 1440px width, crop to the section.

.. note::
   Every screen listed above is available to any internal user (no dedicated access group is
   required beyond being logged in as an employee).

.. toctree::
   :titlesonly:
   :glob:

   barcode/setup
   barcode/operations
