=======
Planner
=======

The :guilabel:`Planner` (:menuselection:`Planning --> Planner`, for shift leaders and planners) is a
:doc:`scheduler view </applications/essentials/scheduler_view>` of the plan layer. By default, it
shows one row per employee in the week scale; the :guilabel:`Day`, :guilabel:`Week` and
:guilabel:`Month` buttons change the scale, and :guilabel:`Rows` regroups the rows by
:guilabel:`Employee`, :guilabel:`Workplace` or :guilabel:`Role`. The total number of hours of each
row is displayed. A :guilabel:`List` view of the shifts is available too.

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

In the search bar, the :guilabel:`Suitable and free for` field, filled with a workplace, keeps only
the rows of the people who hold the skills of that workplace and have at least one day without work
or on-duty shifts in the visible period. Other filters: :guilabel:`My shifts`, :guilabel:`Open
shifts`, :guilabel:`Drafts`, :guilabel:`Changed since publication`, :guilabel:`With warnings`, and
the kind of time (:guilabel:`Work`, :guilabel:`On duty`, :guilabel:`Standby`).

How to read the bars
--------------------

- a **striped** bar is a draft;
- an **outlined** bar was changed since it was published;
- a **warning** colored bar has warnings (see below);
- a **muted** bar is a standby shift;
- the color of the bar is the one of the shift type or of the workplace.

Warnings
--------

A shift is never blocked, but it is flagged when:

- :guilabel:`Missing Skill`: the employee does not hold every skill the workplace requires;
- :guilabel:`Double Booked`: the employee has another shift at the same time;
- :guilabel:`Outside Working Time`: the shift is outside the employee's working time;
- :guilabel:`Time Off`: the employee is off during the shift (see :doc:`time_off`).

The warnings are written at the top of the shift form.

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
  publish`, and the number of :guilabel:`People notified`.

A published shift that is changed afterwards shows :guilabel:`Changed since publication` until it
is published again. The published data (times, employee, workplace) is what the employees see and
what a shift session starts from.

My shifts
=========

Every user finds their published shifts in :menuselection:`Planning --> My shifts`, as a time line
(grouped by workplace) or as a list, read only, with the shift type, workplace, role, times, break
and hours.
