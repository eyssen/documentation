:show-content:

.. _access-roles:

============
Access roles
============

An *access role* bundles everything a kind of user may and may not do in the database: the
:doc:`access groups <access_rights>` the users get, and the restrictions laid on top of these
groups. Instead of ticking groups on each user form, the administrator defines a role once, for
example `Salesperson` or `Storekeeper North`, and gives it to the users who do that job.

A role can:

- **own groups**: its members get exactly the groups of their roles, plus the groups the system
  grants automatically (see :doc:`access_roles/roles_and_users`);
- **inherit** the groups and the restrictions of a parent role, and add to them or lift them;
- **restrict models and records**: deny reading, creating, changing or deleting the records of a
  model, filter the records, switch off export, import, duplicate, archive and the chatter (see
  :doc:`access_roles/models_and_records`);
- **restrict fields**: hide a field, make it read-only (on every record or on the records matching
  a condition), narrow the records that can be selected in it (see :doc:`access_roles/fields`);
- **hide menus, buttons, actions and reports** (see :doc:`access_roles/menus_buttons_actions`);
- **limit the sign-in** to some networks and periods (see :doc:`access_roles/login_rules`);
- **log the changes** its members make on chosen models, administrators included (see
  :doc:`access_roles/audit_log`).

Some records can also be limited to roles on their own form: journals, points of sale, projects,
warehouses and sales teams. The users who are not on the list of such a record lose its documents
(see :doc:`access_roles/restricted_records`).

When a user cannot see or do something, the :guilabel:`Why Can't They See It?` tool tells why (see
:doc:`access_roles/why_cant_they_see_it`).

The audit log records who created, changed or deleted the records of the models you choose, with the
old and the new values, for everyone or for the members of a role (see
:doc:`access_roles/audit_log`).

.. important::
   - Only users with the *Administration* access right set to :guilabel:`Settings` see the roles,
     give them to users, and set the list of roles of a restricted record.
   - **Administrators are never restricted.** A user whose groups include *Administration* set to
     :guilabel:`Settings` gets the groups of their roles, but none of the restrictions of the roles,
     the restricted records and the login rules apply to them. The audit lines of their roles do
     apply: their changes are logged like those of the other members.
   - Roles never give more than the groups: the restrictions only take rights away from what the
     groups of the user allow. A record filter of a role is added to the record rules of the
     groups; it never opens records that the groups do not allow.

Install
=======

Go to :menuselection:`Settings --> Apps`, remove the :guilabel:`Apps` filter from the search bar,
search for `Access Management`, and install the module whose description reads *Roles with
inheritance that grant and remove access groups for users*.

The restriction of journals, points of sale, projects, warehouses and sales teams is installed
automatically with it when the matching application (Accounting or Invoicing, Point of Sale,
Project, Inventory, Sales or CRM) is installed.

.. note::
   If the installation of one of these parts stops with the message *Upgrade the module Access
   Management first*, upgrade `Access Management` in :menuselection:`Settings --> Apps` first,
   then start the installation again.

Once installed, the following menus are available in :menuselection:`Settings --> Users &
Companies`:

- :guilabel:`Roles`: create and edit the roles;
- :guilabel:`Why Can't They See It?`: explain the access of a user;
- :guilabel:`Resource Exceptions`: leave a kind of document out of the restriction of the
  journals, points of sale and the other restricted records;
- :menuselection:`Audit --> Log` and :menuselection:`Audit --> Audit Rules`: read the audit log and
  choose the models it records.

.. screenshot:: general-access-roles-role-list
   :menu: Settings ‣ Users & Companies ‣ Roles
   :shows: The list of roles with the columns Name, Parent Role, Default for New Users, User Count
      and Effective Restrictions; a few roles, one of them a child of another.
   :data: Roles "Employee" (default for new users), "Salesperson" (parent "Employee"), "Sales
      Manager" (parent "Salesperson"), "Storekeeper North" (parent "Employee").
   :notes: English UI, light theme, 1440px width, full window.

.. _access-roles/combine:

How the restrictions of roles combine
=====================================

Two rules decide what a user may do: the rule of the **parent roles** (along one chain of roles)
and the rule of **several roles** given to the same user.

Along the chain of parent roles
-------------------------------

A role is resolved from its top-most parent role down to the role itself:

- **Groups**: each role adds its :guilabel:`Groups` and removes its :guilabel:`Excluded Groups`
  from what its parent gives.
- **Lines** (menus, models, fields, buttons, actions): for the same menu, model, field, button or
  action, the line of the most specific role **replaces** the line of its parent roles as a whole,
  whatever its mode. A line with the mode :guilabel:`No Restriction` lifts the restriction of the
  parent for the members of the child role. A line that replaces a line of a parent role shows a
  tick in the :guilabel:`Overrides parent` column.
- **Login rules**: per kind (:guilabel:`Network` or :guilabel:`Period`), the lines of the most
  specific role that has lines of that kind replace all the lines of that kind of its parents.

Archiving a parent role does not change its child roles: they still inherit its groups and its
lines.

Between several roles of a user
-------------------------------

A user can have several roles. They receive the groups of all their roles (the union). For the
restrictions, the **stricter wins**:

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Restriction
     - Result for a user with several roles
   * - Hidden menu
     - Hidden if one role hides it.
   * - Denied operation on a model
     - Denied if one role denies it.
   * - Record filter
     - The filters of all the roles apply together: a record must match **every** filter.
   * - Switched-off export, import, duplicate, archive, chatter
     - Switched off if one role switches it off.
   * - Field
     - :guilabel:`Hidden` wins over :guilabel:`Read-only`, which wins over a read-only condition.
       The conditions of several roles add up: the field is read-only when one of them holds.
       :guilabel:`Selectable Records` of several roles apply together.
   * - Button, action, report
     - Forbidden if one role forbids it. An action hidden by one role (:guilabel:`Hidden Only`)
       and forbidden by another stays forbidden.
   * - Hidden custom filter or group, :guilabel:`No Create from the Field`
     - Hidden if one role hides it.
   * - Login rules
     - The rules of **every** role must hold.
   * - Restricted record (journal, warehouse...)
     - The user keeps its documents if one of their roles, or a parent of one of their roles, is
       on its list.

.. caution::
   Because record filters apply together, giving a second role to a user can make them see
   **fewer** records, not more. For example, two roles that each filter the leads on a different
   sales team leave no lead visible to a user who has both. Use a common parent role, or one role
   whose filter covers both cases.

When a user has a role and also one of its parent roles, the parent role is left out: the child
role already holds everything the parent gives, and its own lines (such as :guilabel:`No
Restriction`) apply. An archived role gives nothing to its own members: no group and no
restriction.

.. seealso::
   - :doc:`access_rights`
   - :doc:`access_roles/why_cant_they_see_it`

.. toctree::
   :titlesonly:

   access_roles/roles_and_users
   access_roles/models_and_records
   access_roles/fields
   access_roles/menus_buttons_actions
   access_roles/login_rules
   access_roles/restricted_records
   access_roles/why_cant_they_see_it
   access_roles/audit_log
