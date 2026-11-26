========
Time off
========

When the *Time Off* application is installed, the planning takes the time off and the public
holidays of the employees into account. The link is installed automatically with both applications.

In the planner
==============

- Validated time off, pending time off requests and public holidays are shaded behind the shifts of
  the employee, with the name of the time off type (or :guilabel:`Time off` when the user may not
  read the type, and :guilabel:`Public holiday`). The people who work with flexible hours get no
  shading;
- a shift that overlaps a validated time off of its employee, or a public holiday that applies to
  them, carries the :guilabel:`Time Off` warning, on the plan layer as well as on the actual layer.
  The :guilabel:`On time off` filter of the search bar lists these shifts;
- nothing is unassigned or changed: the warning is the only effect.

Rotation patterns skip the days of time off when they generate shifts (see :ref:`planning/rotations`).

Time off approved after the publication
=======================================

When a time off is validated, or a public holiday is added, after shifts were planned and
published, the planner who published them receives **one** summary notification, :guilabel:`Time off
overlaps published shifts`, with the people and the shifts concerned, and the reminder that the
shifts have not been changed. Each of the shifts shows, in the :guilabel:`Time off notices` list at
the bottom of its form (visible to the planners only), the date of the notice, its
:guilabel:`Kind` (:guilabel:`Time off` or :guilabel:`Public holiday`), the name, and the dates
:guilabel:`Off From` and :guilabel:`Off Until`.

On the shift start board
========================

People whose validated time off, or public holiday, covers the whole window of a
:doc:`shift session <shift_sessions>` are not listed as :guilabel:`Free now`. A time off over a part
of the window leaves the person in the list: if they are called in, the shift carries the
:guilabel:`Time Off` warning. Pending requests do not count.
