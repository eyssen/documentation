========
Time off
========

When the *Time Off* application is installed, the planning takes the time off and the public
holidays of the employees into account. The link is installed automatically with both applications.

In the planner
==============

- Validated time off, pending time off requests and public holidays are shaded behind the shifts of
  the employee, with the name of the time off type (or :guilabel:`Time off` when the user may not
  read the type, and :guilabel:`Public holiday`);
- a shift that overlaps a validated time off of its employee, or a public holiday that applies to
  them, carries the :guilabel:`Time Off` warning, on the plan layer as well as on the actual layer.
  The :guilabel:`On time off` filter of the search bar lists these shifts;
- nothing is unassigned or changed: the warning is the only effect.

When shifts are generated from :doc:`rotation patterns <rotation>`, a shift that the person's own
validated time off covers in full is not created; pending requests do not count. Public holidays
follow the :guilabel:`Public Holidays` setting of the pattern instead.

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

People on a rotation pattern
============================

While a person is on a rotation pattern, the shifts of the pattern are their working time in the
*Time Off* application too, instead of their working schedule:

- a day of time off covers the shifts that start on that day, whole: a day off on a night shift
  runs to the end of the shift, the next morning, and the calendar shows it on both dates. A day
  without a shift (a rest day) costs nothing;
- a half day is the first or the second half of the hours of that day's shifts;
- the hours of a day, used to turn days into hours, are the average hours of a worked day of the
  pattern;
- in the calendars of the *Time Off* application, the rest days of the person are greyed instead
  of the weekends;
- a public holiday is a day off when the pattern skips public holidays. When the pattern generates
  shifts on public holidays, it is a working day, and time off on it costs.

A request that is already validated keeps its duration when the pattern or the person's rotation
changes later. People who work with flexible hours keep the usual rules. See
:ref:`planning/rotation-working-time`.

Hour quota
==========

A validated time off lowers the hours due in the :doc:`hour quota <hour_quota>` period it falls
in, by its hours as the *Time Off* application counts them.
