.. _planning/rotations:

=================
Rotation patterns
=================

A rotation pattern repeats a cycle of shifts and rest days, for example two day shifts, two night
shifts and four days off. Planners put people on a pattern and then generate their shifts for many
weeks at once, instead of drawing them one by one. While a person is on a pattern, its shifts are
also their working time in the other applications (see
:ref:`planning/rotation-working-time`).

Rotation patterns and the people on them are managed by the planners. Shift leaders read the
rotations of the people of the workplaces they lead, on the employee form, but change nothing.

Create a pattern
================

Go to :menuselection:`Planning --> Configuration --> Rotation patterns`, click :guilabel:`New`,
and fill in:

- :guilabel:`Name` (e.g., `Two days, two nights, four off`);
- :guilabel:`Cycle Length`: the number of days after which the pattern repeats (1 to 366);
- :guilabel:`Day 1 of the Cycle`: the calendar day that is day 1 of the cycle for a person without
  offset;
- :guilabel:`Public Holidays`: :guilabel:`Generate shifts` keeps the shifts of the pattern on
  public holidays, :guilabel:`Skip the day` leaves them out;
- :guilabel:`Company`, when several companies are used. Leave it empty to share the pattern between
  all companies.

The :guilabel:`Shifts` tab shows the cycle as a grid, one column per day (:guilabel:`Day 1`,
:guilabel:`Day 2`, and so on):

- click :guilabel:`Add shift` under a day and pick a shift type in the list (type to search). A day
  can hold several shifts, as long as they do not overlap;
- remove a shift with the :icon:`fa-times` (:guilabel:`Remove`) button of its chip;
- a day without a shift shows :guilabel:`Rest`;
- a shift of a standby shift type is marked :guilabel:`Standby`;
- when the cycle is made shorter, the shifts of the days beyond it are listed in a last column,
  :guilabel:`Outside the cycle`, so that you can remove them.

The cycle repeats without a break: a night shift on the last day may run into the morning of day 1
of the next cycle, so it must not overlap a shift of day 1.

Under the grid, the :guilabel:`Hours per Week` (the counted hours of one cycle, brought to a week),
the :guilabel:`Work Days` and the :guilabel:`Rest Days` of the cycle are computed.

Archive a pattern that is no longer used. A pattern with people on it cannot be deleted.

.. screenshot:: services-planning-rotation-pattern-form
   :menu: Planning ‣ Configuration ‣ Rotation patterns ‣ (open a pattern)
   :shows: A rotation pattern form with an eight-day cycle, "Day 1 of the Cycle", "Public Holidays", and the Shifts tab as a day grid: two days with "Day", two days with "Night", four days showing "Rest", the "Add shift" links, and the summary "Hours per Week", "Work Days", "Rest Days" under the grid.
   :highlight: The day grid and one "Add shift" link (red frames).
   :data: Pattern "Two days, two nights, four off", shift types "Day" (06:00, 12 hours) and "Night" (18:00, 12 hours).
   :notes: English UI, light theme, 1440px width, crop to the form.

People on a pattern
===================

In the :guilabel:`People` tab of the pattern, add a line per person:

- :guilabel:`Workplace`: where the generated shifts take place. Choose it first: it decides the
  company the employee and the role are offered in;
- :guilabel:`Employee`;
- :guilabel:`Role`: leave it empty to let each shift take the role of its shift type or of the
  employee;
- :guilabel:`From` and :guilabel:`To`: the first and the last day on the pattern. Leave
  :guilabel:`To` empty for no end;
- :guilabel:`Offset`: the number of days the person's cycle starts after day 1 (from 0 to the cycle
  length minus one). People on the same pattern with different offsets form crews that take turns;
- :guilabel:`Generated Until` (read only): the last day whose shifts were generated for the person,
  within their :guilabel:`From` and :guilabel:`To` dates.

:guilabel:`Add several people` adds a list of :guilabel:`Employees` at once, with the same
:guilabel:`Workplace`, :guilabel:`Role`, :guilabel:`From`, :guilabel:`To` and :guilabel:`Offset`.

A person is on one pattern at a time: the periods of two patterns of the same person cannot
overlap. Once shifts were generated for a person, the employee and the pattern of the line cannot
be changed any more; end the line with a :guilabel:`To` date and add a new one.

The patterns of a person are also listed on the employee form, in the :guilabel:`Work Information`
tab, under :guilabel:`Rotation patterns`.

:menuselection:`Planning --> Configuration --> Rotation people` lists everybody on a pattern, across
the patterns, with the same columns and the :guilabel:`Pattern`. Lines can be added and changed
there too. The filters :guilabel:`Current`, :guilabel:`Ended` and :guilabel:`Generated from an older
version` and the groupings by :guilabel:`Pattern`, :guilabel:`Employee` and :guilabel:`Workplace`
are available.

Generate the shifts
===================

Open the :guilabel:`Generate from patterns` window in one of two ways:

- click :guilabel:`Generate…` on a pattern: the window is limited to that pattern;
- click :guilabel:`Generate from patterns` in the toolbar of the :doc:`Planner <planner>`: the
  :guilabel:`Until` day is the last day of the visible period (or today, for a past period).

In the window, set:

- :guilabel:`Until`: the last day to generate (at most a year ahead). Opened from a pattern, it is
  four weeks ahead;
- :guilabel:`Patterns`: leave it empty for all active patterns;
- :guilabel:`Employees`: leave it empty for everybody on the chosen patterns.

:guilabel:`Continues From` tells the first day that will be generated: for each person, the day
after their last generated day, never before today. The counters show the :guilabel:`Shifts to
create`, the :guilabel:`Shifts skipped for time off`, the :guilabel:`Shifts skipped for public
holidays` and the :guilabel:`Days already generated`. :guilabel:`Shifts that cannot be created`
appears with the reasons when something stands in the way, for example an archived employee,
workplace, role or shift type.

Click :guilabel:`Generate` to confirm (the button is shown when there is something to create). The
new shifts are drafts of the plan layer: check them and
:ref:`publish <planning/publish>` them as any other shift. The :guilabel:`Generated from a pattern`
filter of the planner lists them.

.. note::
   One run of the window creates at most 30,000 shifts. When the selection would create more, the
   window says so and :guilabel:`Generate` is not shown: choose fewer patterns or people, an
   earlier :guilabel:`Until` day, or switch the automatic generation on (below). The same limit
   applies to :guilabel:`Regenerate from…`.

What is skipped
---------------

- A shift that the person's own **validated** time off covers in full is not created. Pending
  requests do not count. See :doc:`time_off`.
- On public holidays, the pattern decides: with :guilabel:`Skip the day`, the shifts that start on
  a public holiday are not created; with :guilabel:`Generate shifts`, they are created (and carry
  the :guilabel:`Time Off` warning with the **Time Off** application).
- Shifts are never generated in the past, and a day already generated is not generated again.

Generate automatically
----------------------

In :ref:`the settings <planning/settings>`, :guilabel:`Generate rotations ahead` sets a number of
weeks for the company (0 to 52, default 0). With a value above 0, the draft shifts of the rotation
patterns are generated every day that many weeks ahead, without anybody opening the window. 0
switches it off.

Change a pattern or a person
============================

Generating always continues after the last generated day: a change of the pattern (its cycle, its
first day, its shifts, or the times of their shift types) or of a person's line (offset, workplace,
role) does not rebuild the shifts already generated ahead. The pattern then shows a warning, and the
person is listed by the :guilabel:`Generated from an older version` filter of
:menuselection:`Rotation people`.

To rebuild them, click :guilabel:`Regenerate from…` on the warning of the pattern, or select people
in :menuselection:`Rotation people` and click :guilabel:`Regenerate from…`. Choose the
:guilabel:`People` and the first day to rebuild (:guilabel:`From`, not before today). The window
shows:

- :guilabel:`Days rebuilt`: the days rebuilt from the current pattern, up to the last generated day;
- :guilabel:`Days left alone`: days with a shift that was changed by hand or published since it was
  generated. They are kept as they are;
- :guilabel:`Emptied days coming back`: days whose generated shifts were deleted by hand, which get
  them again;
- :guilabel:`Shifts to create`.

Click :guilabel:`Regenerate` to confirm.

When the :guilabel:`From` or :guilabel:`To` date of a person changes, or a line is deleted, the
generated drafts that fall outside the new period from today on, and are still as generated, are
deleted. Every other shift (changed, published or in the past) stays in the plan as an ordinary
shift.

.. _planning/rotation-working-time:

A rotation is the working time of its people
============================================

While a person is on a pattern (between :guilabel:`From` and :guilabel:`To`), the work and on-duty
shifts of the pattern are their working time, instead of the lines of their working schedule. A
standby shift is not working time. A shift over midnight is one piece of working time on the day it
starts, when its shift type counts on the start day.

What follows the rotation:

- **Planner**: the :guilabel:`Not working` shading behind the row, the contractual hours next to
  the name, and the :guilabel:`Outside Working Time` warning (see :doc:`planner`);
- **Time Off**: the duration of a request, its dates (a day off on a night shift runs to the next
  morning), the hours per day, and the rest days greyed in the calendar (see :doc:`time_off`);
- **Attendances**: the expected hours, the extra hours and the automatic check-out follow the
  shifts; the attendance of a night shift belongs to the day the shift starts;
- **Work entries**, where they are used: they are made from the shifts. A public holiday on the
  start of a shift applies to the whole shift.

On the other days, and for people who are not on a pattern, the working schedule applies as
before. People who work with flexible hours, or without a working schedule, keep their working time:
a rotation does not change it.
