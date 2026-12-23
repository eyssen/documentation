:show-content:

================
Delivery methods
================

In eYssen, *delivery methods* make it possible to calculate shipping costs directly on sales orders
and e-commerce carts, providing customers and sales teams with accurate shipping fee information.
This transparency helps close sales by showing customers the exact cost for each shipping carrier or
delivery timeframe.

When activated in eYssen, the *Delivery Methods* setting adds the option of calculating the cost of
shipping on sales orders and e-commerce shopping carts.

When integrated with a :ref:`carrier connector <inventory/shipping/third_party>`, shipping prices are
calculated based on the carrier's own pricing information.

.. seealso::
   :ref:`Shipping carrier connectors <inventory/shipping/third_party>`

Configuration
=============

To calculate shipping on sales orders and e-commerce, the **Delivery Costs** module must be
installed. To do so, navigate to the :menuselection:`Apps` application from the main eYssen
dashboard.

Then, remove the :guilabel:`Apps` filter, and type in `Delivery Costs` in the search bar. After
finding the :guilabel:`Delivery Costs` module, click :guilabel:`Install` to install it.

.. screenshot:: setup-configuration-install-module
   :menu: Apps
   :shows: The Apps list with the Apps filter removed and "Delivery Costs" typed in the search bar, showing the module card with its Install button.
   :highlight: The Install button (red frame).
   :module: delivery
   :notes: English UI, light theme, 1440px width.

.. _inventory/shipping/sales-order:

Add shipping
============

Shipping methods are added to sales orders in the form of delivery products, which appear as
individual line items. First, navigate to the desired sales order by going to :menuselection:`Sales
app --> Orders --> Orders`.

Open the desired sales order, then click the :guilabel:`Add shipping` button. The :guilabel:`Add a
shipping method` pop-up window opens. Then, using the drop-down menu, select an available shipping
method.

The :guilabel:`Total Order Weight` is pre-filled based on product weights (that are defined in the
:ref:`Inventory <inventory/product_management/manufacture>` tab for each product form). Edit the
field to specify the exact weight, and then click :guilabel:`Add` to add the shipping method.

.. important::
   The amount defined in :guilabel:`Total Order Weight` overwrites the total product weights defined
   on the product form.

.. note::
   Some connected shipping methods require obtaining rates from the carrier. In this situation,
   click the :icon:`oi-arrow-right` :guilabel:`Get rate` button, and the shipping costs are
   automatically updated from the carrier. These rates cannot be modified.

The shipping cost is added as a line item in the :guilabel:`Order Lines` tab as the
:guilabel:`Delivery Product` detailed on the shipping method form.

.. example::
   A customer purchased a left-sided desk with storage and requested the item be delivered by hand.
   This delivery method is defined as `Furniture Delivery (Manual)` and has a cost of `$200`. The
   sales order contains two line items: one for the desk, and another for the delivery method.

     .. screenshot:: setup-configuration-delivery-product
        :menu: Sales ‣ Orders ‣ Orders
        :shows: The Order Lines tab of a sales order with two lines: the ordered product and the delivery product added by the shipping method.
        :highlight: The delivery product line (red frame).
        :data: Delivery method "Furniture Delivery (Manual)", cost 200.
        :module: delivery
        :notes: English UI, light theme, 1440px width.

Delivery order
--------------

The shipping method added to the sales order is linked to the shipping carrier details on the
delivery order. After confirming the order, a :icon:`fa-truck` :guilabel:`Delivery` smart button
appears at the top of the page. Click the :icon:`fa-truck` :guilabel:`Delivery` smart button to open
the warehouse delivery form. To add or change the delivery method on the delivery itself, open the
:guilabel:`Additional Info` tab and modify the :guilabel:`Carrier` field.

.. screenshot:: setup-configuration-delivery-order
   :menu: Inventory ‣ Delivery Orders
   :shows: The "Additional Info" tab of a delivery order, showing the "Carrier" field filled in from the sales order.
   :highlight: The "Carrier" field (red frame).
   :module: delivery
   :notes: English UI, light theme, 1440px width.

.. toctree::
   :titlesonly:

   setup_configuration/new_delivery_method
   setup_configuration/third_party_shipper
   setup_configuration/labels
   setup_configuration/custom
   setup_configuration/foxpost
   setup_configuration/gls
   setup_configuration/mpl
   setup_configuration/zebra
   setup_configuration/cancel
   setup_configuration/invoicing
   setup_configuration/multipack
   setup_configuration/print_on_validation
   setup_configuration/dispatch
