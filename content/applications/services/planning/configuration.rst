=============
Configuration
=============

Set the application up in :menuselection:`Planning --> Configuration`. The menus are available to
the planners. :guilabel:`Rule sets` and :guilabel:`Settings` are for the administrators, and the
:guilabel:`Working-time rules` are read by the planners and changed by the administrators (see
:doc:`working_time_rules`).

.. _planning/workplaces:

Workplaces
==========

A workplace is a place where people work: a shop, a warehouse, a loading dock, a restaurant room.
Workplaces are organized in a tree: a *site* is a top-level workplace, and its sub-workplaces are
the places inside it. Go to :menuselection:`Planning --> Configuration --> Workplaces`, click
:guilabel:`New`, and fill in:

- :guilabel:`Name` (e.g., `Warehouse`);
- :guilabel:`Part of`: the parent workplace. Leave it empty for a site;
- :guilabel:`Shift Leaders`: the users who lead the workplace. A leader of a site also leads the
  workplaces below it: on a sub-workplace, they are listed under *Also led by, from the workplaces
  above*. When the plan and the actual are kept apart, they run the :doc:`shift start
  <shift_sessions>` of the site;
- :guilabel:`Time Zone`: set on the site only; its sub-workplaces use the same one. The shifts of a
  site are read in this time zone (e.g., a shift starting at 6:00 is 6:00 on the site, whatever the
  time zone of the user);
- :guilabel:`Grace Period for Late Arrival (minutes)`: set on the site only (default 5): an arrival
  up to this many minutes after the start of a shift counts as on time. It is used at the shift
  start and with :doc:`Attendances <attendance>`;
- :guilabel:`Colour`, used on the bars of the planner;
- :guilabel:`Company`, when several companies are used.

In the :guilabel:`Required skills` list, add the skills that a person needs to work there, with a
:guilabel:`Minimum Level` (leave it empty for any level). Skills are those of the employees (see
:doc:`/applications/hr/employees`). A workplace without required skill is suitable for anyone;
a sub-workplace also inherits the skills required by its parents (:guilabel:`From` shows where they
come from).

Archive a workplace that is no longer used.

.. screenshot:: services-planning-workplace-form
   :menu: Planning ‣ Configuration ‣ Workplaces ‣ New
   :shows: A workplace form with the name, "Part of" empty, shift leaders, inherited leaders, time zone, colour, and the "Required skills" list with a skill and a minimum level.
   :highlight: The "Shift Leaders" field and the "Required skills" list (red frames).
   :data: Workplace "Warehouse", leader "Mitchell Admin", required skill "Forklift" at level "Intermediate".
   :notes: English UI, light theme, 1440px width, crop to the form.

Roles
=====

A role is a function that a person fills during a shift (e.g., cashier, picker, driver). Go to
:menuselection:`Planning --> Configuration --> Roles` and add the roles directly in the list: the
:guilabel:`Name`, a :guilabel:`Colour`, the :guilabel:`Company`, and the :guilabel:`Employees` who
can fill the role. The first role an employee gets becomes their default role.

The roles of an employee can also be set on the employee form, in the :guilabel:`Work Information`
tab, in the :guilabel:`Planning` group: :guilabel:`Planning Roles` and :guilabel:`Default Planning
Role`, the role proposed when a shift is planned for this person.

Shift types
===========

A shift type is a template of shift: a time of the day and a length. Go to
:menuselection:`Planning --> Configuration --> Shift types`, and set:

- :guilabel:`Name`, :guilabel:`Colour`, :guilabel:`Company`, and the :guilabel:`Default Role`
  proposed when the shift type is picked;
- :guilabel:`Starts at`: the local start time;
- :guilabel:`Lasts`: the length in hours of real elapsed time (up to 24), so that a night shift
  crossing midnight is possible. The end time is shown next to it;
- :guilabel:`Unpaid Break`: the part of the shift that is not counted as worked time;
- :guilabel:`Kind of Time`: :guilabel:`Work`, :guilabel:`On duty` or :guilabel:`Standby`. The
  :guilabel:`Counts as Hours` percentage is the share of the time that counts as hours (100% for
  work and on duty time, 0% for standby by default).

In the :guilabel:`Advanced` group:

- :guilabel:`Counts on the Start Day` (on by default): a shift crossing midnight is counted on the
  day it starts, in the hours of the planner, in the working-time rules and in the working time of
  a :doc:`rotation <rotation>`. Switched off, its hours are split at midnight;
- :guilabel:`Night Shift`: the shift counts for the working-time rule on consecutive night shifts.
  Only a shift of a type marked here is a night shift; a shift drawn by hand without a shift type
  never is.

The hours of a shift are the real elapsed time, minus the unpaid break, times the :guilabel:`Counts
as Hours` share.

The kind of time decides how a shift counts:

- **work** and **on duty** time is working time: it makes a person busy (a second work or on-duty
  shift at the same time is a double booking), and it is the working time of the people on a
  :doc:`rotation pattern <rotation>`;
- **standby** time is shown muted in the planner. A person on standby is not considered
  double-booked by another shift, and standby is not working time. A standby shift can last at
  most seven days.

The hours of each kind are shown apart in the :doc:`hour quota <hour_quota>`.

Rotation patterns
=================

:menuselection:`Planning --> Configuration --> Rotation patterns` holds the cycles of shifts that
repeat, and :menuselection:`Planning --> Configuration --> Rotation people` the people who follow
them. See :doc:`rotation`.

.. _planning/settings:

Settings
========

Go to :menuselection:`Planning --> Configuration --> Settings`. The menu is shown to the users who
may change the settings of the database; the :guilabel:`Planning` section needs the
:guilabel:`Administrator` access right of Planning.

- :guilabel:`Keep plan and actual apart`: shift leaders open a shift session at shift start, mark
  who came and move people; the plan stays as published, and a report compares the two. It is off
  on a new database: leave it off if you only plan. While it is off, the :guilabel:`Actual`,
  :guilabel:`Shift start` and :guilabel:`Planned versus actual` menus are hidden and no session
  can be opened or changed. Switching it off deletes nothing: switched on again, the sessions are
  back. The setting applies to the whole database, not to one company. See :doc:`shift_sessions`.
- :guilabel:`Shifts users see`, specific to each company: which published shifts the users without
  planner rights can read: :guilabel:`All published shifts` of the company, or :guilabel:`Own
  shifts only` (default).
- :guilabel:`Generate rotations ahead`, specific to each company: the draft shifts of the rotation
  patterns are generated every day this many weeks ahead (0 to 52). 0, the default, switches it
  off. See :doc:`rotation`.
- :guilabel:`Working-time rules`: rules on rest, hours and consecutive days. Their breaches show on
  the planner, and blocking ones stop publishing. :guilabel:`Rules` opens the rules of the company,
  :guilabel:`Load a rule set` the ready-made groups of rules that can be loaded into your company
  and then edited. See :doc:`working_time_rules`.
