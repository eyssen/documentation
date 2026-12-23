=============
Table booking
=============

**Table booking** lets a restaurant take reservations for its tables and run the service from the
Point of Sale. Bookings are made by the staff in the POS or in the backend, and by guests through
the online channels. The POS shows the bookings of the day, seats the parties, opens their orders,
and keeps a queue of the walk-in guests.

How it works:

- A **restaurant** is the unit that is booked. It names the :ref:`floors <pos/restaurant/floors>`
  whose tables can be booked and the points of sale that handle its bookings.
- The restaurant is open during its **opening periods** (for example *Lunch* and *Dinner*). **Special
  days** close it or give it other hours on given dates.
- A party holds its table for a **turn time** that depends on the number of guests. eYssen assigns
  the best fitting free table, or a **table combination** for a larger party.
- **Rules** limit the online bookings: party size, the number of guests that may arrive at the same
  time, the maximum number of guests in the restaurant, a **deposit** or a prepaid **experience**.
- Every change of a booking reaches the points of sale of the restaurant at once.

Bookings arrive from several channels; the :guilabel:`Source` of each booking shows where it came
from:

- :guilabel:`Point of Sale` and :guilabel:`Phone`: entered by the staff in the POS;
- :guilabel:`Backend`: entered in :menuselection:`Point of Sale --> Table Booking --> Reservations`;
- :guilabel:`Website` and :guilabel:`Website Widget`: the online booking page and the booking widget,
  see :doc:`/applications/websites/website/table_booking`;
- :guilabel:`Google`: bookings made from the restaurant's Google listing, see
  :doc:`/applications/websites/google/table_booking`;
- :guilabel:`AI Phone`: bookings taken by the AI phone host, see
  :doc:`/applications/productivity/ai/phone_host`;
- :guilabel:`Walk-in`: parties added to the :doc:`walk-in queue <table_booking/walk_ins>`.

.. note::
   Table booking is built on the :doc:`Appointments </applications/productivity/appointments>`
   application, which is installed with it. Unlike other appointments, a table booking creates no
   calendar event. The emails sent to the guests are set on the restaurant; text messages and
   WhatsApp messages are described in :doc:`/applications/productivity/appointments/guest_messages`.

.. _pos/table-booking/enable:

Enable table booking
====================

#. Go to :menuselection:`Point of Sale --> Configuration --> Settings` and select the point of
   sale in the :guilabel:`Point of Sale` field.
#. In the :guilabel:`Restaurant Mode` section, make sure :guilabel:`Is a Bar/Restaurant` is
   enabled, then enable :guilabel:`Table Booking`.
#. Click :guilabel:`Save`. The message :guilabel:`Save this page and come back here to set up the
   feature.` is shown until the page is saved.
#. Back in the :guilabel:`Table Booking` setting, select the restaurants handled by this point of
   sale in the :guilabel:`Restaurants` field. Click :icon:`oi-arrow-right` :guilabel:`Restaurants`
   to create or open a restaurant (see :doc:`table_booking/setup`).
#. Click :guilabel:`Save`.

.. screenshot:: sales-table-booking-pos-setting
   :menu: Point of Sale ‣ Configuration ‣ Settings
   :shows: The "Restaurant Mode" section of the POS settings with "Is a Bar/Restaurant" and "Table Booking" enabled; under "Table Booking", the "Restaurants" field holds one restaurant and the "Restaurants" link button is visible.
   :highlight: The "Table Booking" setting block (red frame).
   :data: POS "Bistro"; restaurant "Bistro Main Room".
   :module: pos_restaurant, pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width, crop to the "Restaurant Mode" section.

The link between a point of sale and a restaurant can also be set from the restaurant, in its
:guilabel:`Points of Sale` field: both fields show the same link. A point of sale shows the
bookings only when it is in restaurant mode, :guilabel:`Table Booking` is enabled, and at least one
restaurant is selected.

The :menuselection:`Point of Sale --> Table Booking` menu gives access to:

- :guilabel:`Reservations` and :guilabel:`Walk-in Queue`: the bookings, see
  :doc:`table_booking/backend` and :doc:`table_booking/walk_ins`;
- :guilabel:`Reporting`: the booking analysis, see :ref:`pos/table-booking/reporting`;
- :guilabel:`Configuration`: :guilabel:`Restaurants`, :guilabel:`Experiences`, :guilabel:`Table
  Combinations` and :guilabel:`Guest Tags`.

.. _pos/table-booking/access-rights:

Access rights
=============

The :guilabel:`Table Booking` category of the :ref:`access rights <access-rights/users>` has two
levels:

- :guilabel:`Host`: the front-of-house staff. A host sees and edits every table booking, runs the
  service in the POS and in the backend, manages the walk-in queue, and edits the guest tags and
  preferences. The restaurants, experiences and table combinations are read-only for a host.
- :guilabel:`Manager`: configures the restaurants, their opening periods and rules, the
  experiences, the table combinations and the guest tags, opens the :guilabel:`Reporting` menu, uses
  the :guilabel:`Reset Status` button of a booking and the :guilabel:`Sharing` tab of a restaurant.

The levels follow the Point of Sale rights: every Point of Sale :guilabel:`User` is a host and every
Point of Sale :guilabel:`Administrator` is a table booking manager. The administrator is a manager
from the installation. A table booking manager can edit restaurants only, not the other appointment
types of the Appointments application.

.. note::
   A user without the host rights does not see the :guilabel:`Bookings` button in the POS. If the
   rights cannot be checked when the POS starts (no connection to the server), the button stays
   visible and the booking screen explains the situation.

.. toctree::
   :titlesonly:

   table_booking/setup
   table_booking/tables
   table_booking/deposits_experiences
   table_booking/pos
   table_booking/walk_ins
   table_booking/backend
