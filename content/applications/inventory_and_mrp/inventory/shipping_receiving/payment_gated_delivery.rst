======================
Payment-gated delivery
======================

For prepayment sales flows — a proforma invoice, a down payment, or any other "pay first, ship
later" arrangement — goods must not physically leave the warehouse before the money has actually
arrived. **Payment-gated delivery** holds the outgoing delivery of a sales order for as long as the
order is unpaid: the delivery cannot be validated, and depending on the payment term its stock is
released or kept reserved. The hold is lifted automatically as soon as the money received covers the
whole order. A privileged user can still override the hold and ship early, and the override is recorded in the
chatter.

.. seealso::
   - :doc:`delivery_payment` — restricting payment methods per delivery method
   - :doc:`cash_on_delivery` — collecting payment at handover instead of before shipping

.. screenshot:: payment-gated-delivery-order-banner
   :menu: Sales ‣ Orders ‣ Orders
   :shows: A confirmed sales order with the banner warning that the delivery is held until the order is paid.
   :highlight: The banner (red frame).
   :notes: English UI, light theme, 1440px width.

Configuration
=============

#. Go to :menuselection:`Sales --> Configuration --> Settings` and enable :guilabel:`Deliveries Wait
   for the Payment` in the :guilabel:`Shipping` section. It also installs the *Inventory* app.
#. Go to :menuselection:`Accounting app --> Configuration --> Payment Terms`, open (or create) the
   payment term used for prepaid sales, and tick :guilabel:`Require payment before delivery`. Leave
   it unticked on terms such as cash on delivery.
#. In :guilabel:`Stock before payment`, choose what happens to the stock while the order is unpaid
   (see :ref:`inventory/shipping_receiving/payment-gate-stock`).
#. Add the users who may ship unpaid orders, for example warehouse supervisors, to the
   :guilabel:`Deliver without payment` group (category :guilabel:`Inventory`). They also need the
   usual access to the *Inventory* app.

Only orders with such a payment term are held. Orders with another payment term, or without one, are
delivered as usual.

.. screenshot:: payment-gated-delivery-payment-term-toggle
   :menu: Accounting ‣ Configuration ‣ Payment Terms ‣ (a payment term)
   :shows: Payment term form with "Require payment before delivery" ticked and the "Stock before payment" choice below it.
   :highlight: The two fields (red frame).
   :notes: English UI, light theme, 1440px width.

.. _inventory/shipping_receiving/payment-gate-stock:

Stock before payment
--------------------

:guilabel:`Stock before payment` is displayed when :guilabel:`Require payment before delivery` is
ticked:

- :guilabel:`Release the reservation` (default): the stock is free until the order is paid, so
  another customer can take it. :guilabel:`Check Availability` does not reserve anything on a held
  delivery. The products are reserved when the payment arrives, if they are still available;
- :guilabel:`Keep the reservation`: the stock stays reserved for the order, and
  :guilabel:`Check Availability` works as usual. Only the shipping is blocked.

.. tip::
   Keep the reservation when customers normally pay within a few days and rely on getting the goods.
   Release it when many orders are never paid and would block the stock.

Changing :guilabel:`Stock before payment` does not immediately reserve or release stock on existing
deliveries. However, the next reservation of a held delivery, for example with :guilabel:`Check
Availability`, follows the new choice.

Remove the condition from a payment term
----------------------------------------

The setting applies to orders from their confirmation on. Unticking
:guilabel:`Require payment before delivery` does **not** release the deliveries that are already
held, and a later payment does not release them either. Accounting administrators see their number
in :guilabel:`Deliveries currently held` on the payment term. To free them, click
:guilabel:`Release held deliveries`, which is displayed once the option is unticked. It releases the
deliveries of the active companies and logs the release on each of them.

How a delivery is held
======================

When a sales order with such a payment term is confirmed, all its open *outgoing* transfers are
held. If the order is already fully paid at that moment, for example because a proforma was settled
before the confirmation, nothing is held.

A held delivery is recognizable by:

- the red :guilabel:`Unpaid` ribbon and the :guilabel:`Held for payment` switch on the transfer;
- the warning *Delivery is held until this order is paid.* at the top of the sales order;
- the :guilabel:`Held for payment` filter and the optional :guilabel:`Held for payment` column of
  the transfers list.

Clicking :guilabel:`Validate` on a held delivery shows an error instead of shipping the goods, and
points to the :guilabel:`Release for delivery` button.

.. screenshot:: payment-gated-delivery-picking-on-hold
   :shows: Delivery transfer showing the "Unpaid" ribbon and the "Held for payment" switch.
   :highlight: The ribbon and the switch (red frames).
   :notes: English UI, light theme, 1440px width.

.. note::
   The :guilabel:`Hold` switch of a transfer (see :doc:`../warehouses_storage/stock_control`) is
   independent of the payment. Switching it off does not release a delivery that is held for
   payment, and the payment does not switch it off. A paid delivery whose :guilabel:`Hold` is still
   on is not reserved until the switch is turned off.

.. important::
   When :guilabel:`Deliveries Wait for the Payment` is switched off in the settings, the held deliveries
   can be shipped.

Automatic release when the order is paid
========================================

An order counts as paid once the money received for it reaches the total of the order. The program
adds up the payments of its invoices and down payment invoices, and the online payments that are not
on an invoice yet. An order that was paid online in full is therefore released without an invoice.
The held deliveries are then released automatically, and the stock is reserved if it was not.

.. important::
   A paid down payment invoice that covers only a part of the order does not release the delivery. The
   rest has to arrive first.

.. note::
   :guilabel:`In Payment` counts as paid: the amount has been registered, only the reconciliation
   with the bank statement is pending. Differences from cash rounding do not hold the delivery.

If the money is no longer enough later, for example because a payment is reversed or the order becomes
larger, the deliveries of the order that are not done yet are held again, unless somebody released
them by hand.

Credit notes change the amount that is expected:

- a credit note for returned goods or for a price reduction lowers it;
- a credit note for half of the price or more, on goods that are not delivered yet, counts as a
  cancellation of these goods. They stay held until they are removed from the transfer;
- a credited down payment counts as money that was given back.

Deliveries that had been released before the program was updated to this rule stay released.

Release a delivery before payment
=================================

Sometimes a delivery needs to ship before the order is fully paid, for example for a trusted
customer. Users in the :guilabel:`Deliver without payment` group see the
:guilabel:`Release for delivery` button on a held transfer. After a confirmation, the hold is
lifted, and the chatter records who released the delivery and when.

A delivery released by hand is not held again, even if the order is still unpaid.

.. screenshot:: payment-gated-delivery-release-button
   :shows: Release for delivery button on a held transfer, with its confirmation prompt.
   :notes: English UI, light theme, 1440px width.

Backorders
==========

If a delivery is shipped partially and a backorder is created for the rest while the order is still
unpaid, the backorder is held too, even if the original transfer was released by hand. Its stock
follows the :guilabel:`Stock before payment` choice of the payment term.
