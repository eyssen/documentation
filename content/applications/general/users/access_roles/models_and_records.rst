==================
Models and records
==================

The :guilabel:`Models` tab of a role restricts what its members may do with the records of a
model (a kind of document, such as *Sales Order* or *Task*): which operations they may run, which
records they reach, and which tools of the lists and forms they may use. The tab says: *Enforced
on the server for every access path.*

Add one line per model: click :guilabel:`Add a line`, choose the :guilabel:`Model`, and set the
options below. A role has one line per model.

.. screenshot:: general-access-roles-model-line
   :menu: Settings ‣ Users & Companies ‣ Roles ‣ (a role) ‣ Models tab ‣ (a line)
   :shows: The dialog of a model line with the groups "Denied operations", "Record filter applies
      to", "Switched off" and "Hidden in the search", and the Record Filter editor under them.
   :highlight: The "Record filter applies to" group and the Record Filter (red frame).
   :data: Model "Task", Filter Write and Filter Delete ticked, Filter Read and Filter Create not
      ticked, Record Filter "Assignees contains the current user".
   :notes: English UI, light theme, 1440px width, crop to the dialog.

.. _access-roles/denied-operations:

Denied operations
=================

- :guilabel:`Deny Read`, :guilabel:`Deny Create`, :guilabel:`Deny Write`, :guilabel:`Deny
  Delete`: the members cannot read, create, change or delete any record of the model. The
  refusal message ends with *This operation is restricted by the role(s):* and the names of the
  roles.

A denied read also hides the menus that open the model, and the menu folders left empty.

The operations on the models the system needs to work cannot be denied: users, contacts,
companies, menus, models and fields, saved filters, messages and the roles themselves. Saving
such a line shows *Operations on … cannot be denied because the system needs it to work.* A
record filter on these models is allowed, except on the menus: hide menus with the
:guilabel:`Menus` tab (see :doc:`menus_buttons_actions`).

.. _access-roles/record-filters:

Record filters
==============

A :guilabel:`Record Filter` keeps only the records matching a condition: *Domain the records must
match, evaluated like a record rule (user, company_ids, company_id and time are available).
Empty: no filter.*

The filter is added to the record rules of the groups of the user: a record must pass both. It
never shows records the groups do not allow. Several roles of the same user with a filter on the
same model apply together (see :ref:`access-roles/combine`). A filter on a model also applies to
the models built on it, for example a filter on *Product* to the *Product Variant* records of
these products.

Under :guilabel:`Record filter applies to`, choose the operations the filter limits. All four are
ticked by default:

- :guilabel:`Filter Read`: the members see only the matching records;
- :guilabel:`Filter Create`: they can only create records that match;
- :guilabel:`Filter Write`: they can only change the matching records;
- :guilabel:`Filter Delete`: they can only delete the matching records.

Build the condition with the editor. A condition on the current user, such as "the user is among the
assignees", is typed in the :guilabel:`# Code editor` of the filter, shown in :ref:`developer mode
<developer-mode>`, for example `[('user_ids', 'in', [user.id])]`. The editor checks such a filter
and counts the matching records with the values of the user who edits the role. A filter that is not
a valid condition of the model cannot be saved (*Invalid record filter on …*). A filter that cannot
be applied for a user hides every record of the model from that user.

.. note::
   *Related fields may still show the name of a filtered record*: a document the member may read
   still shows, for example, the name of a customer the filter hides.

.. example::
   Project users read every task of their projects, but change and delete only the tasks they are
   assigned to. On the role, add a line on the model `Task`, enter the record filter
   `[('user_ids', 'in', [user.id])]` (assignees include the current user), tick :guilabel:`Filter
   Write` and :guilabel:`Filter Delete`, and untick :guilabel:`Filter Read` and :guilabel:`Filter
   Create`.

.. _access-roles/list-only:

Hide from lists only
--------------------

With :guilabel:`Hide from Lists Only` ticked:

  *The filter is not a permission: the records can still be opened from a link or another
  document; they only leave the lists, searches, dropdowns and groupings of this model. Hiding,
  not forbidding. Searches through the API and exports of all the records are narrowed too; an
  action run on all the records of a list ("select all"), mentions and the chat search may still
  include them.*

The :guilabel:`Filter Read` to :guilabel:`Filter Delete` options are not used then. Use it to keep
the lists short, never to protect data.

.. example::
   Salespeople should only find the products that can be sold. Add a line on `Product` and a line
   on `Product Variant`, enter on both the record filter "Sales is set", and tick
   :guilabel:`Hide from Lists Only`. The other products leave the product lists and dropdowns of
   the members, but an existing document that holds one still shows and opens it.

   A list filter applies to the model of its line only, unlike a record filter: this is why the
   example needs a line on each of the two models.

.. _access-roles/switches:

Switched-off features
=====================

The :guilabel:`Switched off` options remove a feature for the members, on the records of the
model. The tab says: *Export, import, duplicate, archive and the chatter are switched off for calls
of the web client and of the external API.*

- :guilabel:`No Export`: the :guilabel:`Export` action of the lists and the download button of
  the pivot view leave the screen, and an export is refused (*You cannot export records of …*).
- :guilabel:`No Import`: the import leaves the lists and an import is refused.
- :guilabel:`No Duplicate`: :guilabel:`Duplicate` leaves the forms and lists, and duplicating is
  refused.
- :guilabel:`No Archive`: the field that archives the records becomes read-only, so archiving and
  restoring are refused. On a model that cannot be archived, the line warns: *This model has no
  active field: the archive switch does nothing.*
- :guilabel:`No Chatter`: the chatter leaves the form, and posting messages and notes, adding
  attachments and adding followers are refused (*You cannot use the chatter of …*).

A line with only switches, without a denied operation or a filter, is a restriction too.

.. important::
   What the switches do **not** cover, as the tab states: *a switch is not secrecy, the records
   and their messages stay readable; the same effect may be reachable another way (a copy built by
   hand, a button or wizard of the model that archives, a message created through another model);
   the name of a related record can still be exported; the pivot download is only hidden;
   activities stay available.*

.. _access-roles/search-hiding:

Custom filters and groupings
============================

Under :guilabel:`Hidden in the search`:

- :guilabel:`Hide Custom Filter`: *"Add Custom Filter" and the editing of the conditions of a
  filter are left out of the search of this model.*
- :guilabel:`Hide Custom Group`: *"Add Custom Group" is left out of the search of this model.*

Both are *hiding, not forbidding: the filters and groupings of the view and the favourites stay.*
A link, the external API or the search tools of other installed modules can still filter or group
by any field. To keep a field out of the searches, hide the field itself (see :doc:`fields`).

.. note::
   *A user whose role only hides things is still a member of the role: the rules for every member
   (its sign-in rules, the client calls limited for all members) still apply.*

Warnings of a line
==================

A line that does less than expected shows a :icon:`fa-exclamation-triangle` icon in the
:guilabel:`Warnings` column, and the text in its dialog. For example:

- the archive switch on a model that cannot be archived;
- a line of a child role that replaces the line of its parent on the same model, and drops some
  of its settings: *This line replaces the line of the parent role … these settings of that line
  no longer apply: …* Tick these settings again on the child's line to keep them.

.. example::
   The customer list must not leave the company through exports. Contacts are needed by the system,
   so their deletion cannot be denied, but their export can be switched off: add a line on
   `Contact` with :guilabel:`No Export` and :guilabel:`No Import` ticked.

.. seealso::
   - :doc:`fields`
   - :ref:`access-roles/combine`
