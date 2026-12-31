============================
Table reservations on Google
============================

Restaurants that take :doc:`online table bookings </applications/websites/website/table_booking>`
can be linked from Google Search and Google Maps. Three levels of integration are available; they
differ in what Google shows and, above all, in what Google requires from you:

.. list-table::
   :header-rows: 1
   :widths: 25 35 40

   * - Integration
     - What Google shows
     - What you need
   * - :guilabel:`Business Profile reservation link`
     - A *Reserve a table* link on the restaurant's Business Profile, which opens the restaurant's
       booking page on your website.
     - A verified Business Profile, a Google connection, and access to the Business Profile APIs
       granted by Google.
   * - :guilabel:`Actions Center: Reservations Business Link`
     - A reservation link to the booking page, sent through the feeds of an Actions Center partner.
     - Acceptance as an Actions Center partner by Google, and the feeds.
   * - :guilabel:`Actions Center: Reservations End-to-End`
     - Booking directly on Google (Search and Maps): the guest chooses the party size and the time
       on Google, and the booking is created in eYssen.
     - Acceptance as an Actions Center partner by Google, the feeds, the booking server, the
       real-time updates, and Google's review of the integration in a sandbox before production.

To use them, go to :menuselection:`Point of Sale --> Configuration --> Settings`, enable
:guilabel:`Table Booking from Google` in the :guilabel:`Restaurant Mode` section, and :guilabel:`Save`. The
setting is displayed when :guilabel:`Table Booking on the Website` is enabled.

.. important::
   - Google decides who may use the Actions Center integrations. eYssen provides the feeds, the
     booking server and the real-time updates, but you (or your service provider) must apply to
     Google, complete the setup in the Actions Center, and pass Google's review. The simplest
     option, available to any restaurant with a verified Business Profile, is the
     :ref:`reservation link <google/table-booking/link>`.
   - Payments on Google are not supported: party sizes that need a deposit, and prepaid
     experiences, are never offered on Google. Experiences are not offered on Google at all.

.. _google/table-booking/integration:

Creating the integration
========================

Go to :menuselection:`Point of Sale --> Table Booking --> Configuration --> Google` (also available
as :menuselection:`Google --> Configuration --> Table Reservations`) and create a Google
integration. These menus are available to users with the :guilabel:`Manager` access right of
:guilabel:`Table Booking`.

- :guilabel:`Name`: for example *Google Reservations*.
- :guilabel:`Integration`: one of the three levels above.
- :guilabel:`Environment` (End-to-End only): :guilabel:`Sandbox` or :guilabel:`Production`. It
  selects the Google endpoint of the real-time updates. The feeds and the booking server credentials
  are set separately for each environment in the Actions Center.
- :guilabel:`Google Connection`: the :doc:`connection <connection>` of a Google account that owns
  or manages the Business Profiles of the restaurants. Only administrators see and set this field.
- :guilabel:`Actions Center Partner ID` (Actions Center integrations): the numeric partner ID shown
  in the Actions Center.

Then link the restaurants to the integration: open each restaurant in
:menuselection:`Point of Sale --> Table Booking --> Configuration --> Restaurants`, go to its
:guilabel:`Google` tab, and select the integration in the :guilabel:`Google Integration` field.
The :guilabel:`Restaurants` tab of the integration then lists the linked restaurants with their
merchant ID, their feed switch and the state of their reservation link.

.. screenshot:: google-table-booking-integration-form
   :menu: Point of Sale ‣ Table Booking ‣ Configuration ‣ Google ‣ (integration)
   :shows: A Google integration form with the Integration radio buttons (End-to-End selected), the Environment radio buttons, the Google Connection and Actions Center Partner ID fields, the header buttons Check Restaurant Data, Generate Feeds and Upload Feeds, the Restaurants and Request Log smart buttons, and the Restaurants tab listing two restaurants with their Google merchant ID and the Include in Google Feeds switch.
   :highlight: The Integration field and the header buttons (red frame).
   :data: Integration "Google Reservations", environment Sandbox, two restaurants "Bistro Central" and "Bistro Harbour".
   :module: website_google_pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width.

.. _google/table-booking/link:

Business Profile reservation link
=================================

With this integration, eYssen publishes a *Reserve a table* link on the Google Business Profile of
each restaurant. The link opens the restaurant's booking page on your website, and the bookings
made there are recorded with the :guilabel:`Google` source.

Prerequisites
-------------

Outside eYssen, the restaurant (or its agency) must:

#. Request access to the Business Profile APIs for the Google Cloud project of the OAuth client
   used by the connection, with Google's *Business Profile API access* form. Until Google approves
   the request, these APIs have a quota of zero requests, and eYssen shows a message about the
   quota.
#. Enable the *My Business Account Management API*, *My Business Business Information API* and
   *My Business Place Actions API* in that Google Cloud project.
#. Make sure that the Business Profile of the restaurant is verified, and that the Google account of
   the connection is an owner or a manager of it.

In eYssen, the restaurant's online booking must be published, with the visibility
:guilabel:`Public` or :guilabel:`Unlisted`, because Google links to its booking page.

Publishing the link
-------------------

#. Create an integration with the :guilabel:`Business Profile reservation link` level and select
   its :guilabel:`Google Connection`.
#. On the restaurant's :guilabel:`Google` tab, select the integration.
#. In the :guilabel:`Business Profile Reservation Link` group, click :guilabel:`Select` next to
   :guilabel:`Business Profile`. The locations managed by the connected Google account are listed
   with their address and account: click :guilabel:`Select` on the restaurant's location.
#. Leave :guilabel:`Preferred Link` enabled to ask Google to show this link first among the
   reservation links of the location.
#. Click :guilabel:`Publish Link`.

.. screenshot:: google-table-booking-restaurant-tab
   :menu: Point of Sale ‣ Table Booking ‣ Configuration ‣ Restaurants ‣ (restaurant) ‣ Google
   :shows: The Google tab of a restaurant: the Integration group with the Google Integration, Google Merchant ID (with Suggest), Include in Google Feeds and Service Name on Google fields; the Business Profile Reservation Link group with the selected Business Profile, Preferred Link, the Reservation Link badge "Published", the Published Link, the Last Synchronisation date, and the Update Link and Remove Link buttons.
   :highlight: The Business Profile Reservation Link group (red frame).
   :data: Restaurant "Bistro Central", Business Profile "Bistro Central - Budapest", link published.
   :module: website_google_pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width.

The group shows the :guilabel:`Reservation Link` state (:guilabel:`Not published`,
:guilabel:`Published` or :guilabel:`Error`), the :guilabel:`Published Link`, the
:guilabel:`Last Synchronisation` and, after a failure, the :guilabel:`Last Error`. eYssen explains
the most common errors in plain words: an API that is not enabled, the quota of an API access that
is not approved yet, an account that may not manage the profile, an expired authorisation (connect
the connection again), or a link that was removed on Google.

- :guilabel:`Update Link` sends the current address of the booking page again. If the booking page
  link changes (with :guilabel:`Generate a new link`), the tab warns that *The booking page link
  changed: update the link on Google.*
- :guilabel:`Remove Link` deletes the link from the Business Profile (eYssen asks for confirmation).
  To move the restaurant to another Business Profile, remove the link first.

The reservation link group is available on every restaurant linked to an integration that has a
:guilabel:`Google Connection`, whatever its level.

.. _google/table-booking/actions-center:

Actions Center integrations
===========================

The *Reservations Business Link* and *Reservations End-to-End* integrations are for a platform that
is, or becomes, a partner of Google's Actions Center. To start:

#. Fill in Google's interest form for reservations, appointments and online booking. Google decides
   on the eligibility; for example, the restaurants must have a physical location that Google can
   match on Maps.
#. In the Actions Center, complete the setup tasks and register the SFTP dropbox credentials (a
   public SSH key, or a password if Google offers one).
#. In eYssen, create the integration with the matching level and fill in the
   :guilabel:`Actions Center Partner ID`.

Restaurants in the feeds
------------------------

On the :guilabel:`Google` tab of each restaurant:

- :guilabel:`Google Merchant ID`: the identifier of the restaurant in the feeds. Click
  :guilabel:`Suggest` to fill in a stable value derived from the database and the restaurant (the
  :guilabel:`Suggest Missing Merchant IDs` button of the integration does it for all of them).
  Letters, digits, `.`, `_`, `~` and `-` are allowed.
- :guilabel:`Include in Google Feeds`: lists the restaurant in the feeds.
- :guilabel:`Service Name on Google` (End-to-End): the name of the reservation service shown by
  Google; *Table reservation* when empty.

.. warning::
   Never change the :guilabel:`Google Merchant ID` of a restaurant once Google knows it.

Click :guilabel:`Check Restaurant Data` on the integration to list what is missing for each
restaurant: the merchant ID, the street, city, ZIP code and country of the company address, a
published booking page (Business Link), or a bookable table (End-to-End). The feeds also contain the
company phone and website, its geolocation when it is set, and the restaurant's booking policy as
terms.

Feeds
-----

eYssen writes the feeds that Google expects, as JSON files, and uploads them to the SFTP dropbox of
the Actions Center:

- the **merchants** feed: one entry per restaurant, with its address and contact details; with the
  Business Link integration, it contains the link to the booking page;
- with the End-to-End integration, the **services** feed (one table reservation service per
  restaurant, with the minimum notice and the cancellation notice of the restaurant) and the
  **availability** feed (one entry per start time and party size, with the turn time of the party
  size, and whether the booking is confirmed immediately or needs the restaurant's confirmation).

The :guilabel:`Feeds` tab of the integration has the following settings:

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Field
     - Description
   * - :guilabel:`Availability Horizon (days)`
     - End-to-End. Days of availability in the feed, between 1 and 90; 30 by default, as Google
       asks for at least 30 days (90 after agreement with Google). The restaurant's own booking
       window still applies.
   * - :guilabel:`Largest Party on Google`
     - End-to-End. `0` means the restaurant's online maximum, or its largest table or combination.
   * - :guilabel:`Compress Feeds (gzip)`
     - Compresses the files. On by default.
   * - :guilabel:`Slots per Availability File`
     - End-to-End. Above this number of slots (at least 1000), the availability feed is split into
       several files.
   * - :guilabel:`Generate Feeds Automatically`, :guilabel:`Every (hours)`
     - Generates the feeds on a schedule (24 hours by default, at most once per hour).
   * - :guilabel:`Upload Generated Feeds`
     - Uploads each automatic generation to the SFTP dropbox.
   * - :guilabel:`Next Generation`, :guilabel:`Last Generation`, :guilabel:`Last Upload`
     - The dates of the schedule.
   * - :guilabel:`SFTP Host`, :guilabel:`SFTP Port`, :guilabel:`SFTP Username`,
       :guilabel:`Remote Folder`
     - The dropbox shown in the Actions Center. An empty folder means the root of the dropbox.
   * - :guilabel:`SFTP Password`, :guilabel:`SFTP Private Key`
     - Administrators only. The private key (unencrypted RSA, ECDSA or Ed25519) whose public key is
       registered in the Actions Center; it is used instead of the password when set.
   * - :guilabel:`SFTP Server Key`
     - The key of the SFTP server, recorded at the first connection and checked at every later
       one. Clear it only if the server key really changed.

Click :guilabel:`Generate Feeds` to create the files now, and :guilabel:`Upload Feeds` to send the
last generation. The :guilabel:`Last Generation` group shows the report (number of merchants,
slots per restaurant, restaurants skipped because of missing data) and the generated files, which
can be downloaded.

Google expects a complete upload every 24 hours: for the End-to-End integration, enable both
:guilabel:`Generate Feeds Automatically` and :guilabel:`Upload Generated Feeds`.

.. note::
   Uploading needs the *paramiko* Python library on the server. Without it, eYssen says so: ask your
   system administrator to install it, or download the generated files and upload them by hand.

.. _google/table-booking/end-to-end:

Bookings on Google (End-to-End)
===============================

With the End-to-End integration, Google calls your database as its *booking server* to check the
availability and to create, change and cancel bookings, and eYssen informs Google of every change in
real time.

Booking server
--------------

On the :guilabel:`Booking Server` tab of the integration:

#. Click :guilabel:`Generate Credentials`. A window shows the :guilabel:`Booking Server URL`
   (`https://<your domain>/google/reserve/<key>`), a username and a password. Copy the password
   immediately: it cannot be shown again (eYssen only keeps a hash of it).
#. In the Actions Center, enter the URL and the credentials on the booking server page, separately
   for Sandbox and Production.
#. Make sure :guilabel:`Booking Server Active` is on. When it is off, Google gets a *service
   unavailable* answer to every request, including the health check.

Generating new credentials stops Google from calling the booking server until the new credentials
are entered in the Actions Center. Google asks to change the password every six months; the
:guilabel:`Password Set On` date shows when it was last generated.

.. important::
   Your database must be reachable over HTTPS with a valid certificate, and the booking server URL
   must lead to this database (when several databases share a server, check the database filter
   with your system administrator).

.. screenshot:: google-table-booking-booking-server
   :menu: Point of Sale ‣ Table Booking ‣ Configuration ‣ Google ‣ (integration) ‣ Booking Server
   :shows: The Booking Server tab of an End-to-End integration: the Booking Server Active switch, the copyable Booking Server URL, the Booking Server Username, the Password Set On date, the Generate Credentials button, and the Confirmation group with "Requests Through Google" and the note about payments and experiences.
   :highlight: The Booking Server URL and the Generate Credentials button (red frame).
   :data: Integration "Google Reservations", credentials generated today.
   :module: website_google_pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width; use a throw-away key in the URL.

What guests can book on Google
------------------------------

Google offers the party sizes from the restaurant's online minimum up to the
:guilabel:`Largest Party on Google`, at the times that the table booking engine offers for that
party size. The bookings made on Google go through the same checks as the online bookings (offered
time, party size rules, tables and capacity), and are recorded with the :guilabel:`Google` source.

- Party sizes that need an online payment (a deposit, or a prepaid experience) are never offered.
  Experiences are not offered either.
- Party sizes that the restaurant must approve (large party rule, or approval required) are not
  offered, unless :guilabel:`Requests Through Google` is enabled on the :guilabel:`Booking Server`
  tab. Then they are offered as requests: the booking is created as requested, and Google is told
  when the restaurant confirms or declines it. Google may have to enable this asynchronous
  confirmation for your partner account: ask your Google contact before switching it on.
- The guest's name, email and phone become the guest details of the booking, and the guest's
  special request becomes the guest's message. A second booking for the same party size, time and
  email is refused.
- From Google, guests can cancel a booking (within the restaurant's cancellation notice), move it to
  another time, or change the party size; the new values are checked again.

On the reservation in the back end, the :guilabel:`Google Booking ID`, the :guilabel:`Google
Integration` and :guilabel:`Marketing Consent (Google)` (the guest agreed on Google to receive
marketing from the restaurant) are shown for bookings made on Google.

Real-time updates
-----------------

Google must know immediately when the availability changes or when the restaurant changes a Google
booking. To enable it:

#. In the Google Cloud project registered in the Actions Center, enable the *Google Maps Booking
   API* and the *Google Maps Booking API (Dev)*, create a service account and a JSON key for it.
#. On the :guilabel:`Real-time Updates` tab of the integration, paste the key into
   :guilabel:`Service Account Key (JSON)` (administrators only), and check that the
   :guilabel:`Actions Center Partner ID` is filled in.
#. Enable :guilabel:`Real-time Updates` and click :guilabel:`Test Service Account`: eYssen asks
   Google for an access token and confirms that the service account works.

From then on, every new, changed or cancelled table booking — whatever the channel — updates the
availability of the restaurant's day on Google (both days when a booking is moved), and changes made
by the restaurant to a Google booking (status, time, duration, party size) are sent to Google. The
updates are sent after the booking is saved and never block it; they appear with the *Google
Reservations* provider in the :doc:`server events </applications/websites/website/tracking/server_events>`,
which retries them automatically when Google cannot be reached.

.. note::
   The real-time updates need the *cryptography* (or *google-auth*) Python library on the server.

Going live
----------

Complete Google's milestones in the Actions Center (feeds ready, booking server ready, booking
notifications ready), then the review in the :guilabel:`Sandbox` environment, and finally the launch
in :guilabel:`Production`: switch the :guilabel:`Environment` of the integration to
:guilabel:`Production` and enter the production booking server credentials in the Actions Center.

.. _google/table-booking/log:

Request log
===========

Every call between eYssen and Google — booking server requests, real-time updates, Business Profile
calls and feed uploads — is logged in :menuselection:`Point of Sale --> Table Booking -->
Configuration --> Google Request Log` (also with the :guilabel:`Request Log` smart button of the
integration), with the type, the direction, the method, the HTTP status, the duration and the
merchant. Use the :guilabel:`Failed` filter and the filters by type to troubleshoot, and open a line
to see the request, the response and the error.

Names, email addresses, phone numbers, addresses, guest messages and languages are removed from the
logged requests, and long bodies are shortened. On the :guilabel:`Request Log` tab of the
integration, :guilabel:`Log Requests` turns the log on or off, and :guilabel:`Keep Log (days)` sets
how long the lines are kept (30 days by default). A daily scheduled action deletes older lines, and
the generated feed files older than 7 days, except those of the last generation.

.. seealso::
   - :doc:`/applications/websites/website/table_booking`
   - :doc:`/applications/sales/point_of_sale/restaurant/table_booking`
   - :doc:`connection`
