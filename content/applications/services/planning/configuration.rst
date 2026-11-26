=============
Configuration
=============

Set the application up in :menuselection:`Planning --> Configuration`. The menus are available to
the planners; :guilabel:`Settings` is for the administrators.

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
  workplaces below it, which are listed as :guilabel:`Inherited Shift Leaders`. They run the shift
  start of the site;
- :guilabel:`Time Zone`: set on the site only; its sub-workplaces use the same one. The shifts of a
  site are read in this time zone (e.g., a shift starting at 6:00 is 6:00 on the site, whatever the
  time zone of the user);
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
   :module: planning, hr_skills
   :notes: English UI, light theme, 1440px width, crop to the form.

Roles
=====

A role is a function that a person fills during a shift (e.g., cashier, picker, driver). Go to
:menuselection:`Planning --> Configuration --> Roles` and add the roles directly in the list: the
:guilabel:`Name`, a :guilabel:`Colour`, the :guilabel:`Company`, and the :guilabel:`Employees` who
can fill the role. The first role an employee gets becomes their default role.

The roles of an employee can also be set on the employee form, in the :guilabel:`Public Information`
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
  crossing midnight is possible. The :guilabel:`End` is displayed;
- :guilabel:`Unpaid Break`: the part of the shift that is not counted as worked time;
- :guilabel:`Counts on the Start Day`: a shift crossing midnight is counted on the day it starts;
- :guilabel:`Kind of Time`: :guilabel:`Work`, :guilabel:`On duty` or :guilabel:`Standby`. The
  :guilabel:`Counts as Hours` percentage is the share of the time that counts as hours (100% for
  work and on duty time, 0% for standby by default). A person on standby is not considered
  double-booked by another shift.

The hours of a shift are the real elapsed time, minus the unpaid break, times the :guilabel:`Counts
as Hours` share.

.. _planning/rotations:

Rotation patterns
=================

A rotation pattern repeats a cycle of shifts, for example four days of morning shifts, then three
days of rest. Planners use it to generate the shifts of many weeks at once instead of drawing them
one by one. Go to :menuselection:`Planning --> Configuration --> Rotation patterns`, click
:guilabel:`New`, and fill in:

- :guilabel:`Cycle Length`: the number of days after which the pattern repeats (1 to 366), and
  :guilabel:`Day 1 of the Cycle`: the calendar day that is day 1 of the cycle for a person without
  offset;
- :guilabel:`Public Holidays`: whether shifts are generated (:guilabel:`Generate shifts`) or not
  (:guilabel:`Skip the day`) on public holidays;
- in the :guilabel:`Shifts` tab, a line per working :guilabel:`Day` of the cycle with its
  :guilabel:`Shift Type`. The days without line are rest days. The :guilabel:`Hours per Week`,
  :guilabel:`Work Days` and :guilabel:`Rest Days` are computed;
- in the :guilabel:`People` tab, the employees who follow the pattern, with their :guilabel:`From`
  and :guilabel:`To` dates, the :guilabel:`Workplace`, the :guilabel:`Role`, and the
  :guilabel:`Offset`: the number of days their cycle starts after day 1. People with different
  offsets form crews that alternate on the same pattern. :guilabel:`Add several people` adds a list
  of employees at once. The patterns of a person are also listed on the employee form.

Generate the shifts
-------------------

Click :guilabel:`Generate…` on the pattern and choose the last day to generate
(:guilabel:`Until`), and, optionally, the :guilabel:`Patterns` and the :guilabel:`Employees` (empty
means every active pattern, and everybody on it). The window shows how many shifts will be created,
how many are skipped for time off or for public holidays, how many days are already generated, and,
if some shifts cannot be created, why. The new shifts are drafts in the plan layer, which continue
after the last day generated for each person, and are never created in the past. Click
:guilabel:`Generate` to confirm.

If the pattern or the rotation of a person changes after the shifts were generated, the pattern is
marked :guilabel:`Generated from an older version`. Click :guilabel:`Regenerate from…`, choose the
people and the first day to rebuild (not before today); the window shows the number of days rebuilt,
left alone (a shift that was changed or published since it was generated is left alone) and the
emptied days coming back.

.. _planning/settings:

Settings
========

Go to :menuselection:`Planning --> Configuration --> Settings` (administrators only). The
:guilabel:`Shifts users see` setting, specific to each company, decides which published shifts the
users without planner rights can read: :guilabel:`All published shifts` of the company, or
:guilabel:`Own shifts only` (default).
