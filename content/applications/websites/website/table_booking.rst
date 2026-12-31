====================
Online table booking
====================

Restaurants that take reservations in the **Point of Sale** can also take them online. Each
restaurant gets its own public booking page, which can be published on your website, added to any
page with the :guilabel:`Table Booking` building block, embedded in another website with a short
piece of code, and linked from Google.

To take bookings online, go to :menuselection:`Point of Sale --> Configuration --> Settings`, enable
:guilabel:`Table Booking on the Website` in the :guilabel:`Restaurant Mode` section, and
:guilabel:`Save`. The setting is displayed when :guilabel:`Table Booking` is enabled.

This page describes the guest-facing side. The restaurant itself — opening periods, tables and
combinations, turn times, party size rules, deposits, experiences, the booking policy, and the
handling of the reservations — is configured in the Point of Sale: see
:doc:`/applications/sales/point_of_sale/restaurant/table_booking`. For the Google integrations,
see :doc:`/applications/websites/google/table_booking`.

.. note::
   The online booking settings are only visible to users with the :guilabel:`Manager` access right
   of :guilabel:`Table Booking`. Every online booking goes through the same availability and
   validation rules as a booking taken by the staff: guests can only pick a time that is actually
   offered for their party size.

.. _website/table-booking/publish:

Publishing a restaurant online
==============================

Go to :menuselection:`Point of Sale --> Table Booking --> Configuration --> Restaurants`, open the
restaurant, and go to the :guilabel:`Online Booking` tab.

- :guilabel:`Online Booking Published`: guests can book this restaurant on the website, through the
  building block and through the embedded widget.
- :guilabel:`Booking Page`: the address of the restaurant's public booking page, with a button to
  copy it. The address contains a hard-to-guess identifier of the restaurant, for example
  `https://www.example.com/table-booking/my-bistro-x7Kq2...`.
- :guilabel:`Phone Required Online`: guests must enter a phone number when booking online.
- :guilabel:`Generate a new link`: replaces the identifier in the address. The current booking page
  link, the links published on Google, and every embedded widget stop working, so use it only if
  the link must be withdrawn (eYssen asks for confirmation).

.. screenshot:: website-table-booking-online-tab
   :menu: Point of Sale ‣ Table Booking ‣ Configuration ‣ Restaurants ‣ (restaurant) ‣ Online Booking
   :shows: The restaurant form on the Online Booking tab: the Booking Page group with "Online Booking Published" switched on, the copyable Booking Page address, "Phone Required Online" and the "Generate a new link" button; the Widget on Other Websites group with one allowed site; the Widget Code group with the two copyable script snippets; and the "Published / Booking Page" smart button at the top.
   :highlight: The "Online Booking Published" switch and the Booking Page address (red frame).
   :data: Restaurant "Bistro Central", allowed site https://www.bistro-central.com.
   :module: website_pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width.

The :guilabel:`Booking Page` smart button at the top of the form shows whether the page is
:guilabel:`Published` or :guilabel:`Not Published`, and opens it in a new tab. While the online
booking is not published, table booking managers can still open the page as a preview (a warning
says that the restaurant is not published); other visitors get a *page not found* error.

The restaurant's :guilabel:`Visibility` still applies:

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - Visibility
     - Online booking
   * - :guilabel:`Public`
     - The booking page is listed in the website's sitemap and can be indexed by search engines.
   * - :guilabel:`Unlisted`
     - The booking page works for anyone who has the link, but it is not in the sitemap and asks
       search engines not to index it.
   * - :guilabel:`Private`
     - The restaurant is never bookable online, even if :guilabel:`Online Booking Published` is
       on, and it is not offered in the building block.

.. _website/table-booking/page:

The booking page
================

The booking page shows the restaurant name, its location and its description, followed by the
booking form. The guest goes through the following steps:

#. **Number of guests**. Parties are limited by the restaurant's party size rules. For a party at
   or above the large party size, the form either explains that the booking is a request that the
   restaurant confirms by email, or asks the guest to contact the restaurant directly and shows the
   phone number and email address of the company.
#. **Experience** (when the restaurant offers experiences): :guilabel:`Table only` or one of the
   experiences, with its description, picture, price per guest, and a :guilabel:`Prepaid` mark if
   it must be paid in advance. An experience that needs a larger party asks the guest to change the
   number of guests.
#. **Date**. The days of the booking window are shown as buttons; days on which no table is free
   for the party are marked as fully booked. Guests can book up to the restaurant's maximum number of
   days ahead, and never more than 90 days ahead.
#. **Time**. The free times of the selected day, in the restaurant's local time (the form says so,
   with the time zone). If the wanted time is no longer available, the form proposes the nearest
   available times of the same day. When the restaurant has a waitlist, full times can be offered
   as :guilabel:`Fully booked at your time? Join the waitlist`.
#. **Your details**: :guilabel:`Name`, :guilabel:`Email`, :guilabel:`Phone` (required when
   :guilabel:`Phone Required Online` is on), :guilabel:`Occasion`, :guilabel:`Message to the
   restaurant`, and the questions configured on the restaurant's booking form. A file question
   accepts files up to 5 MB.
#. **Booking policy**: when the restaurant has a booking policy, it is shown and the guest must tick
   :guilabel:`I have read and accept the booking policy.` before booking.

The summary of the choice (date, time, number of guests, experience) is shown above the submit
button. The button reads :guilabel:`Book now`, :guilabel:`Continue to payment` when a deposit or a
prepayment is due, or :guilabel:`Join the waitlist`.

.. screenshot:: website-table-booking-page
   :menu: (website) ‣ /table-booking/(restaurant)
   :shows: The public booking page of a restaurant: the restaurant name and location, the number of guests selector, the experience choice, the row of date buttons with one fully booked day, the time buttons of the selected day with the local time zone note, and the "Your details" section with the summary and the "Book now" button.
   :highlight: The date buttons and the time buttons (red frame).
   :data: Restaurant "Bistro Central", 4 guests, experience "Table only", a Saturday selected with five free times.
   :module: website_pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width.

After booking, the confirmation tells the guest one of the following:

- :guilabel:`Your table is booked!` — the booking is confirmed, and the details are sent by email;
- :guilabel:`Your booking request has been received.` — the booking needs the restaurant's approval
  (large party), which is sent by email;
- :guilabel:`You are on the waitlist.` — the guest receives an email if a table becomes free;
- :guilabel:`Almost done: please pay to confirm your booking.` — see
  :ref:`website/table-booking/deposit`.

The confirmation contains a :guilabel:`View or manage your booking` button that opens the guest's
own booking page (see :ref:`website/table-booking/manage`).

.. _website/table-booking/preselection:

Preselecting the party, date and time
-------------------------------------

The booking page accepts parameters in its address, so a link can open the form with values already
chosen, for example from a newsletter or a campaign:

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Parameter
     - Effect
   * - `guests`
     - Number of guests, for example `guests=4`.
   * - `date`
     - Date in the `YYYY-MM-DD` format, for example `date=2026-12-24`. Ignored if it is outside the
       booking window.
   * - `time`
     - Time in the `HH:MM` format (restaurant local time), for example `time=19:30`. If that time is
       not available, the nearest available times are proposed.
   * - `source`
     - `google` records the booking with the :guilabel:`Google` source; any other value records it
       as :guilabel:`Website`.

Example: `https://www.example.com/table-booking/my-bistro-x7Kq2...?guests=4&date=2026-12-24&time=19:30`

The :guilabel:`Source` of each booking is visible on the reservation in the back end:
:guilabel:`Website` for the booking page and the building block, :guilabel:`Website Widget` for the
widget on another website, and :guilabel:`Google` for bookings coming from Google.

.. _website/table-booking/deposit:

Deposits and prepayment
-----------------------

When the restaurant asks for a deposit (per guest or a fixed amount, optionally only from a given
party size), or when the chosen experience is prepaid, the form shows the amount before booking —
*A deposit of … is required to confirm the booking.* or *Prepayment of … is required to confirm the
booking.* — and the submit button becomes :guilabel:`Continue to payment`.

The booking is created first, then the guest is taken to the payment page, which shows the date,
the number of guests and the experience together with the amount and the available payment methods
(see :ref:`website/appointments/payment`). Until the payment is received, the guest's booking page
says *Your booking will be confirmed once the payment is received.* and offers a :guilabel:`Pay now`
button. A guest who joins the waitlist pays nothing at that point.

.. _website/table-booking/manage:

Viewing, cancelling, and rescheduling a booking
-----------------------------------------------

The guest's own booking page (the link of the confirmation and of the emails) shows the general
booking details of the :doc:`online appointments <appointments>` page, and for a table booking also
the number of :guilabel:`Guests`, the :guilabel:`Experience`, the :guilabel:`Occasion`, the guest's
message, and the :guilabel:`Deposit` with its status (:guilabel:`Paid`, :guilabel:`Refunded` or
:guilabel:`To pay`). Table names and staff details are never shown to the guest. A waitlisted
booking shows whether the guest is still waiting or whether a table has been offered.

From that page, the guest can:

- **add the booking to a calendar**: the calendar file contains the restaurant, the date and time,
  the number of guests and the experience, but no link to the booking;
- **reschedule** it: this reopens the restaurant's booking page with the same number of guests and
  experience; the guest picks another date and time and clicks :guilabel:`Move my booking`;
- **cancel** it.

Rescheduling and cancelling online are only possible until the restaurant's cancellation notice
before the booking starts, while the booking is still requested or confirmed, is not on the
waitlist, and the guest has not arrived yet. After that, the page says *This booking can no longer
be changed online.* and the guest has to contact the restaurant.

.. screenshot:: website-table-booking-manage
   :menu: (booking link from the confirmation email)
   :shows: The guest's booking page of a table booking with the table booking details (guests, experience, occasion, message, deposit with the "Paid" badge) and the add-to-calendar, reschedule and cancel actions.
   :highlight: The table booking details list (red frame).
   :data: Booking of 4 guests at "Bistro Central", experience "Tasting menu", deposit EUR 40 paid.
   :module: website_pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width.

.. _website/table-booking/snippet:

The Table Booking building block
================================

To put the booking form on any page of your website, open the website editor, and drag and drop the
:guilabel:`Table Booking` building block (in the :guilabel:`Contact & Forms` category) onto the
page. Then click the block and set its options:

- :guilabel:`Restaurant`: the restaurant whose form is shown. The list contains the restaurants that
  are not private; those whose online booking is not published yet are marked *(not published)*.
  The first restaurant is selected when the block is dropped.
- :guilabel:`Layout`: :guilabel:`Inline form` shows the booking form directly in the page;
  :guilabel:`Button with pop-up` shows a :guilabel:`Book a table` button that opens the form in a
  pop-up window.
- :guilabel:`Show experiences`: offers the restaurant's experiences in the form.

In the editor, the block shows a placeholder with the name of the restaurant; the form itself is
only displayed on the published page. The title and the text above the form can be edited like any
other text.

.. screenshot:: website-table-booking-snippet-options
   :menu: Website ‣ (Edit) ‣ (Table Booking block)
   :shows: The website editor with the Table Booking block selected on a page, its placeholder ("Table booking form" with the restaurant name), and the block options panel with the Restaurant, Layout and Show experiences options.
   :highlight: The Restaurant, Layout and Show experiences options (red frame).
   :data: Restaurant "Bistro Central" selected, layout "Inline form".
   :module: website_pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width.

.. important::
   Visitors only see a working form once the restaurant's :guilabel:`Online Booking Published`
   option is on and its visibility is :guilabel:`Public` or :guilabel:`Unlisted`.

.. _website/table-booking/widget:

The booking widget on other websites
====================================

The booking form can also be shown on a website that is not built with eYssen, for example the
restaurant's own site. The form runs in a frame served by your eYssen website, so the bookings,
availability and payments stay in eYssen.

#. On the restaurant's :guilabel:`Online Booking` tab, list the websites that may show the widget in
   the :guilabel:`Widget on Other Websites` field, one per line, with the scheme and the host only:
   for example `https://www.bistro-central.com`. A wildcard is accepted for subdomains
   (`https://*.bistro-central.com`), and so is a port. Paths are refused.
#. Once a website is listed, the :guilabel:`Widget Code` group appears with two pieces of code to
   copy:

   - :guilabel:`Widget Code`: the booking form in the page;
   - :guilabel:`Button Widget Code`: a floating :guilabel:`Book a table` button that opens the
     booking form in a pop-up window.

#. Paste the code into the HTML of the other website, where the form should appear.

The code is a single script tag, for example:

.. code-block:: html

   <script src="https://www.example.com/table-booking/widget.js"
           data-restaurant="my-bistro-x7Kq2..." data-mode="inline" async></script>

Optional attributes can be added to the tag:

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Attribute
     - Effect
   * - `data-mode`
     - `inline` (the form in the page, default) or `button` (a button that opens the form in a
       pop-up window).
   * - `data-lang`
     - Language of the form, among the languages of the website, for example `en` or `hu`.
   * - `data-label`, `data-color`
     - Text and colour (for example `#1a73e8`) of the button.
   * - `data-button="inline"`
     - Places the button where the code is, instead of floating at the bottom of the page.
   * - `data-guests`, `data-date`, `data-time`
     - Preselection, as for the :ref:`booking page <website/table-booking/preselection>`.
   * - `data-target`
     - CSS selector of the element that receives the form, for example `#booking`.

The frame adjusts its height to the form automatically. When a deposit or a prepayment is due, the
payment page opens in a new browser tab.

.. screenshot:: website-table-booking-widget-external
   :menu: (external website)
   :shows: A restaurant's own website (not Odoo) with the booking widget embedded inline in its "Reservations" section, showing the number of guests, the date buttons and the time buttons.
   :highlight: The embedded booking form (red frame).
   :data: External site https://www.bistro-central.com, restaurant "Bistro Central".
   :module: website_pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width.

.. important::
   - The widget is refused on any website that is not listed in :guilabel:`Widget on Other
     Websites`: browsers do not display the frame there. If the list is empty, the widget cannot be
     embedded anywhere.
   - The widget only works while the restaurant's online booking is published (there is no preview
     in the widget).
   - :guilabel:`Generate a new link` changes the identifier in the code: replace the code on the
     other websites afterwards.

.. _website/table-booking/tracking:

Tracking bookings
-----------------

When a booking is completed (not for a waitlist entry or a rescheduling), the form sends an
`appointment_booked` event with the restaurant, the language, the status (*confirmed* or
*requested*), the number of guests, and the deposit amount and currency. It contains no personal
data. On your eYssen website, the event goes to the website's tracking (see
:ref:`website/appointments/tracking`). In the widget, the event is fired on the other website
instead, so that its own analytics and its own cookie consent apply; the page also receives a
`table_booking:booked` browser event that its developers can use.

.. _website/table-booking/structured-data:

Search engines and structured data
==================================

The booking page of a published restaurant contains structured data (schema.org) describing a
*Restaurant* that accepts reservations, with a *ReserveAction* pointing to the booking page. The
data is built only from what exists in the database — the restaurant name and description, the
company phone, email, address and logo, and the opening periods of the restaurant — and missing
values are left out rather than invented. To get complete data, fill in the address and contact
details of the company.

Pages of an :guilabel:`Unlisted` restaurant, preview pages, rescheduling pages and the widget pages
ask search engines not to index them. Only the pages of :guilabel:`Public` restaurants are listed
in the sitemap.

.. _website/table-booking/protection:

Protection against abuse
========================

The public booking form is protected in several ways: a hidden field that only robots fill in, a
limit of 5 successful bookings per hour in the same browser session, and a limit of 10 successful
bookings per hour from the same network address (the address itself is not stored, only a keyed
fingerprint). Above the limit, the form answers *Too many booking attempts. Please try
again later.* A double click or a resent form does not create a second booking.

.. seealso::
   - :doc:`/applications/sales/point_of_sale/restaurant/table_booking`
   - :doc:`/applications/websites/google/table_booking`
   - :doc:`/applications/productivity/appointments/guest_messages`
   - :doc:`appointments`
