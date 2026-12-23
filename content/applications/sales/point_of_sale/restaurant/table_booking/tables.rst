===========================
Tables and table assignment
===========================

The bookable tables of a restaurant come from the :guilabel:`Floors` selected on the
:doc:`restaurant <setup>`. The :guilabel:`Tables` tab of the restaurant lists them, read-only, with
their :guilabel:`Floor`, :guilabel:`Seats`, :guilabel:`Min Guests` and :guilabel:`Booking
Priority`, followed by the table combinations of these floors.

.. _pos/table-booking/tables:

Bookable tables
===============

Tables are edited on the floors: go to :menuselection:`Point of Sale --> Configuration --> Floor
Plans` (see :ref:`pos/restaurant/floors/backend`) and open a floor. The table lines have three
booking columns; :guilabel:`Bookable` is shown by default, the other two can be added with the
optional columns toggle. They are also on the form of a table:

- :guilabel:`Bookable`: guests can be booked on this table. Untick it for the tables kept for
  walk-in guests. A party in the :doc:`walk-in queue <walk_ins>` can be seated at any table, bookable
  or not.
- :guilabel:`Min Guests`: the smallest party eYssen seats at this table (`0` means one guest). The
  largest party is the number of :guilabel:`Seats`.
- :guilabel:`Booking Priority`: among tables that fit a party equally well, the lower number is
  assigned first.

.. screenshot:: sales-table-booking-floor-tables
   :menu: Point of Sale ‣ Configuration ‣ Floor Plans ‣ (a floor)
   :shows: A floor form with its table lines; the "Bookable", "Min Guests" and "Booking Priority" columns are visible next to "Seats", and one table is not bookable.
   :highlight: The three booking columns (red frame).
   :data: Floor "Main Room" with tables 1 to 6 (2, 2, 4, 4, 6 and 8 seats); table 6 not bookable.
   :module: pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width; enable the two hidden columns first.

.. _pos/table-booking/combinations:

Table combinations
==================

A combination is a set of tables that can be pushed together for a larger party. Go to
:menuselection:`Point of Sale --> Table Booking --> Configuration --> Table Combinations` and click
:guilabel:`New`:

- :guilabel:`Name`: for example *Tables 4 + 5*;
- :guilabel:`Floor` and :guilabel:`Tables`: at least two tables, all on that floor;
- :guilabel:`Total Seats`: the sum of the seats of the tables;
- :guilabel:`Min Guests` and :guilabel:`Max Guests`: the party sizes the combination is used for.
  `0` in :guilabel:`Max Guests` means the total seats.

eYssen uses a combination only when no single table fits the party, and only when all its tables are
free. A combination that is no longer used can be archived.

.. screenshot:: sales-table-booking-combination-form
   :menu: Point of Sale ‣ Table Booking ‣ Configuration ‣ Table Combinations ‣ (a combination)
   :shows: A table combination form with the name, the floor, two tables as tags, the total seats, and the minimum and maximum guests.
   :data: Combination "Tables 4 + 5", floor "Main Room", tables 4 and 5 (8 seats), Min Guests 5, Max Guests 8.
   :module: pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width, crop to the form.

.. _pos/table-booking/assignment:

Table assignment
================

When :guilabel:`Assign Tables Automatically` is enabled on the :guilabel:`Tables` tab of the
restaurant (the default), every new booking gets a table on save:

#. eYssen takes the free single table that fits the party best: its :guilabel:`Min Guests` and
   :guilabel:`Seats` include the party size, the fewest seats are left empty, and then the lowest
   :guilabel:`Booking Priority` wins.
#. If no single table fits, eYssen takes a free table combination for that party size.

When the setting is disabled, a booking is accepted only if a table would be free, but no table is
written on it: the staff assigns the tables by hand. Such bookings show :guilabel:`No table` in the
POS.

The staff can always choose the tables of a booking. When a booking is moved to another time,
eYssen assigns its tables again, unless they were chosen by hand.

A table is busy:

- while a booking that is not cancelled holds it, from its start to its end plus the
  :guilabel:`Table Reset (min)` time of the restaurant;
- while an open POS order is on it: eYssen expects the table to be free one turn time after the
  order was opened, and at the earliest one slot increment from now;
- when it is merged with another table in the POS: merged tables are busy together.

.. _pos/table-booking/availability:

Available times
===============

For a party size and a day, eYssen offers the start times of each opening period, every
:guilabel:`Slot Increment (min)`, as long as the party's turn time ends within the period. A start
time is full when one of these is true; the POS shows the reason under the time:

- :guilabel:`Closed`: no opening period at that time, or a closed special day;
- :guilabel:`Too many arrivals at this time`: the :guilabel:`Pacing (covers per slot)` limit;
- :guilabel:`Service period full`: the :guilabel:`Max Covers` of the period or of the special
  hours;
- :guilabel:`Restaurant full at this time`: the :guilabel:`Max Guests at Once` limit;
- :guilabel:`Experience full`: the :guilabel:`Max Covers per Day` of the
  :doc:`experience <deposits_experiences>`;
- :guilabel:`No free table`: no table or combination fits the party at that time.

Online, the :ref:`booking window and the party size rules <pos/table-booking/rules>` limit the times
further.

.. _pos/table-booking/overbooking:

Overbooking
-----------

The staff can book a full time or a busy table on purpose. In the POS, show the full times and
select one, then tick the overbooking checkbox; or choose the tables by hand and tick
:guilabel:`Allow overbooking if these tables are taken`. eYssen saves the booking and writes in its
chatter who forced the overbooking and why the time was full. Only users with the :guilabel:`Host`
level of the :ref:`table booking access rights <pos/table-booking/access-rights>` can overbook.
