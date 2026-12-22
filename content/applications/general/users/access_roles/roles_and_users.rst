=================
Roles and members
=================

This page explains how to create a role, which groups its members get, how parent roles work, and
how to give roles to users. Only users with the *Administration* access right set to
:guilabel:`Settings` can do this.

.. _access-roles/create:

Create a role
=============

Go to :menuselection:`Settings --> Users & Companies --> Roles` and click :guilabel:`New`. Fill
in:

- :guilabel:`Name`: the name of the job, for example `Salesperson`. Users see it in the error
  messages of the restrictions.
- :guilabel:`Parent Role`: a role this one builds on (see :ref:`access-roles/parents`).
- :guilabel:`Default for New Users`: give this role to the internal users created without a role
  (see :ref:`access-roles/default-role`).
- :guilabel:`Description`: an internal note.

The smart buttons at the top show the :guilabel:`Members` of the role (click it to open them), and
the number of :guilabel:`Restrictions` in effect: the menu, model, field, button, action and login
lines of the role, and those it inherits from its parent roles.

The form holds one tab per kind of setting:

- :guilabel:`Groups`: the groups the members get (below);
- :guilabel:`Menus`, :guilabel:`Buttons` and :guilabel:`Actions`: see
  :doc:`menus_buttons_actions`;
- :guilabel:`Models`: see :doc:`models_and_records`;
- :guilabel:`Fields`: see :doc:`fields`;
- :guilabel:`Login`: see :doc:`login_rules`;
- :guilabel:`Audit`: the models whose changes by the members are logged (see :doc:`audit_log`);
- :guilabel:`Resources`: the restricted records whose list holds this role (read only, see
  :doc:`restricted_records`);
- :guilabel:`Members`: the users who have the role.

.. screenshot:: general-access-roles-role-form-groups
   :menu: Settings ‣ Users & Companies ‣ Roles ‣ (a role)
   :shows: The form of a child role with Name, Parent Role (and the grey note under it), Default
      for New Users, Description, the Members and Restrictions smart buttons, and the Groups tab
      open with Groups, Excluded Groups, Inherited groups and Effective Groups.
   :highlight: The Groups and Excluded Groups fields (red frame).
   :data: Role "Sales Assistant", parent "Salesperson" (which gives "Sales / User: Own Documents
      Only" and "Contact Creation"), no own group, Excluded Groups "Contact Creation".
   :notes: English UI, light theme, 1440px width, crop to the form sheet.

.. _access-roles/groups:

Groups of the role
==================

The :guilabel:`Groups` tab says: *Members get exactly these groups, plus groups the system grants
automatically.*

- :guilabel:`Groups`: the access groups of the role, for example `Sales / User: Own Documents
  Only`. The groups they imply are given too.
- :guilabel:`Excluded Groups`: groups inherited from the parent role that this role removes.
- :guilabel:`Inherited groups` (with a parent role, read only): the effective groups of the parent
  role that this role keeps.
- :guilabel:`Effective Groups` (read only): what the role gives in the end.

When the effective groups include *Administration* set to :guilabel:`Settings`, the tab shows the
warning *Members of this role are administrators: the restrictions of this role do not apply to
them.*

When the role is saved, it is checked that:

- the role grants at most one user type (for example, not both internal user and portal);
- a role with members grants the :guilabel:`Internal User` group, directly or through another
  group (most application groups imply it);
- only internal users are members: portal and public users cannot have a role;
- a role is not its own parent, directly or through other roles.

.. _access-roles/members:

Give roles to users
===================

Give a role from either side:

- on the role, in the :guilabel:`Members` tab: add the users. The tab says *Changes apply to all
  members when saved*;
- on the user, in :menuselection:`Settings --> Users & Companies --> Users`: open the user, and in
  the :guilabel:`Access Rights` tab fill in :guilabel:`Access Roles`.

Once a user has an active role, their groups are those of their roles:

- the groups of all their roles are added together, with the groups these imply;
- the groups the system grants automatically are kept (see :ref:`access-roles/automatic-groups`);
- the groups that follow the user's own settings stay as they are: the multi-company group, which
  follows the :guilabel:`Allowed Companies` of the user, and the group that follows how the user
  handles their notifications.

The :guilabel:`Access Rights` tab of the user then shows *Groups are managed by the roles of this
user.*, and the group fields of the tab are read only. Changing the groups of such a user in
another way (an import, the user list, the users of a group form) is refused with the message
*The groups of these users are managed by their access roles, change the roles instead*. To give
a user another group, change their roles, or the groups of the role.

Changing a role (its groups, its parent, its members, archiving it) applies to all its members, and
to the members of its child roles, when it is saved.

.. note::
   - The roles cannot remove *Administration* set to :guilabel:`Settings` from the administrator
     who changes them, nor from the last active administrator: the change is refused.
   - When the last role of a user is removed, or all their roles are archived, the user keeps the
     groups they have at that moment. Their groups can then be changed by hand again.
   - A user with the *Administration* access right set to :guilabel:`Access Rights` but not to
     :guilabel:`Settings` cannot give roles.

.. _access-roles/automatic-groups:

Automatic groups
----------------

Some features grant a group to a user as part of their work, for example when the user becomes
the time off approver of an employee. For a user with a role, such a group is recorded in the
:guilabel:`Automatic groups` field of the user form (read only): *Groups granted by the system for
this user's work (not by a role).*

The automatic groups are kept when the groups of the roles are applied again. When the system
removes such a group, it leaves the list. Removing an automatic group by hand is refused like any
other manual group change. When a user gets their first role, or loses their last one, the list is
emptied.

.. _access-roles/default-role:

Default role for new users
==========================

Tick :guilabel:`Default for New Users` on a role to give it to new users:

  *New internal users created without a role (a duplicated user too) get this role, and their
  groups come from the role: the groups of the user template and the groups ticked at creation are
  replaced. Not applied to portal users, administrators, users created by module data, or users
  turned internal later.*

- The groups of the :ref:`Default Access Rights <users/default-access-rights>` template, and the
  groups ticked on the form of the new user, are replaced by the groups of the role.
- A default role must grant the :guilabel:`Internal User` group and must not grant
  *Administration* set to :guilabel:`Settings`; otherwise it cannot be saved as default.
- When several active roles are default, a new user gets all of them. An archived default role is
  not given.
- The users that existed before the role became default keep their roles.
- A duplicated role is not a default role.

Use the :guilabel:`Default for New Users` filter of the role list to find the default roles.

.. _access-roles/parents:

Parent roles
============

A role with a :guilabel:`Parent Role` inherits its groups and its restrictions. The form says:
*Inherits groups and restrictions from the parent; lines below override the parent for the same
menu, model or field.* A typical chain:

- `Employee`: the basic groups every internal user needs, and the restrictions that apply to
  everybody;
- `Salesperson`, child of `Employee`: adds `Sales / User: Own Documents Only`, hides the cost of
  products;
- `Sales Manager`, child of `Salesperson`: adds `Sales / Administrator`, and lifts the hidden cost
  with a field line of mode :guilabel:`No Restriction`.

On each tab of a child role, the :guilabel:`Inherited from the parent roles` list shows the lines
of the parent roles that are still in effect for it, with the role they come from. A line of the
child role on the same menu, model, field, button or action replaces the parent's line, and is
ticked in the :guilabel:`Overrides parent` column. The rules are explained in
:ref:`access-roles/combine`.

.. tip::
   A line replaces the parent's line **as a whole**. When a child role adds a line on a model that
   its parent already restricts, repeat the settings of the parent's line that must stay: the
   model line shows a warning listing the settings of the parent line that no longer apply.

The :guilabel:`Parent Role` grouping of the role list shows the roles under their parent.

Archive, duplicate and delete a role
====================================

- **Archive** a role that is no longer used (:icon:`fa-cog` :guilabel:`Actions` menu -->
  :guilabel:`Archive`). Its members lose its restrictions and the groups it gave them; a member
  for whom it was the only active role keeps the groups they have. Its child roles still inherit
  from it. A role on the list of a restricted record keeps that record restricted while it
  is archived, and is shown there with *(archived)*.
- **Duplicate** a role to start a similar one: the copy gets all the lines, but no member, and is
  not a default role.
- **Delete** a role only when nothing refers to it. A role that is on the list of a restricted
  record cannot be deleted: the message names the records. A role with child roles cannot be
  deleted either.

.. seealso::
   - :doc:`../access_rights`
   - :ref:`access-roles/combine`
   - :doc:`audit_log`
