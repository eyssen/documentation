==================
Restricted records
==================

Some records can be limited to roles on their own form: **journals**, **points of sale**,
**projects**, **warehouses** and **sales teams**. Such a record gets an :guilabel:`Allowed Roles`
field. Once it holds roles, only the members of these roles keep the documents of the record: the
entries of a journal, the orders of a point of sale, the tasks of a project, the transfers of a
warehouse, the leads of a sales team.

The restriction of each kind of record is available once its application is installed together
with access roles (see :ref:`the installation <access-roles>`).

.. _access-roles/resource-rules:

How a restricted record works
=============================

- Keep :guilabel:`Allowed Roles` empty for no restriction.
- With roles on the list, the members of these roles, **and of their child roles**, keep the
  documents of the record.
- The members of other roles **and the users without any role** lose them: the documents leave
  their lists, reports and searches, and opening one is refused.
- Administrators and portal users are not restricted.
- The record itself stays readable for everybody, so that the documents that name it still open,
  but it leaves the lists, dropdowns and searches of the users who may not use it.
- Only administrators see and set :guilabel:`Allowed Roles`, also when they create or duplicate a
  record.
- A role on a list cannot be deleted; an archived role on a list is shown with *(archived)*, keeps
  the record restricted, and only lets in the members of its child roles.
- The followers of a document still get its notifications, and the reports show only the records
  a user may use, without a warning that others are left out.

.. caution::
   A list of roles also takes the documents away from every internal user who has no role yet.
   Before you fill in a list, give roles to all the users who need the record. The
   :guilabel:`Effect` line under the list counts the users: *With this list, … internal users keep
   its documents and … lose them (administrators not counted).*

Linked documents
----------------

Some documents are only *linked* to a restricted record: a sales order delivered from a restricted
warehouse, or a point of sale session posting to a restricted journal. They stay readable for the
other users, who may still leave messages, notes and activities on them, but only the listed roles
create, change, confirm, cancel or delete them. The refusals read:

- *You cannot create … for …: it is limited to certain roles. Choose another … on the document, or
  ask your administrator for such a role. You can read such documents, but only a user allowed on …
  can create or change them.*
- *You cannot change …: it belongs to …, which is limited to certain roles. You can read it, but
  only a user allowed on … can change it. Ask your administrator for such a role.*

.. _access-roles/resource-list-only:

Hide from lists only
--------------------

As soon as :guilabel:`Allowed Roles` holds a role, the :guilabel:`Hide from Lists Only` checkbox is
displayed next to it. It is unticked by default. With the box ticked, the restriction is lighter:

  *The record and its documents are left out of the lists and reports of the other users, but they
  can still open a document through a link or another document, and work with it. Otherwise they
  have no access to the documents at all.*

Use it to keep the lists of the users short, not to protect confidential documents. The
:guilabel:`Effect` line then counts the users who see the record in their lists: *With this list, …
internal users see it in their lists and … do not (administrators not counted).* The table of
documents described below is not displayed while the box is ticked.

.. note::
   - On a **point of sale**, only the point of sale itself is left out of the lists of the other
     users. They can still open its sessions, and its orders, payments and sessions stay in their
     lists and reports.
   - Only administrators see and set the checkbox. It is not copied when the record is duplicated.

.. _access-roles/coverage:

What a restriction applies to
-----------------------------

Under the list, the form of the record shows the table *Documents a restriction of this … applies
to*. Each row gives a :guilabel:`Model`, the :guilabel:`Field` that leads to the record, and
:guilabel:`Why` it is listed. The rows come in three sections:

- :guilabel:`Restricted documents`: the documents the users lose;
- :guilabel:`Readable, not modifiable for the others`: the linked documents;
- :guilabel:`Left out`: the documents that name the record but are not restricted, with the
  reason, such as *Needed by the system*, *Company-dependent setting*, *Wizard: temporary records*
  or *Switched off by an administrator (Resource Exceptions)*.

Read this table before you fill in the list: it is the exact list of what changes for the users who
lose the record.

.. screenshot:: general-access-roles-warehouse-allowed-roles
   :menu: Inventory ‣ Configuration ‣ Warehouse Management ‣ Warehouses ‣ (a warehouse)
   :shows: The warehouse form with the Allowed Roles group above the tabs (Allowed Roles, Effect and
      the grey text), and below the tabs the table of documents the restriction applies to, with
      its three sections.
   :highlight: The Allowed Roles field and the Effect line (red frame).
   :data: Warehouse "North", Allowed Roles "Storekeeper North"; Effect showing 3 users keeping
      and 12 losing the documents.
   :notes: English UI, light theme, 1440px width, full form, scrolled so the start of the table is
      visible.

.. _access-roles/resource-exceptions:

Resource exceptions
-------------------

To leave one kind of document out of the restriction, go to :menuselection:`Settings --> Users &
Companies --> Resource Exceptions` and add a line:

- :guilabel:`Model`: the kind of document;
- :guilabel:`Field`: *The field of the model pointing to the restricted record (e.g. journal_id),
  or the dotted path a companion module gives*, as the :guilabel:`Field` column of the table shows
  it.

Only a model and a field listed in the table of a restricted record can be added. The exception
applies to every record of that kind in the database; the row then moves to :guilabel:`Left out`.

.. _access-roles/journals:

Journals
========

Open the journal in :menuselection:`Accounting --> Configuration --> Journals`, and fill in
:guilabel:`Allowed Roles` in the :guilabel:`Advanced Settings` tab.

The members of other roles and the users without a role lose the journal entries, journal items,
payments, bank statements and analytic items of the journal, and the invoice analysis. The reports
then show only the journals a user may use. On the accounting dashboard, the card of a journal they
may not use shows *Limited to other roles* instead of its figures. A new entry or payment proposes
an allowed journal, and the payment registration offers only allowed journals.

The journals the companies use for exchange differences and cash basis taxes cannot be limited to
roles.

.. _access-roles/pos:

Points of sale
==============

Open the point of sale in :menuselection:`Point of Sale --> Configuration --> Point of Sales`, and
fill in the :guilabel:`Allowed Roles` setting (also available in :menuselection:`Point of Sale -->
Configuration --> Settings`, in the :guilabel:`Access` section, for the selected point of sale):

  *With roles, only their members may open this point of sale and see its documents; members of
  other roles and users without a role lose them, and reports then show only the points of sale a
  user may use. With the employee login (Point of Sale HR), the restriction applies to the user,
  not to the employee.*

The users who may not use it lose its sessions, orders, payments and the order analysis, and
opening a session is refused: *You cannot open a session of …: this point of sale is limited to
certain roles.*

A point of sale posts to journals. If one of them is limited to roles, the cashiers need a role
allowed on that journal too, otherwise *the point of sale posts to a journal limited to certain
roles* and the session does not open. The forms warn about it:

- on the point of sale: *This point of sale posts to journals limited to roles: … A cashier needs a
  role allowed on each of them, else the session does not open for him.*
- on the journal: *Points of sale post to this journal: … Their cashiers need a role allowed here,
  else their sessions do not open.*

.. _access-roles/projects:

Projects
========

Open the project (:menuselection:`Project --> Configuration --> Projects`), and fill in the
:guilabel:`Allowed Roles` tab.

The users who may not use the project lose its tasks, milestones, project updates and timesheets,
and the analyses built on them. The privacy setting of the project still applies on top. The
project stays readable, without its figures and its customer link, and only its allowed users may
change, duplicate, archive, delete or share it (*You cannot change, duplicate or delete the project
…*). A copy of the project keeps the list.

The sales orders, purchase orders, manufacturing orders and products naming the project are not
restricted: a salesperson who may not use the project still confirms an order creating a task in
it, but does not see the task.

.. important::
   Known limits, as the tab states: the ratings of its tasks stay visible in the ratings list; a
   user assigned to an activity of a hidden task still sees its summary; the totals stored on a
   parent task in an open project include the hours of its hidden sub-tasks; the status of the
   last update can still be found by searching on it.

.. _access-roles/warehouses:

Warehouses
==========

Open the warehouse in :menuselection:`Inventory --> Configuration --> Warehouse Management -->
Warehouses`, and fill in :guilabel:`Allowed Roles` above the tabs.

The users who may not use the warehouse lose its transfers, stock moves, stock, scraps,
replenishment rules and manufacturing orders; product quantities and inventory reports show only
the warehouses they may use. The warehouse, its locations, operation types and routes stay
readable.

The sales orders (also those with one line delivered from the warehouse), purchase orders and point
of sale sessions and orders that use the warehouse are linked documents: the others read them and
leave messages on them, but only the listed roles create, change, confirm, cancel or delete them.

.. _access-roles/example-warehouse:

Example: a warehouse for its storekeepers only
----------------------------------------------

The `North` warehouse is run by its own storekeepers. The other warehouse users must not see or
move its stock, and the salespeople must not sell from it.

#. Create the role `Storekeeper North`, with the group `Inventory / User` (as a child of
   `Employee`, for example). Add the storekeepers of the North warehouse as members.
#. Check that every user who must keep working with the warehouse (its storekeepers, the
   inventory manager, an accountant who posts its valuation) has a role, and that this role or one
   of its parents goes on the list.
#. Open the `North` warehouse, add `Storekeeper North` to :guilabel:`Allowed Roles`, and read the
   :guilabel:`Effect` line and the table of documents.

Then, for a salesperson whose roles are not on the list:

- They still see and open the sales orders delivered from `North`, and can leave messages, notes
  and activities on them.
- They cannot create, change, confirm, cancel, copy or delete such an order, nor its lines: the
  refusal names the warehouse and tells them to choose another one, for example *You cannot create
  Sales Order for North: it is limited to certain roles. Choose another Warehouse on the document,
  or ask your administrator for such a role.*
- On a new quotation, `North` is no longer proposed: a salesperson whose own default warehouse is
  `North` must choose another one.
- The stock of `North` leaves the product quantities they see, and its deliveries leave their
  inventory lists.
- A salesperson without invoicing rights cannot invoice an order of `North`, and gets no message
  about it. The users who post, cancel or delete down payment invoices of its orders need the
  warehouse.

A buyer whose roles are not on the list reads the purchase orders of `North` the same way, but
cannot create or change them.

.. note::
   A transfer between two warehouses belongs to both, unless it goes through a transit location.

.. _access-roles/sales-teams:

Sales teams
===========

Open the team in :menuselection:`Sales --> Configuration --> Sales Teams`, and fill in the
:guilabel:`Allowed Roles` tab.

The users who may not use the team lose its leads and opportunities, sales orders and their lines,
and the sales and activity analyses; the reports show only the teams they may use. The team stays
readable, and its card shows no figure to them.

- The invoices of the team stay readable for the accountants, but only the listed roles post,
  change, credit or delete them.
- A member of the team who may not use it gets another team, or none, on their new documents.
- A user who may not use the team cannot delete it, nor give a lead, an order or an invoice to one
  of its salespersons.

.. seealso::
   - :doc:`roles_and_users`
   - :doc:`why_cant_they_see_it`
