========================
Deposits and experiences
========================

.. _pos/table-booking/deposits:

Deposits
========

A deposit protects the restaurant against no-shows: the guest pays it online when booking. Open the
:doc:`restaurant <setup>` and go to the :guilabel:`Deposit` tab:

- :guilabel:`Deposit`:

  - :guilabel:`No deposit`;
  - :guilabel:`Per guest`: the :guilabel:`Deposit Amount` is charged for every guest of the party;
  - :guilabel:`Fixed amount`: the :guilabel:`Deposit Amount` is charged once per booking.
- :guilabel:`Deposit Amount`.
- :guilabel:`Deposit From Guests`: the deposit is only asked from parties of this size or larger.
  `0` means always.
- :guilabel:`Allow Refund Until Hours`: a paid deposit is refunded automatically when the booking
  is cancelled at least this many hours before its start (`0`: until the start). After that, no
  automatic refund is made and a note on the booking asks for a manual follow-up.
- :guilabel:`Payment Required`: read-only. eYssen enables it when the restaurant asks for a deposit
  or has a prepaid experience.
- :guilabel:`Currency`: in a multi-currency database.

A booking with a deposit to pay stays a **request** until the payment is done. In the POS, its
deposit chip shows :guilabel:`Deposit due`, :guilabel:`Deposit authorized`, :guilabel:`Deposit
paid`, :guilabel:`Deposit refunded` or :guilabel:`Deposit failed`, with the amount. The staff can
confirm the request without the deposit (:guilabel:`Confirm`); eYssen then writes in the chatter who
confirmed it without the online deposit. The :guilabel:`Deposit Due` filter of the
:doc:`reservations <backend>` lists the bookings whose deposit is not paid.

Walk-in parties never pay a deposit.

.. note::
   The online payment uses the payment providers of the database and the payment flow of the
   :doc:`Appointments </applications/productivity/appointments>` application. When the staff
   enters a booking that needs a deposit in the POS, the booking dialog shows the amount, and the
   booking stays a request until it is paid or confirmed by the staff.

.. _pos/table-booking/experiences:

Experiences
===========

An experience is a bookable offer of the restaurant, such as a tasting menu, a themed evening or a
brunch. The guests book it together with their table: the tables are reserved by the same rules as
for a plain table booking.

Go to :menuselection:`Point of Sale --> Table Booking --> Configuration --> Experiences`, or to the
:guilabel:`Experiences` tab of the restaurant, and click :guilabel:`New`:

- the name and an image;
- :guilabel:`Restaurant`;
- :guilabel:`Price per Guest`;
- :guilabel:`Prepayment Required`: the guests pay the full price (price per guest × guests) when
  they book online. A prepaid experience makes the booking a request until it is paid, like a
  deposit;
- :guilabel:`Duration (min)`: how long the tables are held. `0` uses the turn time of the
  restaurant;
- :guilabel:`Available From` and :guilabel:`Available Until`: the dates the experience is offered;
- :guilabel:`Min Guests` and :guilabel:`Max Guests`: the party sizes that can book the experience
  online (`0` in :guilabel:`Max Guests`: the limit of the restaurant);
- :guilabel:`Max Covers per Day`: the number of guests who can book the experience on one day
  (`0`: no limit);
- :guilabel:`Time Windows` tab: the weekdays and the local times at which the experience can start
  (:guilabel:`Start Time`) and by which the seating must end (:guilabel:`End Time`). Leave it empty
  to use the opening periods of the restaurant. On a day with special hours, the windows are cut to
  those hours; on a closed day, the experience is not offered;
- :guilabel:`Description` tab: what the guests can expect.

The order of the experiences in the list (drag the handle) is the order shown to the guests. An
experience that is no longer offered can be archived.

.. screenshot:: sales-table-booking-experience-form
   :menu: Point of Sale ‣ Table Booking ‣ Configuration ‣ Experiences ‣ (an experience)
   :shows: An experience form with an image, the name, the restaurant, the price per guest, "Prepayment Required" ticked, the duration, the availability dates, the guest limits, and the "Time Windows" tab with two evening windows.
   :data: Experience "Tasting menu", restaurant "Bistro Main Room", 45.00 per guest, duration 150 min, Friday and Saturday 18:30-23:00, Min Guests 2, Max Guests 6, Max Covers per Day 24.
   :module: pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width.

In the POS booking dialog, the :guilabel:`Experience` field lists the experiences of the restaurant
with their price; :guilabel:`None (regular table)` books a plain table.
