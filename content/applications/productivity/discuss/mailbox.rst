=======
Mailbox
=======

The **Mailbox** app gathers the internal messages of the database in a single three-pane screen —
sidebar, message list, and preview — so that messages can be processed like in an email client,
without opening each record one by one.

.. note::
   The app is provided by the *Mailbox* (``mailbox``) module. It works on the messages already
   stored in the database, so nothing has to be imported. It is installed on every new database,
   and it replaces the separate *Discuss* app in the app switcher (see :ref:`mailbox/discuss`).

Navigate the mailbox
====================

Open :menuselection:`Mailbox`. The left sidebar groups the messages:

- :guilabel:`Inbox`: the messages addressed to the user;
- :guilabel:`Marked`: the messages flagged with a :ref:`mark <mailbox/marks>`;
- :guilabel:`Channels` and :guilabel:`Direct Messages`: the Discuss conversations;
- :guilabel:`Labels`: the user's own :ref:`labels <mailbox/labels>`;
- :guilabel:`Lost messages`: the messages whose record has been deleted or is no longer accessible
  (only visible to users with the :guilabel:`Settings` access right).

Each entry shows the number of unread messages. The middle pane lists the messages of the selected
section, with their subject, author, and date; selecting one opens it in the preview pane on the
right, where the message, its attachments, and the thread it belongs to are displayed, and where it
can be answered directly.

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
opens it full screen, with a :guilabel:`Back` button that returns to the list. A tablet shows the folders
and the list side by side, and a selected message also opens full screen.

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
toolbar: mark them as read or unread, apply a label, flag them with a mark, archive them, or delete
them. Moving messages to another record is reserved to users with the :guilabel:`Settings` access
right. Deletion is a soft delete: the message is hidden but kept, together with who deleted it and
when. When a document or a channel is deleted, its messages are not lost: they stay available under
:guilabel:`Lost messages` for the :guilabel:`Settings` users.

The reply composer offers :guilabel:`Send as e-mail` to send the answer as an email instead of an
internal message, and supports :guilabel:`CC` and :guilabel:`BCC` recipients.

.. _mailbox/labels:

Labels
------

Labels classify messages across records. Labels are personal: every user creates, edits, and sees
only their own labels, in :menuselection:`Mailbox --> Mailbox Settings --> Labels`. Each label has a :guilabel:`Name`, a color, an optional :guilabel:`Description`, a
:guilabel:`Sequence`, and, in a multi-company database, a :guilabel:`Company`. The list also shows
the number of messages carrying the label.

.. _mailbox/marks:

Marks
-----

Marks are personal flags, similar to the flags of an email client. Users with the
:guilabel:`Settings` access right manage the available marks in :menuselection:`Mailbox -->
Mailbox Settings --> Marks`, where each mark has a :guilabel:`Name`, a color,
and an icon. A mark is applied per user, so two users can flag the same message differently.

Audit log
---------

:menuselection:`Mailbox --> Mailbox Settings --> Audit Log` records the actions performed on the
messages (edition, deletion, restoration), with their author and date. It is only available to users
with the :guilabel:`Settings` access right.

.. _mailbox/discuss:

Discuss
-------

The *Discuss* app no longer appears in the app switcher: it is opened from the :guilabel:`Mailbox`
menu with :menuselection:`Mailbox --> Discuss`, while :menuselection:`Mailbox --> Inbox` shows the
mailbox. The Discuss configuration entries (notification settings, call settings, canned
responses, and, for :guilabel:`Settings` users, the channel integrations) moved to
:menuselection:`Mailbox --> Mailbox Settings`.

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
