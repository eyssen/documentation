=======================
Multi-package shipments
=======================

In some cases, a delivery order with multiple items may need to be shipped in more than one package.
This may be necessary if the items are too large to ship in a single package, or if certain items
cannot be packaged together. Shipping a single delivery order in multiple packages provides
flexibility for how each item is packaged, without the need to create multiple delivery orders.

Configuration
=============

In order to split a delivery order across multiple packages, the *Packages* setting must be enabled.
To do so, navigate to :menuselection:`Inventory --> Configuration --> Settings`, then enable the
checkbox next to :guilabel:`Packages`. Click :guilabel:`Save` to confirm the change.

.. screenshot:: setup-configuration-multipack-packages-setting
   :menu: Inventory ‣ Configuration ‣ Settings
   :shows: The Inventory settings page scrolled to "Operations", with the "Packages" checkbox enabled.
   :highlight: The "Packages" checkbox (red frame).
   :module: stock
   :notes: English UI, light theme, 1440px width.

.. _inventory/shipping/multiple-packages:

Ship items in multiple packages
===============================

To split items in the same delivery order across multiple packages, begin by navigating to
:menuselection:`Inventory --> Delivery Orders`, then select a delivery order that has multiple
items, a multiple quantity of the same item, or both.

On the :guilabel:`Operations` tab, enter in the :guilabel:`Quantity` column how much of each product
goes in the first package, and `0` for the products that are not in it. For details, such as the lots
or the location, click the :icon:`fa-list` :guilabel:`(list)` icon at the end of the line.

.. screenshot:: setup-configuration-multipack-product-menu-icon
   :menu: Inventory ‣ Delivery Orders
   :shows: A delivery order line in the Operations tab with the line menu (⁞≣) icon visible at the end of the row.
   :highlight: The line menu icon (red frame).
   :module: stock
   :notes: English UI, light theme, 1440px width.

The pop-up window shows the :guilabel:`Demand` of the product, and a table with the quantity taken
from each location. The :guilabel:`Quantity` can be changed here too.

.. screenshot:: setup-configuration-multipack-detailed-operations
   :menu: Inventory ‣ Delivery Orders
   :shows: The detailed operations pop-up of a delivery order line, where the quantity can be split across several lines.
   :highlight: The quantity fields (red frame).
   :module: stock
   :notes: English UI, light theme, 1440px width.

Then, click :guilabel:`Put in Pack` to create a package with these quantities.

.. screenshot:: setup-configuration-multipack-put-in-pack
   :menu: Inventory ‣ Delivery Orders
   :shows: A delivery order with the "Put In Pack" button above the Operations tab.
   :highlight: The "Put In Pack" button (red frame).
   :module: stock
   :notes: English UI, light theme, 1440px width.

For the next package, raise the :guilabel:`Quantity` of the products by the quantity that goes in it,
and click :guilabel:`Put in Pack` again: only what is not packed yet goes in the new package. Continue
doing so until the full quantity of all items is packed.

Finally, after all of the packages have been shipped, click :guilabel:`Validate` to confirm that the
delivery order has been completed.

.. tip::
   After one or more packages are created, a :guilabel:`Packages` smart button appears in the
   top-right corner of the delivery order. Click the :guilabel:`Packages` smart button to go to the
   :guilabel:`Packages` page for the delivery order, where each package can be selected to view all
   of the items included in it.

   .. screenshot:: setup-configuration-multipack-packages-smart-button
      :menu: Inventory ‣ Delivery Orders
      :shows: A delivery order with the Packages smart button at the top, showing the number of packages created.
      :highlight: The Packages smart button (red frame).
      :module: stock
      :notes: English UI, light theme, 1440px width.

Create a backorder for items to be shipped later
================================================

If some items will be shipped at a later date than others, there is no need to put them in a package
until they are ready to be shipped. Instead, create a backorder for the items being shipped later.

Begin by shipping the items that will be shipped immediately. If they will be shipped in multiple
packages, follow the :ref:`steps above <inventory/shipping/multiple-packages>` to package them as
required. If they will be shipped in a single package, simply enter in the :guilabel:`Quantity` column
the quantity of each item being shipped, but **do not** click the :guilabel:`Put in Pack` button.

After all quantities being shipped immediately are entered, click the
:guilabel:`Validate` button, and a :guilabel:`Create Backorder?` pop-up window appears. Then, click
the :guilabel:`Create Backorder` button. Doing so confirms the items being shipped immediately and
creates a new delivery order for the items that will be shipped later.

.. screenshot:: setup-configuration-multipack-backorder-pop-up
   :menu: Inventory ‣ Delivery Orders
   :shows: The "Create Backorder?" pop-up window shown when validating a delivery order with unshipped quantities.
   :highlight: The "Create Backorder" button (red frame).
   :module: stock
   :notes: English UI, light theme, 1440px width.

The backorder delivery order will be listed in the chatter of the original delivery order in a
message that reads :guilabel:`The backorder WH/OUT/XXXXX has been created.`. Click on
:guilabel:`WH/OUT/XXXXX` in the message to view the backorder delivery order.

.. screenshot:: setup-configuration-multipack-backorder-chatter
   :menu: Inventory ‣ Delivery Orders
   :shows: The chatter of the original delivery order, showing the link to the backorder that was created.
   :highlight: The backorder link in the chatter (red frame).
   :module: stock
   :notes: English UI, light theme, 1440px width.

The backorder delivery order can also be accessed by navigating to :menuselection:`Inventory`,
clicking the :guilabel:`# Back Orders` button on the :guilabel:`Delivery Orders` card, and selecting
the delivery order.

.. screenshot:: setup-configuration-multipack-back-orders-button
   :menu: Inventory
   :shows: The Inventory overview with the "Delivery Orders" card, showing the "Back Orders" count.
   :highlight: The "Back Orders" count (red frame).
   :module: stock
   :notes: English UI, light theme, 1440px width.

Once the remaining items are ready to be shipped, navigate to the backorder delivery order. The
items can be shipped in a single package by clicking :guilabel:`Validate`, or shipped in multiple
packages by following the steps detailed in the section above.

It is also possible to ship out some of the items while creating another backorder for the rest. To
do so, simply follow the same steps used to create the first backorder.
