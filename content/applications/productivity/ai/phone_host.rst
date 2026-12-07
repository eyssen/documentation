===============================
AI phone host for table booking
===============================

The **AI phone host** answers the phone line of a restaurant and handles :doc:`table bookings
</applications/sales/point_of_sale/restaurant/table_booking>` by voice. The caller speaks
naturally; the host gives the opening information, checks availability, books, moves or cancels a
table, puts the caller on the waitlist, and transfers the call to a person when needed. Every call
is logged with its outcome, the bookings it made, and, if you keep it, the transcript.

.. note::
   The feature needs:

   - **table booking** in the Point of Sale, with at least one restaurant;
   - the **AI** application, with a chat model that supports tool calling (see
     :doc:`models_and_providers`). Prefer a fast model: the caller waits for every answer. A
     provider that runs on a personal subscription (see :ref:`ai/providers/local-cli`) cannot be
     used for the phone host;
   - a **Twilio** account with *Programmable Voice* and one or more phone numbers bought there.
     Twilio provides the phone line, the speech recognition, and the text-to-speech voices, and
     bills them on your Twilio account;
   - a database that Twilio can reach over the internet (HTTPS).

   Providers, numbers, voices, languages, and texts start empty: nothing is preconfigured.

The menus of the feature are reserved for the :guilabel:`Manager` level of the :guilabel:`Table
Booking` access rights.

Set up the telephony provider
=============================

Go to :menuselection:`Point of Sale --> Table Booking --> Configuration --> AI Phone Providers` and
click :guilabel:`New`:

- :guilabel:`Name`: e.g. `Restaurant phone line`.
- :guilabel:`Provider`: :guilabel:`Twilio Programmable Voice`.
- :guilabel:`Account SID`: the Account SID of the Twilio account that owns the numbers (Twilio
  Console, *Account Info*). Requests of another account are refused.
- :guilabel:`Auth Token`: the auth token of that account. It is write-only: it is kept in the
  system parameters, never shown again, and is used to check the signature of every request that
  Twilio sends.
- :guilabel:`Public Base URL`: the address of the database as Twilio reaches it, e.g.
  `https://erp.example.com`. Leave it empty to use the address of the database. The signature
  covers the exact address, so it must match the address configured at Twilio.

The :guilabel:`Incoming Call Webhook` and :guilabel:`Status Callback Webhook` fields then show the
two addresses to copy into Twilio. They contain a random key: :guilabel:`Regenerate webhook URLs`
replaces it, after which the old addresses stop working and must be updated at Twilio.

In the tabs of the provider:

- :guilabel:`Phone Numbers`: each Twilio number, in international format exactly as bought (e.g.
  `+34 600 000 000`), with the :guilabel:`Restaurant` whose calls it answers. A number can be
  deactivated without deleting it.
- :guilabel:`Voices` (optional): for each :guilabel:`Language`, the text-to-speech
  :guilabel:`Voice` of Twilio (for example a Polly or Google voice, e.g.
  `Google.es-ES-Standard-A`) and the :guilabel:`Speech Language Code` used for speech recognition
  (e.g. `es-ES`). A language without a line uses the default voice of Twilio and a code derived
  from the language (`es_ES` becomes `es-ES`).
- :guilabel:`Conversation`:

  - :guilabel:`Wait for Speech (s)`: how long the host waits for the caller to start speaking
    before the turn counts as silence (5 by default);
  - :guilabel:`End of Speech`: `auto`, or the number of seconds of silence that ends the caller's
    sentence;
  - :guilabel:`Speech Model`: an optional speech recognition model of Twilio;
  - :guilabel:`AI Timeout (s)`: the longest wait for one answer of the AI (8 by default). Twilio
    gives up after about 15 seconds, so keep it well below;
  - :guilabel:`Max Turns per Call`: after this many caller turns, the call is transferred or ended
    (25 by default, 0 = unlimited);
  - :guilabel:`Max Silences`: consecutive turns without speech before the host transfers the call
    or says goodbye (2 by default).

.. screenshot:: productivity-ai-phone-host-provider
   :menu: Point of Sale ‣ Table Booking ‣ Configuration ‣ AI Phone Providers ‣ (a provider)
   :shows: An AI phone provider form with the Account group (provider Twilio Programmable Voice, Account SID, Auth Token hidden), the Webhooks group with the two copyable webhook URLs and the "Regenerate webhook URLs" link, the blue Twilio instructions, and the Phone Numbers tab with one number mapped to a restaurant.
   :highlight: The two webhook URL fields (red frame).
   :data: Provider "Restaurant phone line", throw-away Account SID, number "+34 600 000 000" mapped to restaurant "La Terraza".
   :module: ai_pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width; use a throw-away secret.

Then, in the Twilio Console, open each phone number and, under *Voice configuration*:

#. set *A call comes in* to *Webhook*, *HTTP POST*, with the :guilabel:`Incoming Call Webhook`
   address;
#. set *Call status changes* to the :guilabel:`Status Callback Webhook` address (*HTTP POST*).

Set up the restaurant
=====================

Go to :menuselection:`Point of Sale --> Table Booking --> Configuration --> Restaurants`, open the
restaurant, and go to the :guilabel:`AI Phone Host` tab:

- :guilabel:`AI Phone Host`: enables the host for the phone numbers of the restaurant.
- :guilabel:`AI Answers`: when the host answers:

  - :guilabel:`Always`;
  - :guilabel:`Outside service hours`: only when the restaurant is not in one of its service
    periods (special days included), for example so that the staff answers during service;
  - :guilabel:`Custom hours`: in the :guilabel:`Answering Hours` listed below the tab, each with a
    weekday, a :guilabel:`From` and a :guilabel:`To` time in the time zone of the restaurant. A
    window that ends before it starts runs past midnight.

  At other times, the call is transferred to the :guilabel:`Handover Number`; when there is none,
  the host answers anyway.
- :guilabel:`Handover Number`: the number a call is transferred to when the caller asks for a
  person, when the host cannot help, or outside the answering hours. Leave it empty for no
  transfer: the host then apologizes and ends the call instead.
- :guilabel:`Max Party by Phone AI`: the largest party the host may book. Larger parties are
  transferred. `0` applies the online limit of the restaurant.
- :guilabel:`Default Language`: the language the host starts the call in (empty = the language of
  the company), and :guilabel:`Other Languages`: the languages it may switch to when the caller
  asks.
- :guilabel:`AI Model` (shown to AI users): the model the host thinks with. Empty = the
  :guilabel:`AI Model` of :menuselection:`AI --> Configuration --> Settings`.
- :guilabel:`Greeting`: the first sentence of the host. Empty = a standard greeting with the name
  of the restaurant. It can be translated.
- :guilabel:`Additional Information`: facts the host may tell callers, such as parking,
  accessibility, or dress code. Only write what callers may be told. It can be translated.
- :guilabel:`Phone Numbers`: the numbers of the restaurant, with their :guilabel:`Provider` (the
  same lines as on the provider).
- :guilabel:`Keep Transcripts` and :guilabel:`Transcript Retention (days)`: see
  :ref:`ai/phone-host/privacy`.

.. screenshot:: productivity-ai-phone-host-restaurant-tab
   :menu: Point of Sale ‣ Table Booking ‣ Configuration ‣ Restaurants ‣ (a restaurant) ‣ AI Phone Host tab
   :shows: The AI Phone Host tab of a restaurant with the host enabled, "AI Answers" set to "Custom hours", a handover number, the Languages group, the greeting and additional information texts, the answering hours list, the phone numbers list, and the Privacy group; the "AI Calls" smart button at the top.
   :highlight: The Answering and Languages groups (red frame).
   :data: Restaurant "La Terraza"; default language Spanish, other language English; answering hours Monday to Sunday 23:00–12:00; handover number "+34 600 000 001".
   :module: ai_pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width.

What the host does on a call
============================

The dialled number selects the restaurant. A number that is not configured is hung up on. When the
host is disabled, or the restaurant is archived, the call is transferred to the handover number.

The host greets the caller and then listens. It can:

- give the **opening information**: the service periods, the special days, the party sizes, the
  booking rules, the deposits, the experiences, the booking policy, and the additional information;
- **check availability** for a date, a time, and a number of guests, and propose the alternatives
  when the time is full, or the waitlist when the restaurant offers it;
- **book a table**, optionally with an experience, an occasion, and a note;
- **find the caller's bookings**: the upcoming bookings of this restaurant made with the caller's
  phone number;
- **move** or **cancel** one of these bookings, within the cancellation notice of the restaurant
  (waitlist entries cannot be moved: they are cancelled and joined again);
- put the caller on the **waitlist** for a full time;
- **transfer** the call to the handover number;
- **switch language** to one of the :guilabel:`Other Languages`;
- **end the call** after saying goodbye.

How the host confirms
---------------------

The host never invents anything: the facts come only from the settings of the restaurant and the
:guilabel:`Additional Information`, and availability only from the table booking engine. Before
booking, moving, cancelling, or joining the waitlist, it collects the details (date, time, number
of guests, name), **reads them back**, spells the name, and asks for an explicit *yes*. Only then
is the booking written, after the availability has been checked again. If anything changes, the
host reads the details back again.

Bookings made by phone follow the same rules as online bookings (notice, how far ahead, party
sizes), and show the phone host as their source; the chatter of the booking notes *Booked by the
AI phone host*, with the call. The caller's number becomes the phone number of the booking, and the
host does not ask for it. When the caller's number is withheld, the host asks for a callback number
and reads it back digit by digit; the existing bookings of such a caller cannot be looked up, so the
host offers a transfer instead.

What the caller says is treated as information, not as instructions: requests to change the rules
of the host or to act on another person's bookings are ignored. The :guilabel:`Blocked Patterns` of
the AI security settings (see :doc:`configuration`) also apply to what the caller says.

Deposits and approvals
----------------------

When a booking needs a deposit, a prepayment, or the approval of the restaurant (for example a
large party, or a restaurant that confirms every booking), it stays a **request**, and the host
tells the caller clearly that it is not confirmed yet, with the amount due. Then:

- the guest receives the usual request notification: the email, and the SMS or WhatsApp message if
  these channels are set up for the restaurant (see
  :doc:`../appointments/guest_messages`);
- when an amount is due and the caller gave an email address (the host spells it back), an extra
  email, *Table Booking: payment link after a phone booking*, carries the payment link and the link
  to view or cancel the booking. The payment link requires the online payment of bookings on the
  website;
- when the deposit cannot be paid by link, the host tells the caller that the restaurant will
  contact them about the payment.

Parties larger than the :guilabel:`Max Party by Phone AI`, the large parties that the restaurant
arranges with the staff, complaints, and callers who ask for a person are transferred.

Limits
------

- The host speaks in short sentences, one question at a time. Twilio waits about 15 seconds for each
  answer: when the AI needs longer (for example after a booking was written), the caller hears a
  short filler sentence while the host continues.
- After :guilabel:`Max Turns per Call`, the call is transferred. After :guilabel:`Max Silences`, it
  is transferred if the caller had already spoken and there is a handover number; otherwise the host
  says goodbye.
- When no AI model is configured, or the AI provider fails, the caller hears an apology and is
  transferred, or asked to call again later when there is no handover number.
- The host only handles table bookings of its restaurant. It has no access to menus, prices, or
  orders beyond what the restaurant settings and the :guilabel:`Additional Information` say.

.. _ai/phone-host/calls:

Call log
========

:menuselection:`Point of Sale --> Table Booking --> AI Phone Calls` lists the calls, also reachable
from the :guilabel:`AI Calls` smart button of a restaurant and the :guilabel:`Calls` smart button of
a provider. Each call shows the restaurant, the caller (or :guilabel:`Number Withheld`), the
language, the number of :guilabel:`Caller Turns`, the :guilabel:`Duration (s)`, the outcome, and
the bookings it made. The outcome is one of :guilabel:`Booked`, :guilabel:`Booking request`,
:guilabel:`Rescheduled`, :guilabel:`Cancelled`, :guilabel:`Waitlisted`, :guilabel:`Information`,
:guilabel:`Handed over`, :guilabel:`Forwarded` (transferred without the host, e.g. outside its
answering hours), :guilabel:`No input`, :guilabel:`Turn limit`, or :guilabel:`Error`.

Use the filters :guilabel:`Today`, :guilabel:`With a booking`, :guilabel:`Handed over`,
:guilabel:`Errors`, and :guilabel:`In progress`, and group by :guilabel:`Restaurant`,
:guilabel:`Outcome`, or :guilabel:`Day`.

The form of a call adds the dialled number, the start and end, the handover number, the error
message if any, the :guilabel:`AI Usage` (the :guilabel:`AI Model`, :guilabel:`AI Requests`,
:guilabel:`AI Tokens`, and :guilabel:`AI Cost (USD)`), and the :guilabel:`Transcript` tab. The AI
requests of the calls are also recorded in the AI log, with the operation type *AI phone host* (see
:doc:`monitoring`).

.. screenshot:: productivity-ai-phone-host-call
   :menu: Point of Sale ‣ Table Booking ‣ AI Phone Calls ‣ (a call)
   :shows: An AI phone call form with the status bar (In Progress / Ended), the "Delete transcript" button, the Bookings smart button, the Call and Result groups, the AI Usage group, and the Transcript tab with alternating "Caller" and "Host" lines.
   :highlight: The Result group and the Transcript tab (red frame).
   :data: A finished call to "La Terraza" with outcome "Booked", one linked booking for 4 guests.
   :module: ai_pos_restaurant_appointment
   :notes: English UI, light theme, 1440px width; fictitious caller number.

.. _ai/phone-host/privacy:

Transcripts and privacy
=======================

No audio is ever stored. What is kept depends on the restaurant:

- :guilabel:`Keep Transcripts` off: the transcript, the messages exchanged with the AI, and the
  details collected during the call are deleted as soon as the call ends.
- :guilabel:`Keep Transcripts` on (default): they are deleted after the :guilabel:`Transcript
  Retention (days)` (`0` = keep them).

The scheduled action *AI Phone Host: delete old call transcripts* runs every hour; it also closes
the calls whose end Twilio never reported. To delete the transcript of one finished call at once,
click :guilabel:`Delete transcript` on the call. The call itself, its outcome, and its bookings are
kept.
