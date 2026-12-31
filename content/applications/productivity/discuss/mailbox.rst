=======
Mailbox
=======

The **Mailbox** app gathers the internal messages of the database in a single three-pane screen —
sidebar, message list, and preview — so that messages can be processed like in an email client,
without opening each record one by one.

.. note::
   The app works on the messages already stored in the database, so nothing has to be imported. It
   is installed on every new database, and it replaces the separate *Discuss* app in the app
   switcher (see :ref:`mailbox/discuss`).

Navigate the mailbox
====================

Open :menuselection:`Mailbox`. The left sidebar groups the messages:

- :guilabel:`Inbox`: the messages addressed to the user, grouped by type of record;
- :guilabel:`Sent`, :guilabel:`Starred`, and :guilabel:`History`;
- :guilabel:`Marked`: the messages flagged with a :ref:`mark <mailbox/marks>`;
- :guilabel:`Channels` and :guilabel:`Direct Messages`: the Discuss conversations;
- :guilabel:`Labels`: the user's own :ref:`labels <mailbox/labels>`;
- :guilabel:`Lost messages`: the messages whose record has been deleted or is no longer accessible
  (only visible to users with the :guilabel:`Settings` access right).

The inbox opens with the :guilabel:`Unread Conversations` filter; remove it from the search bar to
see the read messages too. The numbers beside the entries count the messages of each section. The
middle pane lists the messages of the selected section, with their subject, author, and date;
selecting one opens it in the preview pane on the right, where the message, its attachments, and the
thread it belongs to are displayed, and where it can be answered directly.

Inbox notifications also show the recipient line, the message subtype, and the tracked field
changes (the old and new values), so that a notification coming from a record can be understood
without opening it. The :guilabel:`Quick view` button of a message opens it without marking it as
read, and the opened message can be switched between read and unread. Selecting a channel, a
direct message, or the starred and history lists shows the usual Discuss conversation inside the
mailbox, so the user does not leave the three-pane screen.

The list loads the next page of messages automatically when it is scrolled to the bottom, and new
messages that arrive in the inbox appear without refreshing the page.

.. screenshot:: productivity-mailbox-overview
   :menu: Mailbox
   :shows: The three-pane Mailbox screen with the sidebar (Inbox, Marked, Channels, Direct Messages, Labels, Lost messages), the message list in the middle and the selected message in the preview pane.
   :data: Demo company "YourCompany HU"; a few messages from sales orders and contacts.
   :module: mailbox
   :notes: English UI, light theme, 1440px width.

Phones and tablets
==================

On a phone the screen shows one pane at a time. The sidebar opens as a drawer with the
:icon:`fa-bars` button above the list (the :guilabel:`Folders` button), and selecting a message
opens it full screen, with a :guilabel:`Back` button that returns to the list. A tablet shows the
folders and the list side by side, and a selected message also opens full screen.

Display order
=============

By default the list is sorted with the newest message first. The sort button above the list opens
a menu, similar to the :guilabel:`Sort by` menu of macOS Mail, to order the messages by
:guilabel:`Attachments`, :guilabel:`Date`, :guilabel:`Send Later`, :guilabel:`Flags`,
:guilabel:`From`, :guilabel:`Size`, :guilabel:`Subject`, :guilabel:`To`, or :guilabel:`Unread`. The
same menu switches between the oldest and the newest message first. Two buttons next to it switch
the list between a chronological list and a list threaded by record.

Work with messages
==================

From the message list, several messages can be selected to act on them at once with the bulk
toolbar: mark them as read with :guilabel:`Mark read`, or apply a label with :guilabel:`Add label`.
:guilabel:`Move`, which moves messages to another record, is reserved to users with the
:guilabel:`Settings` access right. Up to 500 messages can be processed at once.

The buttons above an opened message flag it with a mark, switch it between read and unread, star it,
translate it (if :ref:`message translation <discuss/integrations>` is set up), stop following its
record, or schedule a message on the record.

Images stored on other servers are not loaded with an email, because they can tell the sender that
the email was opened. Click :guilabel:`Show external content` to load them.

When a document or a channel is deleted, its messages are not lost: they stay available under
:guilabel:`Lost messages` for the :guilabel:`Settings` users.

.. _mailbox/reply:

Answer a message
----------------

The buttons above an opened message depend on the kind of the message:

- :guilabel:`Reply to sender` is displayed on an email received from outside. It opens the composer
  with the sender as recipient and the original message quoted. The answer is sent as an email to
  the :guilabel:`Recipients`, :guilabel:`Cc`, and :guilabel:`Bcc` contacts only: the followers of
  the record do not receive it. Each recipient needs a valid email address. Such an answer cannot be
  scheduled.
- :guilabel:`Post on record` is displayed on the other messages. It writes a message in the chatter
  of the record, which its followers receive.
- :guilabel:`Log note` writes an internal note on the record.

:guilabel:`Post on record` and :guilabel:`Log note` are not available on a record on which the user
may not write messages.

A message and a note in preparation are kept separately for each opened message, with their own
attachments. If the full composer is closed with unsaved changes, a confirmation is asked first.

.. _mailbox/new-message:

Write a new message
-------------------

Click :guilabel:`New message` above the list, then choose a tab:

- :guilabel:`Direct message`: select one or more internal users, and click :guilabel:`Start
  conversation` to open a Discuss conversation with them;
- :guilabel:`Partner`: search any contact, and write the message. It is saved in the chatter of the
  contact, and the recipients are listed above the text.

.. _mailbox/labels:

Labels
------

Labels classify messages across records. Labels are personal: every user creates, edits, and sees
only their own labels, in :menuselection:`Mailbox --> Settings --> Labels`. Each label has a
:guilabel:`Name`, a color, an optional :guilabel:`Description`, a :guilabel:`Sequence`, and, in a
multi-company database, a :guilabel:`Company`. The list also shows the number of messages carrying
the label.

.. _mailbox/marks:

Marks
-----

Marks are personal flags, similar to the flags of an email client. Users with the
:guilabel:`Settings` access right manage the available marks in :menuselection:`Mailbox -->
Settings --> Marks`, where each mark has a :guilabel:`Name`, a color,
and an icon. A mark is applied per user, so two users can flag the same message differently.

Audit log
---------

:menuselection:`Mailbox --> Settings --> Audit Log` records the actions performed on the
messages (edition, deletion, restoration), with their author and date. It is only available to users
with the :guilabel:`Settings` access right.

.. _mailbox/discuss:

Discuss
-------

The *Discuss* app does not appear in the app switcher: it is opened from the :guilabel:`Mailbox`
menu with :menuselection:`Mailbox --> Discuss`, while :menuselection:`Mailbox --> Inbox` shows the
mailbox. The Discuss configuration entries (notification settings, call settings, canned
responses, and, for :guilabel:`Settings` users, the channel integrations) are in
:menuselection:`Mailbox --> Settings`.

Access rights
=============

The Mailbox has no access rights of its own on the user form. Every internal user opens it, as they
open Discuss, reads and labels their messages, flags them with marks, edits and deletes their own
messages, and can send an answer as an email.

Everything else requires the :guilabel:`Settings` access right: moving messages between records,
the :guilabel:`Lost messages` section, the :guilabel:`Marks` and :guilabel:`Audit Log` menus, the
channel integrations, and the deletion of any message.

.. seealso::
   - :doc:`../discuss`
   - :doc:`chatter`
