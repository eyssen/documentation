==================================
Guest messages by SMS and WhatsApp
==================================

Besides the emails described in :ref:`appointments/notifications`, the person who booked can
receive text messages by **SMS** and by **WhatsApp** at each step of a booking: when the request is
received, when it is confirmed, declined or cancelled, as a reminder, when a waitlist place opens
up, and when the team sends a custom notification (for example, *your table is ready*). On
WhatsApp, the guest can also confirm or cancel the booking with a reply.

The channels are set per appointment type, so each type decides what its guests receive. They
work for every appointment type, including the restaurants of :doc:`table booking
</applications/sales/point_of_sale/restaurant/table_booking>`.

.. note::
   - SMS and WhatsApp are two separate options: enable :guilabel:`SMS Messages of Bookings` or
     :guilabel:`WhatsApp Messages of Bookings` in the :guilabel:`Appointment` section of
     :menuselection:`Settings --> Calendar`. The WhatsApp option also installs the website and the
     WhatsApp messages. The emails are sent as
     before: the text messages are sent in addition to them.
   - SMS uses the SMS provider configured in the database (for example :doc:`Twilio
     </applications/marketing/sms_marketing/twilio>`).
   - WhatsApp uses a WhatsApp Business Account connected with the :doc:`WhatsApp
     </applications/websites/meta/whatsapp>` feature, and message templates approved by Meta.
   - Appointment types are configured in :menuselection:`Appointments --> Configuration -->
     Appointment Types`, which requires the :guilabel:`Manager` access level of the Appointments
     app.

.. _appointments/guest-messages/events:

Events and recipient
====================

A message can be sent on the following events:

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Event
     - When it is sent
   * - Request received
     - A booking was registered and waits for approval.
   * - Confirmed
     - A booking is approved, by a person or automatically.
   * - Declined
     - A booking request is rejected.
   * - Cancelled
     - A booking is cancelled.
   * - Reminder
     - At the :guilabel:`Event reminders` lead times of the :guilabel:`Notifications` tab that are
       ticked for the channel (see :ref:`appointments/guest-messages/reminders`).
   * - Waitlist offer
     - A place has opened up for a booking on the :ref:`waitlist <appointments/waitlist>`.
   * - Custom notification
     - Only when the team, or another feature, notifies the guest on purpose, for example with
       the *table ready* notification of the walk-in queue of a restaurant.

The message goes to the booking's own phone number (the one entered when booking), otherwise to
the :guilabel:`Mobile`, then the :guilabel:`Phone` of the customer's contact. A national number is
read with the country of the contact, otherwise with the country of the company. The message is
written in the language of the booking, otherwise of the contact, like the emails, and the dates
and times are shown in the time zone of the appointment.

.. important::
   **Without a phone number, nothing is sent.** The booking itself and its emails are not
   affected. For SMS, a note in the chatter of the booking says that no SMS was sent because the
   booking has no usable phone number, or because the number is on the SMS blacklist. A message
   that fails to be sent never blocks the booking either: the error is logged on the booking.

.. _appointments/guest-messages/sms:

SMS
===

Open the appointment type and go to the :guilabel:`SMS` tab:

#. Enable :guilabel:`Send SMS`. Nothing is ever sent by SMS while it is off; it is off by default.
#. Under :guilabel:`SMS templates`, check the template used for each event: :guilabel:`SMS on
   Request`, :guilabel:`SMS on Confirm`, :guilabel:`SMS on Reject`, :guilabel:`SMS on Cancel`,
   :guilabel:`SMS on Reminder`, :guilabel:`SMS on Waitlist Offer` (shown when the waitlist is
   enabled), and :guilabel:`SMS on Custom Notification`.

   Ready-made templates are selected on every appointment type, including the types that existed
   when the feature was installed (for example *Appointment: Booking Confirmed*). Clear a field to
   send no SMS for that event.
#. Save.

.. screenshot:: productivity-appointments-guest-messages-sms-tab
   :menu: Appointments ‣ Configuration ‣ Appointment Types ‣ (a type) ‣ SMS tab
   :shows: The SMS tab of an appointment type with "Send SMS" enabled and the "SMS templates" group listing a template for each event; the grey help text below.
   :highlight: The "Send SMS" checkbox and the "SMS templates" group (red frame).
   :data: Type "Consultation", the shipped templates selected, waitlist enabled.
   :module: appointment_sms
   :notes: English UI, light theme, 1440px width.

The SMS templates are ordinary SMS templates of the bookings: they can be edited, or replaced with
your own, in :menuselection:`Settings --> Technical --> Phone / SMS --> SMS Templates` (with the
:ref:`developer mode <developer-mode>` activated). The shipped texts are short and neutral, for
example *Consultation: your booking for 12/03/2026 19:00 is confirmed.* When the online booking
pages of the website are installed, the request, confirmation and reminder messages also contain
the link where the guest can view, reschedule or cancel the booking, and the waitlist offer
contains the link to accept the place.

SMS are queued and leave right after the booking is saved; they are never sent while the booking
is being registered.

.. _appointments/guest-messages/whatsapp:

WhatsApp
========

WhatsApp only allows a business to start a conversation with a **message template** approved by
Meta. On the appointment type, you choose an approved template for each event and tell eYssen which
booking value goes into each variable of the template.

Prepare the templates
---------------------

First connect the WhatsApp Business Account, choose its phone number, and synchronize its
templates (see :doc:`/applications/websites/meta/whatsapp`). Then create the templates for the
bookings, either in the WhatsApp Manager of Meta, or with the suggested templates:

#. On the appointment type, open the :guilabel:`WhatsApp` tab, enable :guilabel:`WhatsApp
   Notifications`, and choose the :guilabel:`WhatsApp Account`.
#. Click :guilabel:`Suggested Templates`. The :guilabel:`Suggested WhatsApp Templates` window
   proposes a neutral template for every event, in every selected language:

   - :guilabel:`Name Prefix`: the beginning of the template names (by default `appointment_`); the
     name of each template is this prefix followed by the event, e.g. `appointment_reminder`. Only
     lower case letters, digits, and underscores are allowed.
   - :guilabel:`Languages`: one template is proposed per language; WhatsApp sends the guest the
     variant in the language of the booking.
   - In the list of events, untick :guilabel:`Create` for the events you do not need.
   - :guilabel:`Preview` shows the texts. Their variables are named after the booking values
     (`{{guest_name}}`, `{{type_name}}`, `{{date}}`, `{{time}}`), so they are mapped
     automatically later. The reminder has :guilabel:`Confirm` and :guilabel:`Cancel` quick-reply
     buttons, and the waitlist offer a :guilabel:`Confirm` button.

#. Click :guilabel:`Submit for Approval` to create the templates in the WhatsApp Business Account
   (only administrators see this button). Meta reviews them; their status is then brought in by
   the synchronization of the templates. Alternatively, copy the texts from the preview and create
   the templates yourself in WhatsApp Manager.

Nothing is sent to Meta unless you submit the templates.

.. screenshot:: productivity-appointments-guest-messages-wa-suggested
   :menu: Appointments ‣ Configuration ‣ Appointment Types ‣ (a type) ‣ WhatsApp tab ‣ Suggested Templates
   :shows: The "Suggested WhatsApp Templates" dialog with the account, the name prefix "appointment_", two languages as tags, the list of events with the "Create" checkboxes, and the preview of the texts; the "Submit for Approval" and "Close" buttons in the footer.
   :highlight: The Preview area and the "Submit for Approval" button (red frame).
   :data: Throw-away WhatsApp account; languages English and Hungarian; all events selected.
   :module: appointment_whatsapp
   :notes: English UI, light theme, 1440px width.

Configure the appointment type
------------------------------

In the :guilabel:`WhatsApp` tab of the appointment type:

#. Enable :guilabel:`WhatsApp Notifications` and choose the :guilabel:`WhatsApp Account` the
   messages are sent from.
#. Under :guilabel:`Templates`, choose a template for the events that should send a message:
   :guilabel:`Request Received`, :guilabel:`Confirmed`, :guilabel:`Reminder`,
   :guilabel:`Cancelled`, :guilabel:`Declined`, :guilabel:`Waitlist Offer`, and
   :guilabel:`Custom Notification`. Only the approved templates of the chosen account can be
   selected. An event without a template sends no WhatsApp message. The guest receives the variant
   of the template (same name) in the language of the booking, or the chosen template when there is
   no such variant.
#. Map the variables and the buttons (see below).
#. Optionally, fill in the :guilabel:`Text Replies` and :guilabel:`Acknowledge Replies` (see
   :ref:`appointments/guest-messages/replies`).

A yellow box at the top of the tab lists what is still missing: the account, a phone number of the
account, at least one template, a template that is no longer approved, a reminder template that no
event reminder sends, or variables that are not mapped.

.. screenshot:: productivity-appointments-guest-messages-wa-tab
   :menu: Appointments ‣ Configuration ‣ Appointment Types ‣ (a type) ‣ WhatsApp tab
   :shows: The WhatsApp tab of an appointment type: "WhatsApp Notifications" enabled, the account selected, "Acknowledge Replies" ticked, the "Suggested Templates" and "Reload Variables" buttons, the Templates group with a template per event, the "Variables and Buttons" list, and the "Text Replies" group with keywords.
   :highlight: The "Variables and Buttons" list (red frame).
   :data: Type "Consultation"; templates appointment_confirmed and appointment_reminder (English variants); confirm keywords "yes, ok", cancel keywords "cancel".
   :module: appointment_whatsapp
   :notes: English UI, light theme, 1440px width.

Variables and buttons
~~~~~~~~~~~~~~~~~~~~~

When a template is chosen, the :guilabel:`Variables and Buttons` list shows one line for each of
its variables and quick-reply buttons, with the :guilabel:`Event`, the :guilabel:`Variable` and
the :guilabel:`Sample` value given when the template was created. A mapping applies to every
language variant of the template.

- For a **variable**, choose the :guilabel:`Value` the booking puts in it: :guilabel:`Guest name`,
  :guilabel:`Appointment type`, :guilabel:`Date (local)`, :guilabel:`Time (local)`,
  :guilabel:`Date and time (local)`, :guilabel:`Duration`, :guilabel:`Number of guests` (for
  bookings that have a number of guests, such as table bookings), :guilabel:`Location`,
  :guilabel:`Manage link (full URL)`, :guilabel:`Manage link token (URL button suffix)` (for a
  template button whose address ends with a variable), :guilabel:`Company name`, or
  :guilabel:`Fixed text`. For a fixed text, type the :guilabel:`Text`; it can be translated for
  each guest language. Dates and times are written in the time zone of the appointment and in the
  guest's language.
- For a **quick-reply button**, choose :guilabel:`When tapped`: :guilabel:`Confirm attendance`,
  :guilabel:`Cancel the booking`, or :guilabel:`No action`. Buttons labelled like the suggested
  templates (*Confirm*, *Cancel*, in any language) are set automatically.

Variables named after the values (`{{guest_name}}`, `{{date}}`, and so on), like those of the
suggested templates, are mapped automatically. While :guilabel:`WhatsApp Notifications` is
enabled, the appointment type cannot be saved as long as a variable of a chosen template has no
value. If a template was changed and
synchronized again, click :guilabel:`Reload Variables` to update the list; the values already set
are kept.

.. _appointments/guest-messages/replies:

Guest replies
~~~~~~~~~~~~~

The guest can answer a WhatsApp message to confirm or cancel the booking:

- A **quick-reply button** set to :guilabel:`Confirm attendance` or :guilabel:`Cancel the booking`
  acts on the booking the message was sent for.
- A **typed answer** that equals a button label, or one of the :guilabel:`Confirm Keywords` or
  :guilabel:`Cancel Keywords` (comma-separated words, translatable for each language; case,
  accents, and punctuation are ignored), acts on the booking of the message it replies to;
  otherwise on the next upcoming booking of that phone number, on a type that sends from the same
  WhatsApp account.

Then:

- **Confirm** on an approved booking records the date in the :guilabel:`Confirmed on WhatsApp`
  field of the booking. On a waitlist offer, it accepts the place, if it is still free. On a
  booking that still waits for approval, nothing changes: the request is still being reviewed.
- **Cancel** cancels the booking with the same rules as an online cancellation: it is refused, for
  example, after the cancellation notice of the type.

Each reply is logged in the chatter of the booking. When :guilabel:`Acknowledge Replies` is
enabled (default), the guest receives a short WhatsApp answer, such as *Thank you for confirming.
We look forward to seeing you.*, or the reason why the booking could not be cancelled.

Other answers of the guest simply arrive in the WhatsApp conversation in Discuss, like any incoming
WhatsApp message.

On the booking
~~~~~~~~~~~~~~

Each WhatsApp message sent is copied to the WhatsApp conversation in Discuss and to the chatter of
the booking. The booking form shows the :guilabel:`Confirmed on WhatsApp` date and the number of
:guilabel:`WhatsApp Messages`; click :guilabel:`View` to list them with their delivery status. When
a booking is moved to another time, its WhatsApp reminders are sent again for the new time and its
earlier WhatsApp confirmation is cleared.

Templates of the *Marketing* category are not sent to contacts who unsubscribed from WhatsApp
marketing messages (see :ref:`meta/whatsapp/opt-out`); the suggested templates are of the
*Utility* category.

.. _appointments/guest-messages/reminders:

Reminders
=========

The text reminders use the :guilabel:`Event reminders` of the :guilabel:`Notifications` tab of the
appointment type, the same lead times as the reminder email. Each lead time has two extra columns:

- :guilabel:`SMS` (shown when :guilabel:`Send SMS` is enabled): also send the reminder by SMS;
- :guilabel:`WhatsApp`: also send the WhatsApp reminder template.

Tick the channels per lead time, e.g., only the reminder one day before by WhatsApp, and the one
two hours before by SMS. Each lead time is sent once per booking and only for approved bookings,
like the email reminders.

Table bookings
==============

Restaurants are appointment types too, so the guests of :doc:`table bookings
</applications/sales/point_of_sale/restaurant/table_booking>` receive the same messages. Set up the
:guilabel:`SMS` and :guilabel:`WhatsApp` tabs and the reminder columns of a restaurant from
:menuselection:`Appointments --> Configuration --> Appointment Types`: the restaurant form of the
Point of Sale does not show these tabs.

For restaurants:

- guests of the **walk-in queue** do not receive the request, confirmation, or reminder messages;
  they only get the messages the team sends on purpose, such as *table ready* (the
  :guilabel:`Custom Notification` template), and waitlist offers;
- bookings taken by the :doc:`AI phone host <../ai/phone_host>` that wait for a deposit or for
  approval receive the request message, so the guest gets the booking details in writing.
