=========
Audit log
=========

The audit log records who created, changed or deleted the records of a model, and when. For a
change, it keeps the old and the new value of each changed field. You choose the models: nothing is
logged until you switch the log on for a model.

The log records the changes made in the web client, through the external API, and by the server
itself, for example by scheduled actions. It records one line per record: a change of fifty records
at once gives fifty lines. A change that saves nothing new (the same value again) gives no line.

The line is saved together with the change. When a change fails or is cancelled, its line goes
too. When the log cannot save the line, the change is not saved either, and the user gets the
message *The audit log could not record this change of …, so the change is not saved. Ask your
administrator to check the server log.*

.. important::
   - Only users with the *Administration* access right set to :guilabel:`Settings` switch the log
     on and off.
   - The users who read the log see the logged values of **every** audited model, also of models
     they cannot open otherwise. Give the right to read the log only to the people who may see
     these values (see :ref:`access-roles/audit-readers`).
   - Nobody can change or delete a line of the log in the application, administrators included.

.. _access-roles/audit-two-ways:

Two ways to switch the log on
=============================

- **For everyone**: an *audit rule* in :menuselection:`Settings --> Users & Companies --> Audit -->
  Audit Rules`. Every change of the model is logged, whoever makes it: every user, with or without
  a role, the administrators, and the scheduled actions and other automatic changes.
- **For the members of a role**: a line in the :guilabel:`Audit` tab of the role. Only the changes
  that the members of the role, and of the roles below it, make are logged.

Use a rule for everyone when you need the complete history of a model, for example of the journal
entries or the products. Use a line on a role to follow what particular people do, for example the
changes the members of the `Temporary staff` role make on the contacts.

.. _access-roles/audit-role-coverage:

Who a line on a role covers
---------------------------

As the tab says: *The changes the members of this role, and of the roles below it, make on these
models are logged, administrators included.*

- The members of the role are covered, and so are the members of its child roles, at every level.
  A line on a child role does not cover the members of its parent role.
- An administrator who has the role is covered: the restrictions of a role do not apply to
  administrators, but its audit lines do.
- A change made for a member with superuser rights, for example by the server while the member
  works, is logged as the member's change, with :guilabel:`Superuser Mode` ticked.
- Scheduled actions and other automatic changes are covered only when they run as a user who has
  the role (for a scheduled action, its :guilabel:`Scheduler User`). Most scheduled actions of the
  application run as the system's own user, which a line on a role never covers.
- The users who do not have the role, and the users without any role, are not covered.
- The members of an archived role are not covered. An archived parent role still gives its lines
  to the members of its active child roles, as its other lines.
- A change of the lines, of the parent of a role or of its members applies at once.

.. caution::
   A person who may change the roles can also take an audited role off a user, after which that
   user's changes are no longer logged by the role. This change of the role is itself logged only
   if the log covers it: add a rule for everyone on the models `User` and `Access Role`. On the
   user, the list of roles is a field limited to administrators, so the log shows that it changed
   but not its values; the groups of the user, which change with the roles, show with their values.

.. _access-roles/audit-rule:

The settings
============

A rule for everyone and a line of a role hold the same settings:

- :guilabel:`Model`: the model whose changes are logged. The models without records of their own,
  the temporary models of dialogs and wizards, the audit log and the audit rules cannot be audited.
- :guilabel:`Log Creations`, :guilabel:`Log Changes` and :guilabel:`Log Deletions`: which operations
  are logged. All three are ticked by default.
- :guilabel:`Store Values` (ticked by default): *Keep the old and the new value of each changed
  field. Without it, only the names of the changed fields are kept.*
- :guilabel:`Snapshot on Deletion` (off by default): *Keep the values of the record when it is
  deleted.* Without it, a deletion keeps only the name and the number of the record. The snapshot
  leaves out the lists of lines of the record, such as its messages, and the fields whose values
  are never kept (see :ref:`access-roles/audit-values`).
- :guilabel:`Retention (days)` (`365` by default): how long the lines of the model are kept; `0`
  keeps them forever. See :ref:`access-roles/audit-retention`.
- :guilabel:`Excluded Fields`: the fields whose changes are not logged. Use it for fields that
  change often and say little, for example a counter. Changing the :guilabel:`Model` empties the
  list.

The changes of the model are logged from the moment you save; earlier changes are not.

Add a rule for everyone
-----------------------

Go to :menuselection:`Settings --> Users & Companies --> Audit --> Audit Rules`, click
:guilabel:`New`, and fill in the settings above. The form also shows:

- :guilabel:`Technical Name` (read only): the technical name of the model. The log shows the model
  under this name.
- :guilabel:`Log Action` (read only, shown once the rule is saved and active): the
  :guilabel:`History` action of the model (see :ref:`access-roles/audit-history`).

A model has one rule for everyone. A second one is refused with the message *This model already
has an audit rule (it may be archived).* Look for it with the :guilabel:`Archived` filter.

- **Archive** a rule (:icon:`fa-cog` :guilabel:`Actions` menu --> :guilabel:`Archive`) to stop
  logging the model for everyone for a while. Unarchive it to start again.
- **Delete** a rule to stop logging the model for everyone for good.

In both cases, the lines already in the log stay (see :ref:`access-roles/audit-retention`), and the
lines of the roles on the same model go on applying to their members.

Add a line on a role
--------------------

Go to :menuselection:`Settings --> Users & Companies --> Roles`, open the role, and in the
:guilabel:`Audit` tab click :guilabel:`Add a line`. Fill in the settings above in the columns of
the line; :guilabel:`Snapshot on Deletion` and :guilabel:`Excluded Fields` are optional columns,
shown by default. Save the role.

A role has one line per model (*A role has one audit line per model.*); another role can have a
line on the same model. To stop logging a model for the members, delete the line. Duplicating a
role copies its lines; deleting a role deletes them.

.. screenshot:: general-access-roles-audit-tab
   :menu: Settings ‣ Users & Companies ‣ Roles ‣ (a role) ‣ Audit tab
   :shows: The Audit tab of a role with its grey text on top and two lines with the columns Model,
      Log Creations, Log Changes, Log Deletions, Store Values, Snapshot on Deletion, Excluded
      Fields and Retention (days).
   :highlight: The grey text of the tab (red frame).
   :data: Role "Temporary staff": a line on "Contact" (all ticked, retention 730), a line on
      "Product" (Log Deletions and Snapshot on Deletion ticked only, retention 365).
   :notes: English UI, light theme, 1440px width, crop to the tab.

.. _access-roles/audit-merge:

When several settings apply
---------------------------

A user's change of a model can be covered by the rule for everyone and by the lines of several of
their roles. The settings that apply to the user are then combined, and the wider one wins:

- an operation is logged if one of the settings logs it;
- the values are kept if one of the settings keeps them;
- a snapshot is taken on deletion if one of the settings asks for it;
- a field is left out only if **every** setting leaves it out.

.. example::
   The rule for everyone on `Contact` logs the creations only, without values. The `Temporary
   staff` role has a line on `Contact` that logs the changes, with values. A change of a contact by
   a member of `Temporary staff` is logged with its old and new values; the same change by another
   user is not logged. A new contact gets a line in both cases, with its values only when a member
   created it.

.. _access-roles/audit-read:

Read the log
============

Go to :menuselection:`Settings --> Users & Companies --> Audit --> Log`. The newest lines come
first. The columns are:

- :guilabel:`Date`: when the change was made.
- :guilabel:`User`: who made it.
- :guilabel:`Operation`: :guilabel:`Create`, :guilabel:`Modify` or :guilabel:`Delete`.
- :guilabel:`Model`: the technical name of the model, as a rule for everyone shows it in
  :guilabel:`Technical Name`.
- :guilabel:`Record`: the name of the record, on :guilabel:`Create` and :guilabel:`Delete` lines
  only. A :guilabel:`Modify` line shows only the :guilabel:`Record ID`.
- :guilabel:`Record ID`: the number of the record in its model.
- :guilabel:`Origin`: :guilabel:`User Interface` (the web client and the other pages of a
  signed-in user), :guilabel:`External API` (an integration that calls the application from
  outside), or :guilabel:`Server` (a change the server made on its own, for example a scheduled
  action, or a change made by a visitor who is not signed in).
- :guilabel:`Company` (hidden by default, with several companies): the company of the record.

To find lines, search by :guilabel:`Model`, :guilabel:`Record ID` or :guilabel:`User`. The filters
are :guilabel:`Date`, the operations :guilabel:`Create`, :guilabel:`Modify` and
:guilabel:`Delete`, and the origins :guilabel:`User Interface`, :guilabel:`External API` and
:guilabel:`Server`. Group the lines by :guilabel:`Model`, :guilabel:`User` or
:guilabel:`Operation`.

.. tip::
   To follow one record, search its :guilabel:`Model` and its :guilabel:`Record ID`: the lines of
   all its operations show, its creation and its deletion included. The :guilabel:`History` action
   of the record does the same in one click.

The form of a line
------------------

Open a line to see all its details:

- :guilabel:`User Login`: the login of the user at the time of the change. It stays when the user
  is deleted later.
- :guilabel:`Superuser Mode`: ticked when the change was made with superuser rights, for example
  by the server on behalf of the user.
- :guilabel:`Changes` tab: the table of the changes, with the :guilabel:`Field`, the :guilabel:`Old
  value` and the :guilabel:`New value`. A :guilabel:`Create` line has only new values, a
  :guilabel:`Delete` line only old values.
- :guilabel:`Raw Data` tab (users with *Administration* set to :guilabel:`Settings` only): the
  changes as they are stored.

.. screenshot:: general-access-roles-audit-log-line
   :menu: Settings ‣ Users & Companies ‣ Audit ‣ Log ‣ (a Modify line)
   :shows: The form of a Modify line of a contact, with Date, User, User Login, Origin "User
      Interface" and Operation "Modify" on top, and the Changes tab with the table Field, Old value,
      New value.
   :highlight: The table of the Changes tab (red frame).
   :data: Contact "Deco Addict"; changes: Job Position "Buyer" to "Head of Purchase", Salesperson
      "Mitchell Admin" to "Marc Demo", Tags "VIP" added.
   :notes: English UI, light theme, 1440px width, crop to the form.

.. _access-roles/audit-values:

How the values appear
---------------------

- A linked record (a customer, a salesperson, a tag) shows with its name. When you may not see
  that record, or it no longer exists, it shows as `#` and its number, for example `#42`.
- For a list of linked records (such as tags), the :guilabel:`Old value` column shows the records
  removed and the :guilabel:`New value` column the records added.
- A choice shows its label in your language, a yes/no field :guilabel:`Yes` or :guilabel:`No`. A
  date and time shows in UTC, followed by `UTC`.
- A translatable text shows the code of the language it was written in, in brackets, for example
  `[en_US]`.
- A text longer than 500 characters is cut: the table shows its first 500 characters and its full
  length, for example `... (1250 characters)`.
- A structured value, such as the properties of a record, is not kept: the table shows its kind,
  its size and a short fingerprint, so you can see that it changed.

**Values that are never kept.** Some fields are logged by name only: the table says that they
changed, never their values.

- These fields are passwords, secrets, tokens, keys and credentials, attached files and pictures,
  the fields that only some access groups may see, the values of system parameters, and every field
  of API keys and two-factor authentication.
- The table then shows *Set, the value is not kept* on a :guilabel:`Create` line and *Changed, the
  value is not kept* on a :guilabel:`Modify` line. A :guilabel:`Delete` line leaves these fields
  out.
- When no setting that applies keeps the values (:guilabel:`Store Values`), every field is shown
  this way, and every field of a :guilabel:`Delete` line shows *The value is not kept*.

.. note::
   Passwords, secrets, tokens, keys and credentials are recognised by words in the technical name
   of the field. Some harmless fields whose technical name holds one of these words are therefore
   logged by name only too.

.. _access-roles/audit-history:

History of a record
===================

A model that an active rule for everyone or a line of any role covers gets a :guilabel:`History`
action. Open a record, or select records in a list, then open the :icon:`fa-cog`
:guilabel:`Actions` menu and click :guilabel:`History`. The log opens with the lines of these
records only, whichever setting logged them. The action goes when no rule for everyone is active
and no role has a line on the model any more.

The :guilabel:`History` action is shown to the users who may read the log, and to them only.

.. _access-roles/audit-readers:

Who can read the log
====================

The log is read by the users of the access group :guilabel:`Audit / Reader`. The users with the
*Administration* access right set to :guilabel:`Settings` have it.

- To give it to another user, add the group :guilabel:`Audit / Reader` to the
  :guilabel:`Groups` of their role (see :doc:`roles_and_users`). For a user without a role, set
  :guilabel:`Audit` to :guilabel:`Reader` in the :guilabel:`Access Rights` tab of the user.
- The :menuselection:`Audit --> Log` menu is in the Settings app, which only users with the
  *Administration* access right open. A reader without that access right reads the log through
  the :guilabel:`History` action of the records.
- The rules for everyone and the :guilabel:`Audit` tab of the roles are seen and changed only by
  users with *Administration* set to :guilabel:`Settings`.
- A reader sees the lines of the companies they work in (selected in the company switcher), and the
  lines of the records that belong to no company. This also applies to administrators.
- Nobody can change or delete a line, administrators included. The lines only leave the log at the
  end of their retention.

.. _access-roles/audit-retention:

How long the lines are kept
===========================

Once a day, the lines that are older than their retention are deleted:

- The lines of a model are kept for the **longest** :guilabel:`Retention (days)` of all the
  settings of that model: its rule for everyone, archived or not, and the lines of every role on
  it, archived roles included. If one of them says `0`, the lines of the model are kept forever.
- The retention applies to all the lines of the model, whichever setting logged them.
- The lines of a model that no setting names any more (its rule and its role lines deleted) are
  kept for 365 days.

.. example::
   The rule for everyone on `Contact` keeps its lines 90 days, and the line of the `Temporary
   staff` role on `Contact` 730 days: all the contact lines are kept 730 days. Set the line of
   another role on `Contact` to `0`, and they are all kept forever.

.. _access-roles/audit-limits:

What the log does not record
============================

.. important::
   - **Changes made outside the application** are not seen: a change written directly in the
     database with a database tool leaves no line. Neither do the records that the database deletes,
     or the links it empties, on its own when another record is deleted.
   - **Computed values**, such as totals, are not logged when they change because other values
     changed, on the same record or on another one. For example, the total of an order changes when
     one of its lines changes: log the lines to follow it.
   - **A field of a linked record is logged on that record's model.** For example, the name and the
     e-mail address of a user are stored on their contact: their changes are logged on the contacts,
     and need a rule or a role line on the contacts, not only on the users.
   - **A creation logs every value the new record got**, the default values included, not only the
     values the user typed. Empty values are left out.
   - **A Modify line names no record**: it shows the :guilabel:`Record ID`. The name of the record
     is on its :guilabel:`Create` and :guilabel:`Delete` lines.
   - **The log protects against changes in the application, not against the database owner.** A
     person with direct access to the database can change or delete lines, and uninstalling the
     Access Management module deletes the whole log.

.. seealso::
   - :doc:`roles_and_users`
   - :doc:`why_cant_they_see_it`
