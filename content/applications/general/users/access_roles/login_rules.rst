===========
Login rules
===========

The :guilabel:`Login` tab of a role limits where and when its members may sign in: from some
networks only, during some periods of the week only, or both. The tab says: *Checked at login and
on every request, also for API keys and the external API. Outside the allowed networks or periods
the user is signed out.*

Login rules never apply to administrators.

.. _access-roles/seen-address:

Check the address the server sees
=================================

Before adding a network rule, look at :guilabel:`The server sees your address as` at the top of the
tab. It shows the address of your own computer as the server receives it:

  *If this is not your real address, the proxy settings of the server are wrong and network rules
  would lock members out.*

If the address shown is the address of a proxy or a load balancer (often the same internal address
for every user), ask the person who runs the server to correct the proxy settings before you add
network rules.

.. _access-roles/login-lines:

Add login rules
===============

Add one line per network or per period. Fill in:

- :guilabel:`Kind`: :guilabel:`Network` or :guilabel:`Period`.
- :guilabel:`Mode`:

  - :guilabel:`Allowed`: *the member may sign in from this network or in this period.*
  - :guilabel:`No Restriction`: *the role does not limit this kind, also not the kind its parent
    role limits.* Such a line holds no network and no period.

- :guilabel:`Network` (:guilabel:`Network` lines): *A network such as 192.168.1.0/24 or
  2001:db8::/32, or a single address.*
- :guilabel:`Day of Week`, :guilabel:`From`, :guilabel:`To` and :guilabel:`Timezone`
  (:guilabel:`Period` lines): the day and the hours, in the time zone of the line. The time zone of
  a new line is the time zone of the administrator who adds it. *A period does not cross midnight:
  a night shift is two lines.*
- :guilabel:`Note`: a free text, for example the name of the site.

How the lines are read:

- The lines of the same kind add up: the member may sign in from **any** of the allowed networks,
  and during **any** of the allowed periods.
- With lines of both kinds, the member must be in an allowed network **and** in an allowed period.
- A role cannot both allow and lift (:guilabel:`No Restriction`) the same kind.
- A child role that has lines of a kind replaces all the lines of that kind of its parent roles.
  A child role without lines of a kind keeps those of its parent.
- A user with several roles must meet the login rules of **every** role.

.. screenshot:: general-access-roles-login-tab
   :menu: Settings ‣ Users & Companies ‣ Roles ‣ (a role) ‣ Login tab
   :shows: The Login tab with the two notes, "The server sees your address as" with an address, and
      four lines: one Network line and three Period lines with Day of Week, From, To and Timezone.
   :highlight: "The server sees your address as" (red frame).
   :data: Role "Shop staff": Network 203.0.113.0/24 (Note "Shop"), Periods Monday to Wednesday
      08:00-18:00, time zone of the company.
   :notes: English UI, light theme, 1440px width, crop to the tab.

What the members see
====================

- At sign-in, from a network or at a time their role does not allow, the login page shows *Your
  role … does not allow access from this network.* or *Your role … does not allow access at this
  time.*
- A member already signed in is signed out at their next request once they are outside the allowed
  networks or periods, for example when the period ends.
- An integration that signs in as a member, or uses their API key, is limited like the member.

.. important::
   Not covered, as the tab states: *administrators are never limited; scheduled jobs and incoming
   e-mail run without a user session; an integration that signs in as a member is limited like the
   member; the AI assistant's tools and the tokens of the MCP gateway are not checked; an open live
   connection receives notifications until its next message; on a server with several databases
   the external API is always refused for a member with a network rule.*

.. example::
   The shop staff may only work from the shop, during opening hours, Monday to Saturday from 08:00
   to 20:00. On the `Shop staff` role, add a :guilabel:`Network` line with the address range of the
   shop network, and six :guilabel:`Period` lines, one per day, from `08:00` to `20:00`, in the time
   zone of the shop. A cashier who also helps in the warehouse gets a second role: the rules of the
   `Shop staff` role still apply to them.

Test a login rule
=================

Before relying on a rule, check it with :doc:`why_cant_they_see_it`: choose the member, type their
address in :guilabel:`Client Address`, and click :guilabel:`Check`. The :guilabel:`Login` lines of
the result say whether the address is in an allowed network and whether the current time is in an
allowed period. Then sign in as a test member from inside and from outside the network.

.. tip::
   Administrators are never limited by login rules: if a network rule is wrong, an administrator
   can still sign in and correct it.

.. seealso::
   - :doc:`../2fa`
   - :ref:`access-roles/combine`
