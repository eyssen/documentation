==========================
Walk-in queue and waitlist
==========================

.. _pos/table-booking/walk-ins:

Walk-in queue
=============

Guests who come without a booking while every suitable table is taken can wait in the walk-in
queue. On the :ref:`booking screen <pos/table-booking/screen>` of the POS, click
:guilabel:`Walk-ins` to open the :guilabel:`Walk-in queue` panel.

To add a party:

#. Click :guilabel:`Add party`.
#. Select the restaurant (when the point of sale handles several), set the number of guests, and
   type the :guilabel:`Name`, the :guilabel:`Phone (to notify when the table is ready)` and a
   :guilabel:`Note`.
#. Check the :guilabel:`Quoted wait`: :guilabel:`Table free now`, *about N min*, or
   :guilabel:`No table within 4 hours`.
#. Click :guilabel:`Add to queue`.

The queue lists the parties in their order, with the time they have been waiting, the wait quoted
to them and the current estimate. For each party:

- :guilabel:`Seat`: seats the party at the best free table and opens its order;
- :guilabel:`Choose table`: choose the tables, then click :guilabel:`Seat`;
- :guilabel:`Table ready`: sends the guest a message that the table is ready, by text message or
  WhatsApp (see :doc:`/applications/productivity/appointments/guest_messages`). Shown when a phone
  number was given;
- :icon:`fa-times` (:guilabel:`Remove from queue`): the party has left.

.. screenshot:: sales-table-booking-walk-in-queue
   :menu: (POS interface) ‣ Bookings ‣ Walk-ins
   :shows: The "Walk-in queue" panel with the "Add party" form open (4 guests, name, phone, quoted wait "about 25 min") and two parties in the queue with their waiting time, quoted wait, estimate and the "Seat", "Choose table" and "Table ready" buttons.
   :highlight: The quoted wait (red frame).
   :data: Restaurant "Bistro Main Room"; parties "Nagy" (2 guests, waiting 12 min) and "Smith" (5 guests, waiting 4 min).
   :module: pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width, crop to the right panel.

How the wait is estimated: eYssen looks for the earliest moment, in five-minute steps over the next
four hours, when a table that fits the party is free, taking into account the bookings, the seated
parties, the open orders, and the parties ahead in the queue. The result is rounded up to five
minutes. The pacing limit is not taken into account.

Rules for walk-in parties:

- they can be seated at any table, also at the tables that are not bookable;
- they never pay a deposit;
- they receive no email, and only the messages the staff sends on purpose (:guilabel:`Table
  ready`).

The parties in the queue are also listed in the backend, in :menuselection:`Point of Sale --> Table
Booking --> Walk-in Queue`, where the :guilabel:`Seat` and :guilabel:`Notify Guest` buttons of the
:doc:`booking form <backend>` can be used. Once seated, a walk-in party is a booking like the others,
with the :guilabel:`Walk-in` source.

.. _pos/table-booking/waitlist:

Waitlist
========

When :guilabel:`Waitlist Enabled` is set on the :ref:`restaurant <pos/table-booking/rules>`, a party
can wait for a full time of a later moment or day:

- in the POS, when a booking cannot be saved, click :guilabel:`Add to the waitlist` in the booking
  dialog;
- online, the guests can join the waitlist from the booking page (see
  :doc:`/applications/websites/website/table_booking`).

A waitlisted booking shows the :guilabel:`Waitlist` status and its position. When a table is freed
on that day (a cancellation, a no-show, a party that finishes early, or an offer that lapsed),
eYssen offers it to the waiting parties that fit, in the order they joined, at most
:guilabel:`Waitlist Notify Batch` parties at a time. The guests receive the :guilabel:`Email on
Waitlist Offer` (and a text or WhatsApp message if these channels are set up) and have
:guilabel:`Waitlist Hold Minutes` to confirm. The booking then shows :guilabel:`Offer sent`. The
:guilabel:`Waitlist` filter of the :doc:`reservations <backend>` lists the waiting and offered
parties.
