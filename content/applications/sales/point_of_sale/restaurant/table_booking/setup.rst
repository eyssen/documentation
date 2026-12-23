=====================
Set up the restaurant
=====================

A restaurant holds everything that decides when and how its tables can be booked. Go to
:menuselection:`Point of Sale --> Table Booking --> Configuration --> Restaurants` and click
:guilabel:`New`, or open an existing restaurant. This menu requires the :guilabel:`Manager` level
of the :ref:`table booking access rights <pos/table-booking/access-rights>`.

.. screenshot:: sales-table-booking-restaurant-form
   :menu: Point of Sale ‣ Table Booking ‣ Configuration ‣ Restaurants ‣ (a restaurant)
   :shows: A restaurant form with its name, the time zone, the location, the "Points of Sale" and "Floors" tags, the "Visibility" field, the "Upcoming" smart button, and the "Opening Periods" tab open with a "Lunch" and a "Dinner" period for several weekdays and one special day below.
   :highlight: The "Points of Sale" and "Floors" fields (red frame).
   :data: Restaurant "Bistro Main Room", time zone Europe/Budapest, floors "Main Room" and "Terrace", POS "Bistro"; Lunch 12:00-15:00 and Dinner 18:00-22:30 from Tuesday to Sunday; special day "Christmas", Closed.
   :module: pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width.

General information
===================

- :guilabel:`Restaurant`: the name shown to the staff and to the guests, for example *Main dining
  room*.
- :guilabel:`Time Zone`: required. The opening periods, the special days and the times shown in the
  POS are in this time zone.
- :guilabel:`Location`: the address or the place shown to the guests.
- :guilabel:`Company`: in a multi-company database.
- :guilabel:`Points of Sale`: the restaurant-mode points of sale that handle the bookings of this
  restaurant and receive their changes at once. It is the same link as the :guilabel:`Restaurants`
  field of the :ref:`point of sale settings <pos/table-booking/enable>`.
- :guilabel:`Floors`: the floors whose tables can be booked (see :doc:`tables`).
- :guilabel:`Visibility`: :guilabel:`Public`, :guilabel:`Unlisted` or :guilabel:`Private`; it
  decides whether the restaurant is offered on the online booking pages, see
  :doc:`/applications/websites/website/table_booking`.

The :guilabel:`Upcoming` smart button counts the bookings that are requested or confirmed and not
over yet; click it to open them.

.. _pos/table-booking/periods:

Opening periods and special days
================================

The :guilabel:`Opening Periods` tab sets when the restaurant takes bookings. Add one line per
weekday and service period:

- :guilabel:`Weekday`;
- :guilabel:`Service Period`: the name shown to the staff and the guests, for example *Lunch* or
  *Dinner*;
- :guilabel:`Start Time` and :guilabel:`End Time`: local times. A booking must start and end
  within the period: the last bookable start time is the end of the period minus the turn time of
  the party;
- :guilabel:`Max Covers`: the maximum number of guests whose booking starts in this period on one
  day. `0` means no limit.

Under :guilabel:`Special Days`, add the dates that differ from the usual week:

- :guilabel:`From` and :guilabel:`To`: the first and the last day (inclusive). Leave :guilabel:`To`
  empty for a single day.
- :guilabel:`Kind`:

  - :guilabel:`Closed`: no booking is possible on these dates;
  - :guilabel:`Special Hours`: the :guilabel:`Opens` and :guilabel:`Closes` times replace the
    opening periods of these dates, with their own :guilabel:`Max Covers` limit (`0` means no
    limit).
- :guilabel:`Reason`: shown to the staff, and to the guests when the date is closed, for example
  *Holiday* or *Private event*.

In the POS, a closed day is announced on the booking screen with its reason.

.. _pos/table-booking/rules:

Booking rules
=============

The :guilabel:`Rules` tab holds the limits of the restaurant. Most limits apply to the bookings made
by the guests (online, Google, AI phone host). The staff, in the POS and in the backend, is only
bound by the opening periods, the free tables and the capacity limits, and can overbook on purpose
(see :ref:`pos/table-booking/overbooking`).

Party Size
----------

- :guilabel:`Min Guests Online`: the smallest party that can book online.
- :guilabel:`Max Guests Online`: the largest party that can book online. `0` means that only the
  tables and combinations limit the party size.
- :guilabel:`Large Party From`: parties of this size or larger follow the :guilabel:`Large Party
  Rule`. `0` means no large party rule.
- :guilabel:`Large Party Rule`:

  - :guilabel:`Request needing approval`: the guest can book, but the booking stays a request until
    the staff confirms it;
  - :guilabel:`Show "contact us"`: the guest cannot book online and is asked to contact the
    restaurant.

Capacity
--------

- :guilabel:`Pacing (covers per slot)`: the maximum number of guests whose booking may start within
  one :guilabel:`Slot Increment (min)`, so that the kitchen is not flooded. `0` means no limit.
- :guilabel:`Max Guests at Once`: the maximum number of booked guests in the restaurant at the same
  time. `0` means no limit.
- :guilabel:`Slot Increment (min)`: the grid of the start times offered, for example every 15 or 30
  minutes.
- :guilabel:`Table Reset (min)`: the time a table stays blocked after each booking to clear and lay
  it again.

Booking Window
--------------

- :guilabel:`Min Notice Hours`: how many hours in advance a guest must book online.
- :guilabel:`Max Days Ahead`: how far in advance a guest can book online.
- :guilabel:`Cancel Notice Hours`: a guest can cancel the booking online until this many hours
  before it starts. Later, the guest has to contact the restaurant.
- :guilabel:`Max Future Bookings Per Person`: the number of upcoming bookings one guest may hold.
  `0` means no limit. This limit also applies to the bookings entered by the staff.

Service
-------

- :guilabel:`Hold Late Guests (min)`: an expected booking is marked as a no-show this many minutes
  after its start, and its tables are released. A scheduled action checks it every five minutes and
  writes a note on the booking. `0` switches it off.
- :guilabel:`Require Approval`: every new booking stays a request until the staff confirms it.
- :guilabel:`Unconfirmed Expiry (hours)`: requests that are still not confirmed after this many
  hours are cancelled automatically. `0` means that they never expire.
- :guilabel:`Waitlist Enabled`: when a time is full, the party can join the waitlist of that day.
  When a table is freed (a cancellation, a no-show, a party that leaves early), eYssen offers it to
  the waiting parties of the same day that fit, in the order they joined: at most
  :guilabel:`Waitlist Notify Batch` parties at a time, who have :guilabel:`Waitlist Hold Minutes` to
  take the offer.

Turn Times
----------

The turn time is how long a party holds its table. Set the :guilabel:`Default Turn Time (min)`
(between 1 and 1440 minutes), then add rules for the party sizes that stay longer or shorter:

- :guilabel:`From Guests` and :guilabel:`To Guests`: the party sizes of the rule (`0` in
  :guilabel:`To Guests` means no upper limit);
- :guilabel:`Duration (min)`.

A party without a matching rule uses the default turn time. An :doc:`experience
<deposits_experiences>` can have its own duration.

.. example::
   With a default turn time of 90 minutes and a rule *From Guests 5, To Guests 0, Duration 150*, a
   party of 4 holds its table for 90 minutes and a party of 8 for 150 minutes.

Other tabs
==========

- :guilabel:`Tables`: the bookable tables and the table combinations, see :doc:`tables`.
- :guilabel:`Deposit` and :guilabel:`Experiences`: see :doc:`deposits_experiences`.
- :guilabel:`Booking Form`: the questions asked to the guests when they book online. The answers are
  stored on the booking, in its :guilabel:`Answers` tab.
- :guilabel:`Policy`: the :guilabel:`Booking Policy` shown to the guests before they confirm, for
  example the cancellation, deposit and dress code terms.
- :guilabel:`Notifications`: the emails sent to the guest (:guilabel:`Email on Request`,
  :guilabel:`Email on Confirm`, :guilabel:`Email on Reject`, :guilabel:`Email on Cancel` and, with
  the waitlist, :guilabel:`Email on Waitlist Offer`), the reminders (:guilabel:`Email on Reminder`
  and the lead times in :guilabel:`Event Reminders`), and an :guilabel:`Additional email message`
  appended to the emails. An empty template field uses the built-in template. Walk-in parties
  receive no email.
- :guilabel:`Sharing`: managers only. Click :guilabel:`Generate share link` to get a
  :guilabel:`Share URL` to the restaurant's booking page; :guilabel:`Regenerate` invalidates the
  previous link.

.. seealso::
   - :doc:`/applications/productivity/appointments`
   - :doc:`/applications/productivity/appointments/guest_messages`
