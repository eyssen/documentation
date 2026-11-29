=======
Planner
=======

The :guilabel:`Planner` (:menuselection:`Planning --> Planner`, for shift leaders and planners) is a
:doc:`scheduler view </applications/essentials/scheduler_view>` of the plan layer. By default, it
shows one row per employee in the week scale, with an :guilabel:`Open shifts` row at the top for
the shifts nobody holds yet. The :guilabel:`Day`, :guilabel:`Week` and :guilabel:`Month` buttons
change the scale, and :guilabel:`Rows` regroups the rows by :guilabel:`Employee`,
:guilabel:`Workplace` or :guilabel:`Role`. A :guilabel:`List` view of the shifts is available too.

Create and change shifts
========================

Drag over an empty place of a row to create a shift for the selected period, or click
:guilabel:`New` in the list. In the shift form:

- pick a :guilabel:`Shift type` to fill the times and the kind of time (without one, set the
  :guilabel:`Kind of Time` and the :guilabel:`Counts as Hours` share yourself);
- select the :guilabel:`Workplace` and the :guilabel:`Role`;
- set the :guilabel:`Start`, the :guilabel:`End`, the :guilabel:`Unpaid Break` and the
  :guilabel:`Hours`. The hours are computed, and can be adjusted by hand until the times change
  again;
- select the :guilabel:`Employee`. Leave it empty for an **open shift** that nobody holds yet.
  Switch :guilabel:`Only free and suitable people` off to also offer the people who miss a required
  skill or already have another shift; by default, only the people who hold the skills of the
  workplace and have no other work or on-duty shift at that time are offered;
- add a :guilabel:`Note`.

Shifts can also be moved, resized, copied, split and deleted directly on the time line, and a whole
period can be copied to another with :guilabel:`Copy period`. Dragging a bar to another row
reassigns the shift to that employee, workplace or role, depending on the grouping of the rows.

Planners also find :guilabel:`Generate from patterns` in the toolbar: it opens the window that
generates the shifts of the :doc:`rotation patterns <rotation>`, with the end of the visible period
as the last day to generate.

In the search bar, the :guilabel:`Suitable and free for` field, filled with a workplace, keeps only
the rows of the people who hold the skills of that workplace and have at least one day without work
or on-duty shifts in the visible period. Other filters: :guilabel:`My shifts`, :guilabel:`Open
shifts`, :guilabel:`Drafts`, :guilabel:`Changed since publication`, :guilabel:`With warnings`,
:guilabel:`With rule breaches` (planners), :guilabel:`Generated from a pattern`, and the kind of
time (:guilabel:`Work`, :guilabel:`On duty`, :guilabel:`Standby`).

How to read the bars
--------------------

- a **striped** bar is a draft;
- an **outlined** bar was changed since it was published;
- a **warning** colored bar has warnings (see below);
- a **muted** bar is a standby shift;
- a **marker** on the bar shows a breach of a working-time rule (see below);
- the color of the bar is the one of the shift type or of the workplace.

Row information
---------------

On the employee rows:

- the time outside the working time of the person is shaded :guilabel:`Not working`. In the month
  scale, only whole days without working time are shaded. People who work with flexible hours get
  no shading;
- next to the name, the planned hours of the visible period, followed by the contractual hours of
  the person when they are known (e.g., `32 / 40`). The figures are in red when the plan exceeds
  the contractual hours. A row with hour quota chips shows the planned hours alone;
- under the name, *chips*: one per period of the person's :doc:`hour quota <hour_quota>`, with the
  hours counted against the hours due (e.g., `36 / 40 h`), and one per strictness of the open
  :doc:`working-time rule <working_time_rules>` breaches (e.g., `1 blocking`, `2 warnings`,
  `3 info`). Hover over a chip for the details.

For a person on a rotation pattern, the shading and the contractual hours follow the shifts of the
pattern (see :ref:`planning/rotation-working-time`).

Under the time line, the :guilabel:`People` line counts, per column, the people with a work or
on-duty shift.

Planners see this information on every row. Users without planner rights see the shading and the
planned hours of their own row only; the contractual hours and the hour quota chips also need the
right to read the employees. The rule breach chips are for the planners only.

Warnings
--------

A shift is never blocked when it is saved, but it is flagged when:

- :guilabel:`Missing Skill`: the employee does not hold every skill the workplace requires;
- :guilabel:`Double Booked`: the employee has another shift at the same time;
- :guilabel:`Outside Working Time`: the shift is outside the employee's working time. For a person
  on a :doc:`rotation pattern <rotation>`, the working time is the shifts of the pattern. People
  who work with flexible hours never get this warning;
- :guilabel:`Time Off`: the employee is off during the shift (see :doc:`time_off`).

The warnings are written at the top of the shift form.

Working-time rules on the planner
---------------------------------

When working-time rules are set up (see :doc:`working_time_rules`), planners see their breaches on
the plan:

- a shift involved in a breach gets a marker in the color of the rule's strictness: information,
  warning, or danger for a blocking rule;
- the tooltip of the bar lists the breaches as "rule: what is wrong", at most ten, followed by
  "…and N more";
- the chips under the name count the breaches of the person;
- the :guilabel:`With rule breaches` filter keeps the shifts involved in an open breach.

Breaches never stop you from saving a shift. A breach of a blocking rule stops publishing (see
below).

.. _planning/publish:

Publish
=======

Shifts stay :guilabel:`Draft` until a planner publishes them. Click :guilabel:`Publish` on a shift
form, or open :menuselection:`Planning --> Publish` for a whole period. In the :guilabel:`Publish
shifts` window:

- choose the period (:guilabel:`From`, :guilabel:`To`) and the :guilabel:`Workplaces` (their
  sub-workplaces included; empty means all the workplaces you may see);
- tick :guilabel:`Include open shifts` to also publish the shifts nobody holds yet;
- tick :guilabel:`Email each person their shifts` to send each person one email that lists all their
  published shifts of the period (with the changes since the last publication). The people with no
  work email are listed in a warning;
- the counters show the :guilabel:`Drafts to publish`, the shifts :guilabel:`Changed since last
  publish`, the number of :guilabel:`People notified` and, when the shifts are involved in open
  breaches of working-time rules, the :guilabel:`Rule breaches` (e.g., `1 blocking · 2 warnings`).

While a breach of a **blocking** rule is open, the window says that publishing is not possible and
:guilabel:`Publish` cannot be clicked. :guilabel:`Show rule breaches` lists the breaches concerned:
change the shifts, or ask a planning administrator to override the breaches (see
:doc:`working_time_rules`). Warnings and information never stop publishing. If the rules of some
people could not be checked yet, the window names them: try again in a moment. The
:guilabel:`Publish` button of a shift form applies the same check, and tells which breaches stop
it.

A published shift that is changed afterwards shows :guilabel:`Changed since publication` until it
is published again. The published data (times, employee, workplace) is what the employees see and
what a shift session starts from.

My shifts
=========

Every user finds their published shifts in :menuselection:`Planning --> My shifts`, as a time line
(grouped by workplace) or as a list, read only, with the shift type, workplace, role, times, break
and hours.
