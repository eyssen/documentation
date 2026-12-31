===================
Restaurant features
===================

eYssen Point of Sale provides various features to manage a restaurant or a bar:

- :ref:`Organizing the floors and tables <pos/restaurant/floors>`;
- :ref:`Taking orders <pos/restaurant/orders>`;
- :ref:`Communicating with the kitchen or bar through the POS <pos/restaurant/orders-printing>`;
- :ref:`Printing and splitting bills <pos/restaurant/bills>`;
- :ref:`Collecting tips <pos/restaurant/tips>`;
- :doc:`Setting different taxes for takeaway food <pricing/fiscal_position>`;
- :doc:`Taking table bookings and managing a walk-in queue <restaurant/table_booking>`.

Three main buttons in the POS register allow for navigating between the :ref:`Floor plan
<pos/restaurant/floors>` view, tables, and :ref:`orders <pos/restaurant/orders>`:

- :guilabel:`Plan`: Access the :ref:`Floor plan <pos/restaurant/floors>` view.
- :guilabel:`Table`: Enter a table number, a table name, or an order number, then click
  :guilabel:`Jump` to access them. The button's label updates to display the selected table; a long
  name is cut, and hovering the button shows it in full. When applicable, click :guilabel:`Book
  table` to confirm the table's occupancy.
- :icon:`fa-plus-circle` (:guilabel:`order`): :ref:`Create a direct sales order <pos/restaurant/orders>`
  that is not linked to any table. Each click generates the next order in the sequence. Click
  :guilabel:`Release Order` to cancel the order (if no products have been added) and return to the
  :ref:`Floor plan <pos/restaurant/floors>` view.

.. note::
   - Entering a number through the :guilabel:`Table` button that does not match an existing table
     number creates a direct sales order.
   - A table that has a :ref:`name <pos/restaurant/floors/table-name>` is shown by its name
     everywhere in the POS. A table without a name is shown by its number.

.. important::
   To configure restaurant-specific settings, the :guilabel:`Is a Bar/Restaurant` setting under the
   :guilabel:`Restaurant Mode` section must be enabled in the :ref:`POS settings
   <configuration/settings>`.

.. _pos/restaurant/floors:

Floors and tables
=================

The :guilabel:`Floor plan` view is the first screen displayed when :ref:`accessing the POS register
<pos/session-start>`. It enables managing restaurant floors and tables, and monitoring
table status in real time (occupancy, kitchen orders and, with :doc:`table booking
<restaurant/table_booking>`, reservations).

.. example::
   .. screenshot:: pos-restaurant-floor-plan
      :menu: (POS interface) ‣ Floor plan
      :shows: A restaurant floor plan in the POS with tables of different shapes and colors: a free table with a booking badge "15:00", a seated table with a green booking badge and an order sent to the kitchen, a table with an orange booking badge, a table with a pending order, and a free table.
      :module: pos_restaurant, pos_restaurant_appointment
      :data: Floor "Main Room" with tables 101 to 105.
      :notes: English UI, light theme, 1440px width; scale down to about 90 % of the page width.

   - Table 101: The table is currently available; its badge shows the next booking at 15:00.
   - Table 102: A booked party is seated (green badge), and an order is sent to the kitchen.
   - Table 103: The booked guests are expected within the hour (orange badge).
   - Table 104: The table has a pending order.
   - Table 105: The table is available.

   The booking badges are shown when :ref:`table booking <pos/table-booking/floor>` is enabled.

Configuration
-------------

Creating floors and tables allows managing table selection and :ref:`orders
<pos/restaurant/orders>`.

.. _pos/restaurant/floors/backend:

From the POS backend
~~~~~~~~~~~~~~~~~~~~

To create floors and tables from the backend, go to :menuselection:`Point of Sale --> Configuration
--> Floor Plans`, and click :guilabel:`New`. Follow the next steps to configure the :guilabel:`Floor
plan`:

#. Enter a :guilabel:`Floor Name`.
#. Select the related :guilabel:`Point of Sales`.
#. Optionally, hover the mouse over the placeholder image and click the :icon:`fa-pencil`
   (:guilabel:`Edit`) icon to add a background image to the restaurant layout.
#. Click :guilabel:`Add a line` to create and configure a table:

   - Optionally, enter a :guilabel:`Table Name`, such as `Counter 1` or `Terrace 2`. Leave it empty
     to show the table number.
   - Enter a :guilabel:`Table Number`.
   - Fill in the number of :guilabel:`Seats`.
   - Set the table's :guilabel:`Shape`.
#. Optionally, activate additional settings by clicking the :icon:`oi-settings-adjust`
   (:guilabel:`settings`) icon:

   - Adjust the :guilabel:`Height`, :guilabel:`Width`, and :guilabel:`Color`.
   - Tick the :guilabel:`Active` checkbox to make a table available or not.
#. Save.

.. note::
   - Click the :icon:`fa-trash-o` (:guilabel:`trash`) icon to delete a table.

.. tip::
   To create a :guilabel:`Floor plan` quickly, go to the :guilabel:`Restaurant Mode` section of the
   :ref:`POS settings <configuration/settings>`. Under :guilabel:`Floors & Tables Map`, type the
   floor name in the :guilabel:`Floors` field, and press `Enter`.

.. _pos/restaurant/floors/frontend:

From the POS frontend
~~~~~~~~~~~~~~~~~~~~~

To create floors and tables from the frontend, :ref:`open the POS register <pos/session-start>`,
click the :icon:`fa-bars` (:guilabel:`hamburger menu`) icon in the top right corner of the
:guilabel:`Floor plan` view, then :guilabel:`Edit Plan`. To configure the :guilabel:`Floor plan`,
follow the next steps:

#. Click the :icon:`fa-plus` (:guilabel:`Add Floor`) icon to add a floor.
#. Enter a :guilabel:`Floor name` and click :guilabel:`Apply`.
#. Click the :icon:`fa-paint-brush` (:guilabel:`Change Floor Background`) icon to select a
   background color, or click :icon:`fa-camera` :guilabel:`File` to upload an image.
#. Optionally, click the :icon:`fa-pencil-square-o` (:guilabel:`Rename`) icon to rename the
   :guilabel:`Floor plan`, the :icon:`fa-files-o` (:guilabel:`Clone`) icon to create a copy, or
   the :icon:`fa-trash` (:guilabel:`Delete`) icon to delete it.
#. Click :icon:`fa-plus-circle` :guilabel:`Table` to add a new table. To edit a table, select it
   and click one of the following icons:

      - :icon:`fa-user` (:guilabel:`Seats`): Add or change the number of seats.
      - :icon:`fa-square-o` (:guilabel:`Square`) or :icon:`fa-circle-o` (:guilabel:`Round`): Change
        the table's shape.
      - :icon:`fa-paint-brush` (:guilabel:`Change Floor Background`): Change the table's color.
      - :icon:`fa-pencil-square-o` (:guilabel:`Rename`): Name the table or change its number. See
        :ref:`Name a table <pos/restaurant/floors/table-name>`.
      - :icon:`fa-copy` (:guilabel:`Clone`): Clone the table's attributes using the following table
        number. The copy does not get the name of the source table.
      - :icon:`fa-trash` (:guilabel:`Delete`): Remove the table.
#. Click :guilabel:`Save`.

.. warning::
   Removing a table or a floor is permanent.

.. _pos/restaurant/floors/table-name:

Name a table
~~~~~~~~~~~~

A table can have a name, such as `Counter 1` or `Terrace 2`, in addition to its number. When a table
has a name, the name is shown instead of the number. When it has none, the number is shown.

The name can be set from the backend, in the :guilabel:`Table Name` field of the table, or from the
POS frontend: in :guilabel:`Edit Plan` mode, select the table and click the
:icon:`fa-pencil-square-o` (:guilabel:`Rename`) icon. The :guilabel:`Table name?` dialog opens with
the current name:

- Type a text to name the table.
- Type a number to change the table number. The table then loses its name and is shown by its new
  number.
- Empty the field to remove the name.

The name is shown on:

- the :guilabel:`Floor plan` view and the bar above it while the table is selected in
  :guilabel:`Edit Plan` mode;
- the :guilabel:`Table` button at the top of the POS interface;
- the receipts and the kitchen or bar tickets;
- the bill splitting screen;
- the self-ordering interface and the :doc:`QR codes <self_order>` of the table.

To find a table by name, enter its full name in the :guilabel:`Jump` dialog (capital letters do
not matter). To find orders by table in the POS order list, select :guilabel:`Table` in the search
and type a part of the name. In both places, a number finds the table by its number.

.. tip::
   Give each table a different name. The :guilabel:`Jump` dialog opens the first table that matches.

.. _pos/restaurant/orders:

Order management
================

To take an order, :ref:`open the POS register <pos/session-start>` and follow these steps:

#. Select a :ref:`floor plan <pos/restaurant/floors>` and click a table or click the
   :icon:`fa-plus-circle` (:guilabel:`order`) button at the top to create a direct sales order.
#. Add products to the order.
#. Click :guilabel:`Order` to validate the order.

When ready, :ref:`process the order payment <pos/restaurant/bills/payment>`.

.. tip::
   - To cancel a processed order, click :guilabel:`Actions`, then :guilabel:`Cancel Order`. If an
     :ref:`order printer is configured <pos/restaurant/orders-printing>`, a cancellation ticket is
     automatically printed.
   - To switch to another table order, click the button with the table number or name at the top of
     the POS interface, enter a table number or name, and click :guilabel:`Jump`.
   - Click :guilabel:`Release table` to cancel a table's occupancy.
   - :ref:`Configure a printer <pos/restaurant/orders-printing>` to send an order to the kitchen
     printer when clicking :guilabel:`Order`.

.. _pos/restaurant/floors/transfer:

Order transfer
--------------

To transfer an order to another table from the :ref:`POS interface <pos/restaurant/orders>`, click
:guilabel:`Actions`, then :guilabel:`Transfer / Merge`, and choose the target table in the
:ref:`Floor plan <pos/restaurant/floors>` view:

   - Select an available table to transfer customers and their orders.
   - Select an occupied table to merge customers and their orders.

.. _pos/restaurant/orders-printing:

Order printing
==============

Configuration
-------------

To enable sending orders to a kitchen or a bar printer, :doc:`connect a printer
<configuration/epos_printers>` to eYssen, go to the :ref:`POS settings <configuration/settings>`,
and follow these steps:

#. Scroll down to the :guilabel:`Preparation` section and enable the :guilabel:`Preparation
   Printers` setting.
#. Type the printer's name in the :guilabel:`Printers` field and click :guilabel:`Create and edit`.
#. On the printer setup form, set the :guilabel:`Printer Type`:

   - :guilabel:`Use an Epson printer`, and enter the :guilabel:`Epson Printer IP Address`. See
     :doc:`ePOS printers <configuration/epos_printers>` for the list of compatible models.
   - :guilabel:`Use a PrintNode printer`, and select the :guilabel:`PrintNode Printer`. See
     :ref:`pos/printnode`.
#. Define the product categories to be printed by clicking :guilabel:`Add a line` in the
   :guilabel:`Printed Product Categories` field and selecting the preferred category from the
   popover.
#. Click :guilabel:`Save & Close`.
#. In the :ref:`POS settings <configuration/settings>`, click :guilabel:`Save`.

The printer is then connected to the point of sale and can print kitchen orders and order receipts.

.. note::
   - Printing kitchen orders requires assigning a :guilabel:`PoS Product Category`.
   - To create a :guilabel:`Printed Product Category` on the :guilabel:`Add: Printed Product
     Categories` popover, click :guilabel:`New`. Enter a name, select a :guilabel:`Parent Category`,
     choose a :guilabel:`Color`, click the :icon:`fa-pencil` (:guilabel:`Edit`) icon to add an
     image, determine the product availability, then click :guilabel:`Save & Close`.

.. tip::
   To access all preparation printers from the :ref:`POS settings <configuration/settings>`, scroll
   down to the :guilabel:`Preparation` section, and click :icon:`oi-arrow-right`
   :guilabel:`Printers`. Alternatively, go to :menuselection:`Point of Sale --> Orders -->
   Preparation Printers`.

.. _pos/restaurant/bills:

Bills and payment
=================

.. _pos/restaurant/bills/splitting:

Bill splitting
--------------

To allow bill splitting, go to :menuselection:`Point of Sale --> Configuration --> Settings`, and
enable :guilabel:`Allow Bill Splitting` under the :guilabel:`Restaurant Mode` section.

To split a bill from the :ref:`POS interface <pos/restaurant/orders>`, follow these steps:

#. Click :guilabel:`Actions`, then :guilabel:`Split`.
#. Select at least one product and click :guilabel:`Split Order`.
#. Proceed with the :ref:`payment <pos/restaurant/bills/payment>`.
#. Click :icon:`fa-chevron-right` :guilabel:`Continue` and repeat the process for each guest.

.. note::
   - Splitting a bill requires ordering at least two products and creates a sub-order, which must
     be paid before returning to the main order.
   - Clicking :guilabel:`Split Order` without selecting any product creates an empty sub-order.

.. _pos/restaurant/bills/payment:

Order payment
-------------

To proceed with the order payment from the :ref:`POS interface <pos/restaurant/orders>`, follow
these steps:

#. Click :guilabel:`Payment`.
#. Select a :doc:`payment method <payment_methods>`.
#. Optionally, select a customer and send an invoice to them:

   - Click :icon:`fa-user` :guilabel:`Customer` to select or create a customer account.
   - Enable :icon:`fa-file-text-o` :guilabel:`Invoice` to allow sending an invoice to the
     customer.
#. Click :guilabel:`Validate`.

.. _pos/restaurant/bills/printing:

Receipt printing
----------------

To allow receipt printing, go to :menuselection:`Point of Sale --> Configuration --> Settings`, and
enable :guilabel:`Early Receipt Printing` under the :guilabel:`Restaurant Mode` section.

After a successful :ref:`order payment <pos/restaurant/bills/payment>`, click :icon:`fa-print`
:guilabel:`Print Full Receipt` to generate and print a bill.

.. important::
   If a printer is :doc:`configured and linked <configuration/epos_printers>` to a point of sale,
   the receipt is automatically printed upon payment confirmation.

.. seealso::
   :doc:`/applications/sales/point_of_sale/receipts_invoices`

.. _pos/restaurant/tips:

Tips
====

Configuration
-------------

To allow tipping in a POS, go to the :ref:`POS settings <configuration/settings>`, scroll down to
the :guilabel:`Payment` section, enable :guilabel:`Tips`,  and click :guilabel:`Save`.

.. important::
   - The :guilabel:`Add tip after payment` setting only works for a POS in the United States
     of America with an :doc:`Adyen <payment_methods/terminals/adyen>` or a :doc:`Stripe
     <payment_methods/terminals/stripe>` :ref:`payment terminal <pos/terminals/configuration>`.
   - The :guilabel:`Add tip through payment terminal (Adyen)` setting only works with an
     :ref:`Adyen <adyen/tips>` terminal.

.. note::
   - Saving the :guilabel:`Tips` setting automatically fills the :guilabel:`Tip product` field
     with the preconfigured :guilabel:`[TIPS] Tips` product, which is only used for tips. When
     selecting another product in the :guilabel:`Tip product` field, the chosen product is no
     longer available on the :ref:`POS interface <pos/restaurant/orders>`.
   - Choose only one tip product per POS.

.. _pos/restaurant/tips/add-tips:

Tip and payment
---------------

To process a tip during :ref:`payment <pos/restaurant/bills/payment>`, follow these steps:

#. Click :icon:`fa-heart` :guilabel:`Tip`, add the amount, then click :guilabel:`Ok`.
#. Select a :doc:`payment method <payment_methods>` for the order and the tip.
#. Click :guilabel:`Validate`.

.. tip::
   If the order and the tip are paid using different payment methods, select a :doc:`payment method
   <payment_methods>` for the order, click :icon:`fa-heart` :guilabel:`Tip`, add the tip amount, and
   click :guilabel:`Ok`. Then, select a payment method for the tip and :guilabel:`Validate` the
   payment.

Tip after payment (US only)
---------------------------

To allow tipping after payment for a POS in the United States of America, ensure the :guilabel:`Add
tip after payment` setting is enabled in the :ref:`POS settings <configuration/settings>`. To
process tips after payment, follow these steps:

#. On the :guilabel:`Payment` screen, select a :guilabel:`Card` payment method linked to a
   :doc:`Stripe <payment_methods/terminals/stripe>` or :doc:`Adyen
   <payment_methods/terminals/adyen>` terminal.
#. Click :guilabel:`Close Tab` and select the relevant option in the :guilabel:`Add a tip` screen:

   - :guilabel:`15%`, :guilabel:`20%`, or :guilabel:`25%`: Tip rates based on order total.
   - :guilabel:`No Tip`.
   - :guilabel:`Tip Amount`: Enter the relevant amount in the field.
#. Click :guilabel:`Settle` to validate.

.. toctree::
   :titlesonly:

   restaurant/table_booking
