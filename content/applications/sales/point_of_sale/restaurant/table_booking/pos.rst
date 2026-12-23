==========================
Handle bookings in the POS
==========================

When :ref:`table booking is enabled <pos/table-booking/enable>` on a restaurant point of sale, a
:guilabel:`Bookings` button appears at the top of the :ref:`POS register <pos/session-start>` for
the users with the :guilabel:`Host` level of the :ref:`table booking access rights
<pos/table-booking/access-rights>` (every POS user by default). Its badge counts the bookings of
today that are still expected, arrived or seated. On a small screen, the button shows the
:icon:`fa-calendar-check-o` icon.

Every change of a booking, wherever it is made (another POS, the backend, the website), appears on
all the points of sale of the restaurant at once.

.. important::
   The bookings need a connection to the server. When the server cannot be reached, the
   :icon:`fa-chain-broken` icon appears on the :guilabel:`Bookings` button, the booking screen keeps
   the last known data with the message :guilabel:`The booking server cannot be reached.` and a
   :guilabel:`Retry` button, and the booking actions are unavailable. Taking orders and payments
   are not affected.

.. _pos/table-booking/screen:

Booking screen
==============

Click :guilabel:`Bookings` to open the booking screen.

.. screenshot:: sales-table-booking-pos-screen
   :menu: (POS interface) ‣ Bookings
   :shows: The POS booking screen in list view: the toolbar with the day picker, the search field, the list/timeline switch, the "Walk-ins" and "New booking" buttons; the period tabs "All day", "Lunch 18/60", "Dinner 42/80"; the totals; a list of bookings with time, party size, guest name, tables and status chips; the booking panel open on the right.
   :highlight: The period tabs and the totals bar (red frame).
   :data: Restaurant "Bistro Main Room", today; about ten bookings in various statuses (Expected, Arrived, Seated, Request with "Deposit due"); one guest with a "Regular" tag and a birthday occasion.
   :module: pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width, POS in restaurant mode.

The toolbar:

- :guilabel:`Floor`: back to the :ref:`floor plan <pos/restaurant/floors>`;
- the day: the previous and next day arrows, the date (click it to pick a date), and
  :guilabel:`Today`;
- the restaurant selector, when the point of sale handles several restaurants (:guilabel:`All
  restaurants` or one of them);
- the search field (:guilabel:`Name, phone, table...`): filters the bookings of the day by guest
  name, phone or table. Matching upcoming bookings of other days are listed under :guilabel:`Other
  days`;
- the :icon:`fa-list` (:guilabel:`List`) and :icon:`fa-align-left` (:guilabel:`Timeline`) views
  (not on small screens);
- :guilabel:`Walk-ins`: opens the :doc:`walk-in queue <walk_ins>`; the badge counts the waiting
  parties;
- :guilabel:`New booking`: see :ref:`pos/table-booking/new`.

Below the toolbar, the tabs filter the day by opening period: :guilabel:`All day` or one period,
with the number of booked guests and, if the period has a :guilabel:`Max Covers` limit, the limit
(for example `42/80`). The totals show the :guilabel:`Bookings`, the booked :guilabel:`Covers`
(guests), the :guilabel:`Seated` and :guilabel:`Expected` guests, and the :guilabel:`Remaining`
capacity (a dash when not every period has a cover limit). :guilabel:`Requests` and
:guilabel:`No-shows` appear when there are some. A closed day is announced with its reason.

In the **list**, each booking shows its start and end time, the party size, the guest name with
the guest tags, and icons for an :icon:`fa-gift` occasion, :icon:`fa-sticky-note-o` notes and
:icon:`fa-exclamation-triangle` previous no-shows of the guest. Below are the tables (or
:guilabel:`No table`), the experience and the phone number. On the right, the status chip and the
deposit chip. The finished and no-show bookings are hidden: click :guilabel:`Show ... finished or
no-show bookings` to show them.

The **timeline** shows one row per bookable table with the bookings as bars across the day, a line
at the current time, and a :guilabel:`No table` row for the bookings without a table.

The status chips:

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Status
     - Meaning
   * - :guilabel:`Expected`
     - Confirmed, the guests have not arrived yet.
   * - :guilabel:`Late`
     - Expected, and the start time passed more than five minutes ago.
   * - :guilabel:`Request`
     - Waits for a confirmation (approval, large party or unpaid deposit).
   * - :guilabel:`Arrived`
     - The guests are here, but not seated yet.
   * - :guilabel:`Seated`
     - The guests are at their table.
   * - :guilabel:`Finished`
     - The guests have left; the tables are free.
   * - :guilabel:`No-show`
     - The guests did not come.
   * - :guilabel:`Waiting`
     - A walk-in party in the queue.
   * - :guilabel:`Waitlist` / :guilabel:`Offer sent`
     - The party is on the waitlist / a freed table was offered to it.
   * - :guilabel:`Cancelled` / :guilabel:`Rejected`
     - The booking was cancelled / the request was declined.

.. _pos/table-booking/panel:

Booking panel
=============

Click a booking to open its panel on the right. It shows the time and length of the stay, the party
size, the tables (or :guilabel:`No table assigned`), the phone and email, the experience, the
occasion, the :guilabel:`Source`, the arrival and seating times, the amount spent, and the
:guilabel:`Guest note` and :guilabel:`Internal note`.

The buttons depend on the status of the booking:

- :guilabel:`Confirm`: confirms a request, also when its deposit is not paid.
- :guilabel:`Seat`: seats the party at its tables (if it has none and the tables are assigned
  automatically, at the best free table) and opens the order of the table, with the guest as the customer and the party size as the number of
  guests. The order is linked to the booking. A request is confirmed by seating it. If the guests
  arrive early, their stay starts now.
- :guilabel:`Arrived`: the guests are here but wait, for example at the bar.
- :guilabel:`Seat at other table`: choose :guilabel:`Best free table` or one or more tables (busy
  tables are marked, and the seats are compared with the party size), optionally tick
  :guilabel:`Allow overbooking if the tables are taken`, then click :guilabel:`Seat`.
- :guilabel:`Open order`: for a seated party, opens the order of its table.
- :guilabel:`Finish`: the party has left and the tables become free. Paying the last open order of
  the booking finishes it automatically.
- :guilabel:`Reschedule` and :guilabel:`Edit`: open the booking dialog (see
  :ref:`pos/table-booking/new`).
- :guilabel:`Notify guest`: sends the guest a message that the restaurant is ready for them, by
  text message or WhatsApp (see :doc:`/applications/productivity/appointments/guest_messages`).
  Shown when the booking has a phone number. If no message can be sent, the POS says so.
- :guilabel:`No-show`: the guests did not come; the tables are released.
- :guilabel:`Back to expected` and :guilabel:`Undo no-show`: undo a status set by mistake.
- :guilabel:`Cancel booking`: cancels the booking and releases its tables; the guest receives the
  usual cancellation message.

:guilabel:`Cancel booking`, :guilabel:`No-show` and :guilabel:`Finish` ask for a confirmation
first.

.. screenshot:: sales-table-booking-pos-panel
   :menu: (POS interface) ‣ Bookings ‣ (a booking)
   :shows: The booking panel of an expected booking: the guest name, the status and deposit chips, the time, party size, tables and phone; the action buttons "Seat", "Arrived", "Seat at other table", "Reschedule", "Edit", "Notify guest", "No-show", "Cancel booking"; below, the guest section with visits, bookings, no-shows, cancellations, tags and preferences.
   :highlight: The action buttons (red frame).
   :data: Guest "Anna Kovács", 4 guests, table 3, 19:30-21:00; 6 visits, 1 no-show; tag "Regular"; preference "Window table, nut allergy".
   :module: pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width, crop to the right panel.

.. _pos/table-booking/guest:

Guest history and preferences
-----------------------------

When a customer is linked to the booking, the :guilabel:`Guest` section of the panel shows the
number of :guilabel:`Visits`, :guilabel:`Bookings`, :guilabel:`No-shows` and
:guilabel:`Cancellations`, the last visit, the total spent, the guest tags, the preferences, and the
other upcoming bookings of the guest. Click the :icon:`fa-pencil` (:guilabel:`Edit guest notes`)
icon to select the guest tags and type the preferences (for example allergies or a favourite
table), then click :guilabel:`Save`. eYssen does not fill in tags or preferences by itself: only the
staff does. See :ref:`pos/table-booking/guests`.

.. _pos/table-booking/new:

Create or change a booking
==========================

Click :guilabel:`New booking` in the toolbar. The same dialog opens with :guilabel:`Edit` and
:guilabel:`Reschedule`.

.. screenshot:: sales-table-booking-pos-dialog
   :menu: (POS interface) ‣ Bookings ‣ New booking
   :shows: The "New booking" dialog: the guest fields with "Find customer", the party size with the quick-size buttons, the date with the day arrows, the experience selector, the free times grouped by period with one time selected, the proposed table, the occasion, the "In person"/"Phone" switch, the notes and the "Book" button.
   :highlight: The available times and the proposed table (red frame).
   :data: Party of 4, tomorrow, Dinner period; 19:30 selected, table 3 proposed.
   :module: pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width, crop to the dialog.

#. :guilabel:`Restaurant`: shown when the point of sale handles several restaurants.
#. :guilabel:`Guest`: click :guilabel:`Find customer` to choose an existing customer, or type the
   :guilabel:`Name`, :guilabel:`Phone` and :guilabel:`Email`. When no customer matches the email or
   the phone, eYssen creates one from these details.
#. :guilabel:`Party size`: use the :icon:`fa-minus` and :icon:`fa-plus` buttons, type the number,
   or click a quick size. A hint tells when the party is outside the online limits or is a large
   party; the staff can still book it.
#. :guilabel:`Date`: the day arrows, the date field or :guilabel:`Today`. Below the date, the
   dialog shows how long the table is held for this party.
#. :guilabel:`Experience`: shown when the restaurant has experiences; :guilabel:`None (regular
   table)` by default.
#. :guilabel:`Time`: the free start times, grouped by opening period. Hover a time to see the
   proposed tables. :guilabel:`No service period on this day.` means the restaurant is closed.
   When the day is full for this party size, click :guilabel:`Show full times`: the full times are
   shown with their reason (see :ref:`pos/table-booking/availability`). Selecting a full time
   shows a checkbox to book it anyway as an overbooking.
#. :guilabel:`Tables`: the proposed tables, or :guilabel:`Assigned automatically on save.` Click
   :guilabel:`Choose tables` to pick the tables yourself (tables marked :icon:`fa-ban` are not
   bookable online) and, if needed, tick :guilabel:`Allow overbooking if these tables are taken`.
   :guilabel:`Automatic` goes back to the automatic choice.
#. :guilabel:`Occasion`: :guilabel:`Birthday`, :guilabel:`Anniversary`, :guilabel:`Date Night`,
   :guilabel:`Business`, :guilabel:`Celebration` or :guilabel:`Other`.
#. :guilabel:`Booked by`: :guilabel:`In person` or :guilabel:`Phone`; it sets the source of the
   booking.
#. :guilabel:`Guest note` (the request of the guest) and :guilabel:`Internal note` (for the team
   only).
#. Click :guilabel:`Book` (or :guilabel:`Save` when editing).

If a deposit or a prepaid experience applies, the dialog shows the amount: the booking stays a
request until it is paid or confirmed. If the time cannot be booked, the dialog shows the reason,
the :guilabel:`Nearest free times` of that day to pick from, and, when the restaurant has a
waitlist, :guilabel:`Add to the waitlist`.

Changing the party size, the time or the experience recalculates the turn time; the tables are
assigned again unless they were chosen by hand.

.. _pos/table-booking/floor:

Bookings on the floor plan
==========================

On the :ref:`floor plan <pos/restaurant/floors>`, a table shows a badge:

- a green badge with the guest name while a booked party is seated at it;
- otherwise, the next booking of the next 12 hours, with its time, the guest name and the party
  size. The badge turns orange when the booking starts within an hour, and blue when the guests
  have arrived.

When a table without an order is clicked and a booking starts on it before a new party would
normally leave, the :guilabel:`Table booked soon` dialog shows the booking and how long the table
is still free:

- :guilabel:`Seat the booking`: these are the booked guests; the booking is seated and its order
  opened;
- :guilabel:`Open for walk-in anyway`: opens the table for other guests;
- :guilabel:`Discard`: does nothing.

.. screenshot:: sales-table-booking-floor-badges
   :menu: (POS interface) ‣ Floor plan
   :shows: The POS floor plan with booking badges at the bottom of the tables: a green badge with a guest name on a seated table, an orange "19:30 · Kovács · 4" badge on a table booked soon, and a light badge on a table booked later.
   :data: Floor "Main Room" with six tables; one seated booking, two upcoming bookings.
   :module: pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width.
