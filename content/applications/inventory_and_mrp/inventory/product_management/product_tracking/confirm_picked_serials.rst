.. _inventory/product_management/confirm-picked-serials:

=============================
Confirm picked serial numbers
=============================

When a delivery is reserved, eYssen picks a serial number for every unit. Often any unit of the
product will do, and staff simply take the nearest one from the shelf. With picked serial numbers
confirmed by staff, the reserved serial number stays out of sight, and the transfer can only be
validated once somebody has entered the serial number of the unit that was really taken.

.. seealso::
   :doc:`serial_numbers`

Switch the feature on
=====================

The feature is off by default. An administrator switches it on:

#. Go to :menuselection:`Inventory app --> Configuration --> Settings` and scroll to the
   :guilabel:`Traceability` section.
#. Make sure :guilabel:`Lots & Serial Numbers` is ticked. The next option is only displayed then.
#. Tick :guilabel:`Confirm picked serial numbers` and click :guilabel:`Save`. This installs the
   *Serial Confirmation* app.

Switching :guilabel:`Lots & Serial Numbers` off also unticks
:guilabel:`Confirm picked serial numbers`.

The confirmation applies to products tracked :guilabel:`By Unique Serial Number`, on outgoing and
internal transfers. When a delivery is made in several steps, the picking and packing transfers are
internal transfers, so each step asks for the serial numbers. Receipts, products tracked by lots,
and products without tracking work as usual.

What staff see
==============

The quantity is reserved as usual, but the serial number chosen by the reservation is not displayed:

- in the :guilabel:`Operations` tab, the :guilabel:`Serial confirmation` column shows
  :guilabel:`Serial number required` as long as a serial number is missing on the line;
- the :guilabel:`Serial Numbers` column, and the :guilabel:`Pick From` column of the detailed
  operations, stay empty;
- the printed *Picking Operations* sheet lists no serial number for these units.

.. note::
   When there is no choice, there is nothing to confirm: if the quantity on hand at the source
   location, including its sublocations, is not greater than the demand of the line, the serial
   numbers are displayed and accepted right away.

.. screenshot:: inventory-confirm-picked-serials-operations
   :menu: Inventory ‣ Deliveries ‣ (a ready delivery) ‣ Operations tab
   :shows: A ready delivery with one serial-tracked product line: the "Serial Numbers" column is empty and the "Serial confirmation" column shows "Serial number required".
   :highlight: The "Serial confirmation" column (red frame).
   :data: A product tracked by unique serial number with three units in stock, demand 1.
   :notes: English UI, light theme, 1440px width, crop to the Operations tab. The "Serial Numbers" column is switched on with the column options.

Enter the serial numbers
========================

#. Open the transfer and take the units from the shelf.
#. In the :guilabel:`Operations` tab, select the serial numbers in the :guilabel:`Serial Numbers`
   column. If the column is not displayed, click the :icon:`oi-settings-adjust`
   :guilabel:`(adjust)` icon and tick :guilabel:`Serial Numbers`.

   Alternatively, click the :icon:`fa-list` :guilabel:`(Details)` icon of the line and choose the
   unit in the :guilabel:`Pick From` column.
#. When :guilabel:`Serial number required` has disappeared from all the lines, click
   :guilabel:`Validate`.

If a serial number is still missing, the transfer is not validated and a message names the product
and the number of missing serial numbers, for example *Serial number required for Drill: 1 missing.*

To ship only a part of the lines, tick :guilabel:`Picked` (an optional column of the
:guilabel:`Operations` tab) on the lines that are ready: only these need their serial numbers. The
backorder asks for the serial numbers of its own units.

.. note::
   The :doc:`Warehouse Operations </applications/inventory_and_mrp/barcode/operations/receipts_deliveries>`
   screen of the *Barcode* app has no field for serial numbers. Enter them on the transfer in the
   *Inventory* app.

If the serial number is reserved elsewhere
==========================================

The unit taken from the shelf may be the one eYssen has reserved for another transfer. Enter it
anyway: the two transfers exchange their reservations. The other transfer receives the serial number
that was reserved here, and both stay reserved.

A serial number is refused when:

- somebody has already entered it on another open transfer. The message names that transfer;
- it is not in stock at the source location of the transfer;
- it does not exist yet. New serial numbers cannot be created on these transfers;
- all the reserved units of the line already have a serial number. Remove the wrong serial number
  first, then enter the right one.
