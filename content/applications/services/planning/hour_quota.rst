==========
Hour quota
==========

An *hour quota* is the number of hours a person with flexible hours must work in a period: a week,
a month, or a frame of several weeks. The planner shows, for each period, how the planned hours
stand against the quota, and the :guilabel:`Hour quota` report lists the balances. The quota
informs only: it never blocks saving or publishing a shift.

.. _planning/quota-schedule:

Set the quota on a working schedule
===================================

The quota is part of the employee's working schedule. Go to :menuselection:`Employees -->
Configuration --> Working Schedules`, open the schedule (or create one), tick :guilabel:`Flexible
Hours` and set:

- :guilabel:`Quota Period`: :guilabel:`Week`, :guilabel:`Month` or :guilabel:`Frame of Weeks`;
- :guilabel:`Hours per Period`: the hours required in each period (hours/week, hours/month or
  hours/frame);
- for a frame, :guilabel:`Weeks per Frame` (1 to 52, 4 by default) and :guilabel:`Frames Start On`,
  a Monday. The frames repeat from that day, before and after it.

Weeks run from Monday to Sunday, and months are calendar months. For a month or a frame, the form
shows the :guilabel:`Weekly Equivalent`, read only. See
:doc:`/applications/hr/employees/working_schedules` for the rest of the form.

.. example::
   `160` hours per frame of `4` weeks starting on Monday, 5 January 2026: the frames run from 5
   January to 1 February, from 2 February to 1 March, and so on. The weekly equivalent is 40 hours.

Who has a quota
---------------

A person has an hour quota when their current working schedule has :guilabel:`Flexible Hours` and
hours per period. A flexible schedule without hours has no quota, and neither has a person without
a working schedule.

- The quota of every period follows the schedule as it is now, also for past periods.
- A period that a :doc:`rotation pattern <rotation>` of the person touches (between its
  :guilabel:`From` and :guilabel:`To`) is left out: people on a rotation follow the rotation
  instead.

.. _planning/quota-planner:

In the planner
==============

When the rows of the :doc:`planner <planner>` are grouped by :guilabel:`Employee`, each person on a
quota gets one chip per quota period under their name, for every period that holds a day of the
visible window. A period is always counted whole, also when only part of it is visible.

The chip reads the counted hours against the due hours, for example `32 / 40 h`. Its color gives
the status:

- yellow: under the quota;
- green: the quota is met;
- red: over the quota.

The hours are compared as shown, to a tenth of an hour. The tooltip of the chip gives:

- the period and its dates, for example `Week 12, 2026` or `March 2026`;
- `Quota … h, time off … h, due … h`;
- `Work … h, on duty … h, standby … h`: the time of each kind, minus the unpaid breaks;
- `Counted … h`: the hours that count against the quota;
- `Under by … h`, `Met` or `Over by … h`.

The chips are shown to planners and administrators on every row. Users without planner rights who
may read the employee records (the Employees right :guilabel:`Officer: Manage all employees`) see
them on their own row only.

.. screenshot:: services-planning-quota-chips
   :menu: Planning ‣ Planner
   :shows: The planner in the month scale, rows by employee; under two names, week chips "32 / 40 h" (yellow), "40 / 40 h" (green) and "44 / 40 h" (red), with the tooltip of one chip open showing the period, the quota, time off and due hours, the split by kind of time, the counted hours and "Over by 4 h".
   :highlight: The chips and the open tooltip (red frames).
   :data: Demo company; two employees on a flexible schedule of 40 hours/week; one with a validated day of time off in the month.
   :notes: English UI, light theme, 1440px width, crop to the rows and the tooltip.

How hours count
---------------

- The shifts of the plan count, drafts and published ones alike. Open shifts never count.
- A shift counts its :guilabel:`Hours`: the real elapsed time minus the unpaid break, times the
  :guilabel:`Counts as Hours` share of its kind of time (by default 100% for work and on duty time
  and 0% for standby; set it on the :doc:`shift type <configuration>`). Hours a planner entered by
  hand on the shift count as entered.
- A shift across the boundary of two periods is split between them by the real time on each side,
  whatever :guilabel:`Counts on the Start Day` says.
- Only the shifts you may see are counted.

Time off
--------

With the **Time Off** application, validated time off lowers the hours due in its period (see
:doc:`time_off`):

- the credit is the time off's duration in hours, as Time Off counts it, in the period it falls in.
  A time off across the boundary of two periods is shared between them by its days;
- only time off whose :guilabel:`Kind of Time Off` is :guilabel:`Absence` counts, not
  :guilabel:`Worked Time`. Requests to approve and refused requests change nothing, and a public
  holiday credits nothing of its own;
- the credit is never more than the quota, and :guilabel:`Due` is the quota minus the time off,
  never below zero.

On the actual layer
-------------------

Only when :guilabel:`Keep plan and actual apart` is switched on (see :doc:`shift_sessions`), the
:menuselection:`Planning --> Actual` view shows the same chips with the rows by
:guilabel:`Employee`, counted on the hours really worked: from the arrival that counts to the real
leaving, for the people marked present or late. The tooltip then reads `Worked … h`. These chips
are shown to planners and administrators only.

.. _planning/quota-report:

The Hour quota report
=====================

Go to :menuselection:`Planning --> Reporting --> Hour quota` (planners and administrators). In the
:guilabel:`Hour quota` window:

- :guilabel:`From` and :guilabel:`To`: the range of days, by default the current month, at most 366
  days. Every period of a person's schedule that holds a day of the range is reported whole;
- :guilabel:`Employees`: leave it empty for :guilabel:`Everybody on an hour quota`, the people of
  the enabled companies whose schedule has flexible hours with a quota and who have a planning role
  or a planned shift in the range.

Click :guilabel:`Show`. The report opens as a list, one row per person and period, with:

- :guilabel:`Employee`, :guilabel:`Period`, :guilabel:`Period Start` and :guilabel:`Period End`;
- :guilabel:`Quota`: the hours the schedule requires in the period;
- :guilabel:`Time Off`: the hours of validated time off credited;
- :guilabel:`Due`: the quota minus the time off;
- :guilabel:`Work`, :guilabel:`On Duty` and :guilabel:`Standby`: the planned time of each kind,
  unpaid breaks left out;
- :guilabel:`Counted`: the planned hours that count against the quota;
- :guilabel:`Balance`: counted minus due;
- :guilabel:`Status`: :guilabel:`Under`, :guilabel:`Met` or :guilabel:`Over`, as on the planner's
  chips. Rows under the quota are shown in the warning color, rows over it in red.

When :guilabel:`Keep plan and actual apart` is on, the list also shows :guilabel:`Actual Counted`
and :guilabel:`Actual Balance`, the hours really worked against the due hours; :guilabel:`Actual
Work`, :guilabel:`Actual On Duty` and :guilabel:`Actual Standby` can be added from the optional
columns. The :guilabel:`Status` compares the planned hours.

The pivot view sums the figures per person. Filters: :guilabel:`Under`, :guilabel:`Met`,
:guilabel:`Over`, :guilabel:`Weekly quota`, :guilabel:`Monthly quota` and :guilabel:`Quota per
frame of weeks`. Group by :guilabel:`Employee`, :guilabel:`Period start`, :guilabel:`Week`,
:guilabel:`Month` or :guilabel:`Working schedule`.

The report is calculated when you click :guilabel:`Show`; open the menu again for fresh figures.

What the quota does not do
==========================

- It never blocks: a shift beyond the quota is saved and published like any other. Use a
  :doc:`working-time rule <working_time_rules>` for a limit that must be respected.
- It does not carry hours over: each period is compared with its own quota, and hours over or
  under the quota in one period do not change the next one.
- It does not follow earlier schedules: a change of the working schedule changes the quota of the
  past periods too.

.. seealso::
   - :doc:`/applications/hr/employees/working_schedules`
   - :doc:`planner`
   - :doc:`time_off`
