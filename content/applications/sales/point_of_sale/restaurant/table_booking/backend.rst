==================================
Reservations, guests and reporting
==================================

.. _pos/table-booking/reservations:

Reservations
============

Go to :menuselection:`Point of Sale --> Table Booking --> Reservations` to see the table bookings
of all channels. The list opens with the :guilabel:`Upcoming` filter; the walk-in parties that are
still waiting are in :menuselection:`Point of Sale --> Table Booking --> Walk-in Queue`.

The views:

- **list**: :guilabel:`Date & Time`, :guilabel:`Guest`, phone, :guilabel:`Guests` (with the total
  of covers), :guilabel:`Tables`, :guilabel:`Source`, the status and the :guilabel:`Service
  Status`. Requests are shown in blue, no-shows in orange, cancelled and finished bookings in grey.
  More columns (restaurant, experience, occasion, payment, amount spent) can be added with the
  optional columns toggle;
- **kanban**: one column per :guilabel:`Service Status`;
- **calendar**: the bookings of the day by time, coloured by restaurant;
- **pivot** and **graph**: see :ref:`pos/table-booking/reporting`.

Search by guest name, phone, email or contact, by :guilabel:`Restaurant`, table or experience. The
filters are :guilabel:`Today`, :guilabel:`Upcoming`, :guilabel:`Requests`, :guilabel:`Active`,
:guilabel:`No-shows`, :guilabel:`Cancelled`, :guilabel:`Waitlist`, :guilabel:`Walk-ins` and
:guilabel:`Deposit Due`; the bookings can be grouped by :guilabel:`Restaurant`, :guilabel:`Source`,
:guilabel:`Service Status`, :guilabel:`Status` or :guilabel:`Day`.

.. screenshot:: sales-table-booking-reservations-list
   :menu: Point of Sale ‣ Table Booking ‣ Reservations
   :shows: The reservations list with the "Upcoming" filter: date and time, guest, phone, guests with the covers total, tables, source and the status badges; one request line in blue.
   :data: About fifteen bookings of the next days from the sources Website, Point of Sale, Phone and Google.
   :module: pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width.

The booking form
----------------

Click :guilabel:`New` or open a booking. The form shows:

- :guilabel:`Guest`: the name of the guest;
- :guilabel:`Booking`: the :guilabel:`Restaurant`, the :guilabel:`Date & Time`, the end time
  (:guilabel:`Until`), the number of :guilabel:`Guests`, the :guilabel:`Experience`, the
  :guilabel:`Tables` (and the :guilabel:`Table Combination` used), the :guilabel:`Source` and the
  :guilabel:`Occasion`;
- the guest details: the contact (:guilabel:`Partner`), phone, email and :guilabel:`Language`, and,
  for a known contact, the guest tags and the number of :guilabel:`Visits` and
  :guilabel:`No-shows`;
- :guilabel:`Service`: the :guilabel:`Arrived At`, :guilabel:`Seated At` and :guilabel:`Finished At`
  times, the :guilabel:`Quoted Wait (min)` of a walk-in party, and the waitlist position;
- :guilabel:`Deposit` (when the restaurant asks for one): the :guilabel:`Deposit / Prepayment`, the
  :guilabel:`Amount Due` and the payment state;
- the :guilabel:`Notes` tab: the :guilabel:`Guest Note` (the message of the guest), the
  :guilabel:`Internal Note` (staff only) and the :guilabel:`Guest Preferences` of the contact;
- the :guilabel:`POS Orders` tab: the orders of the party, the :guilabel:`Amount Spent` and the
  :guilabel:`Spend per Cover`;
- the :guilabel:`Answers` tab: the answers to the questions of the booking form.

A booking entered in the backend gets the :guilabel:`Backend` source and follows the staff rules
(see :ref:`pos/table-booking/rules`). On save, eYssen checks the time and assigns the tables like in
the POS; if the time cannot be booked, the reason is shown.

The buttons in the header follow the service:

- :guilabel:`Confirm` and :guilabel:`Decline`: for a request. :guilabel:`Confirm` also works when
  the deposit is not paid;
- :guilabel:`Arrived`, :guilabel:`Seat` and :guilabel:`Finish`: move the booking through the
  :guilabel:`Expected`, :guilabel:`Arrived`, :guilabel:`Seated` and :guilabel:`Finished` steps of the
  status bar. :guilabel:`Seat` uses the tables of the booking or, if the tables are assigned
  automatically, the best free ones; it does not open a POS order;
- :guilabel:`No-show`: the guests did not come; the tables are released;
- :guilabel:`Notify Guest`: for a waiting walk-in party or a waitlist offer, sends the
  table-ready message by text message or WhatsApp;
- :guilabel:`Reset Status` (managers only): back to :guilabel:`Expected`, for a status set by
  mistake;
- :guilabel:`Cancel Booking`.

Ribbons mark the :guilabel:`Request`, :guilabel:`No-show` and :guilabel:`Cancelled` bookings. The
chatter keeps the history: forced overbookings, confirmations without deposit, automatic no-shows
and waitlist offers.

.. tip::
   The :guilabel:`Upcoming` smart button of a :doc:`restaurant <setup>` opens its upcoming
   bookings, and the :guilabel:`View Table Bookings` button of a contact opens the bookings of that
   guest.

.. _pos/table-booking/no-show:

Automatic no-shows
------------------

When the restaurant has a :guilabel:`Hold Late Guests (min)` time, the scheduled action
:guilabel:`Table Booking: Mark Late Guests as No-show` runs every five minutes. It marks the
expected bookings whose start is that many minutes past as no-shows, releases their tables (which
can then be offered to the waitlist), and writes a note on each booking. Bookings of guests who
have arrived or are seated are not touched.

.. _pos/table-booking/guests:

Guests
======

The contact form has a :guilabel:`Restaurant Guest` tab for the users with the table booking
access rights:

- :guilabel:`Statistics`: the number of :guilabel:`Table Bookings`, :guilabel:`Visits`,
  :guilabel:`No-shows` and :guilabel:`Cancellations`, the :guilabel:`Last Visit` and the
  :guilabel:`Total Spent` in the POS orders of the bookings. A visit is a confirmed booking whose
  party was seated or marked as present. Waitlist entries are not counted.
- :guilabel:`Staff Notes`: the :guilabel:`Guest Tags` and the :guilabel:`Guest Preferences`, for
  example a favourite table or the allergies the guest told you about.
- :guilabel:`View Table Bookings`: the bookings of the guest.

The statistics are computed from the bookings. The tags and the preferences are entered only by
the staff, here or in the :ref:`POS booking panel <pos/table-booking/guest>`: eYssen infers nothing
automatically.

To manage the tags, go to :menuselection:`Point of Sale --> Table Booking --> Configuration -->
Guest Tags`. Each tag has a name and a colour, for example *Regular* or *Wheelchair*. Hosts can
create and edit tags; only managers can delete them.

.. _pos/table-booking/reporting:

Reporting
=========

Go to :menuselection:`Point of Sale --> Table Booking --> Reporting` (managers only). The
:guilabel:`Table Booking Analysis` opens in the pivot view, grouped by :guilabel:`Source`, with the
bookings of all statuses. The measures are:

- :guilabel:`Covers`: the number of guests;
- :guilabel:`No-show Rate (%)`: the share of no-shows;
- :guilabel:`Amount Spent` and :guilabel:`Spend per Cover`: from the POS orders linked to the
  bookings;
- :guilabel:`Lead Time (h)`: the average number of hours between the booking and its start;
- :guilabel:`Turn (min)`: the average number of minutes between seating and finishing.

The graph view shows the covers per day. Use the filters of the :ref:`reservations
<pos/table-booking/reservations>`, for example :guilabel:`No-shows` or :guilabel:`Walk-ins`, to
analyse a part of the bookings.

.. screenshot:: sales-table-booking-reporting
   :menu: Point of Sale ‣ Table Booking ‣ Reporting
   :shows: The "Table Booking Analysis" pivot with the weeks in rows, the sources in columns and the measures Covers, No-show Rate (%), Amount Spent and Spend per Cover.
   :data: Bookings of the last two months from the sources Website, Point of Sale, Phone, Google and Walk-in.
   :module: pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width.
