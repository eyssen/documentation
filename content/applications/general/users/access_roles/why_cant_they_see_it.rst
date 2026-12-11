======================
Why can't they see it?
======================

When a user cannot see a menu, a record or a field, or a button refuses to work, the
:guilabel:`Why Can't They See It?` tool tells which role, which line, or which group of the system
is the reason. Only administrators can use it.

.. _access-roles/explain:

Explain the access of a user
============================

Go to :menuselection:`Settings --> Users & Companies --> Why Can't They See It?`, or open the user
and click :icon:`fa-search` :guilabel:`Effective Access` in the :guilabel:`Access Rights` tab
(this checks the user at once). Fill in:

- :guilabel:`User`: the internal user to explain.
- :guilabel:`Model` (optional): *Explain the access to this model: its operations, menus, fields,
  buttons and actions.* Without a model, the tool lists everything the roles of the user restrict.
- :guilabel:`Record ID` (with a model, optional): *Explain the access to this record of the
  model.* The ID is the number at the end of the address of the record in the browser.
- :guilabel:`Client Address` (optional): *The IP address the user signs in from; the network rules
  are judged for it.*

Click :guilabel:`Check`. The tool *shows what the roles of the user restrict, the records limited
to roles whose documents it may not use, and whether the groups or a record rule of the system are
the reason instead.* A bold line sums up the findings, for example `2 denied, 1 filtered, 3 hidden`.

.. screenshot:: general-access-roles-why-cant-they-see-it
   :menu: Settings ‣ Users & Companies ‣ Why Can't They See It?
   :shows: The dialog after Check, with User, Model and Record ID filled in, the summary line in
      bold, and the findings list with the columns Area, Verdict, Subject, Note, Core and Role.
   :highlight: The summary line and a "Filtered" finding (red frames).
   :data: User "a salesperson", Model "Sales Order", Record ID of an order delivered from a
      restricted warehouse; findings for Resource, Field and Button.
   :notes: English UI, light theme, 1440px width, crop to the dialog.

Read the findings
-----------------

Each line of the list is a finding:

- :guilabel:`Area`: :guilabel:`User`, :guilabel:`Login`, :guilabel:`Model`, :guilabel:`Record`,
  :guilabel:`Resource`, :guilabel:`Menu`, :guilabel:`Field`, :guilabel:`Button`,
  :guilabel:`Switch` or :guilabel:`Action`.
- :guilabel:`Verdict`:

  - :guilabel:`Denied`, :guilabel:`Filtered`, :guilabel:`Hidden` (in red): the user loses
    something;
  - :guilabel:`Read-only`, :guilabel:`Problem` (in orange): the user sees but cannot change, or a
    line does not work as intended;
  - :guilabel:`Lifted`, :guilabel:`Allowed`, :guilabel:`Info` (in grey): a parent line lifted by
    :guilabel:`No Restriction`, an access that passes, or a remark.

- :guilabel:`Subject` and :guilabel:`Note`: what the finding is about, and the details.
- :guilabel:`Core`: *The reason is the groups or the record rules of the system, not a role.* For
  such a finding, change the groups of the role, not its lines.
- :guilabel:`Role`: the role of the user the restriction comes through. The optional
  :guilabel:`Line Of` column shows the role that owns the line: the role itself, or one of its
  parents.

Click :icon:`fa-external-link` :guilabel:`Open Role` to open the role and correct the line, or
:icon:`fa-external-link` :guilabel:`Open Resource` to open the restricted record (a journal, a
warehouse...) behind a :guilabel:`Resource` finding.

.. important::
   Not covered, as the tool states: *conditions of a view (invisible, read-only), buttons hidden by
   the state of the record, the company selected in the company switcher (the record is checked
   with all companies of the user), the AI assistant and the MCP gateway. A network rule is judged
   only for the address typed here. Messages, activities and attachments have their own access
   check: the tool says when it refuses the record, not why.*

.. _access-roles/messages:

Messages the users see
======================

The refusals caused by a role name the role, so that the user can tell the administrator. The most
common are:

.. list-table::
   :header-rows: 1
   :widths: 55 45

   * - Message (beginning)
     - Cause
   * - *This operation is restricted by the role(s): …* (at the end of an access error)
     - A denied operation or a record filter of a model line.
   * - *You cannot export records of …* / *You cannot use the chatter of …*
     - A switched-off feature of a model line.
   * - *You cannot search, sort or group by the field …*
     - A hidden field.
   * - *You cannot change the field … of …*
     - A read-only field.
   * - *You cannot use the button … of …* / *You cannot use the action …*
     - A button or action line.
   * - *Your role … does not allow access from this network.* / *… at this time.*
     - A login rule.
   * - *You cannot create … for …: it is limited to certain roles.* / *You cannot change …: it
       belongs to …, which is limited to certain roles.*
     - A restricted record (journal, point of sale, project, warehouse, sales team).
   * - *The groups of these users are managed by their access roles, change the roles instead: …*
     - A manual change of the groups of a user who has a role.

.. _access-roles/testing:

Test a change
=============

The restrictions apply as soon as the role is saved, to all its members and the members of its
child roles. After a change:

#. Read the warnings of the lines you added (the :icon:`fa-exclamation-triangle` icon) and the
   :guilabel:`Effect` line of a restricted record.
#. Run :guilabel:`Why Can't They See It?` for one member of each role concerned, with the model you
   changed, and check that the findings match what you intended.
#. Sign in as a test user who has the same roles as a real member (administrators are never
   restricted, so do not test with an administrator account), and go through the daily work:
   open the menus, create, change and delete a document, print, export.
#. Check what the role lines do not cover: printed documents and e-mails for hidden fields, the
   menus that open a forbidden action, the buttons of a hidden-only action.
#. For a restricted record, check a user **without** any role too: such users lose its documents.
#. For a login rule, sign in from inside and from outside the allowed network, and check the
   address the server sees (see :ref:`access-roles/seen-address`).

.. seealso::
   - :doc:`../access_roles`
   - :doc:`roles_and_users`
