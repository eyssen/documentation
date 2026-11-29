==================
Working-time rules
==================

*Working-time rules* check the shifts of each person against limits on rest, hours and consecutive
days: for example at least 11 hours of rest between two shifts, or at most 6 working days in a row.
Every value is set by your company. A breach of a rule is shown on the planner and in a list;
depending on the rule's strictness, it only informs or it stops publishing the shifts involved.

No rule exists on a new database. Create your rules by hand, or load a :ref:`rule set
<planning/rule-sets>` and then adapt its rules.

Planners read the rules and their breaches; planning administrators create and change the rules,
load rule sets and override breaches. Shift leaders and users see no rule and no breach on the
planner.

.. _planning/rule-types:

Rule types
==========

A rule has one of six types. The limit field of the form is named after the type:

.. list-table::
   :header-rows: 1
   :widths: 30 25 45

   * - Type
     - Limit
     - What is measured
   * - :guilabel:`Rest between shifts`
     - :guilabel:`At least (hours)`
     - The time from the end of the last shift of a day to the start of the first shift of the
       next day worked, in real elapsed time. Shifts that start on the same day (a split shift)
       are not compared with each other. The breach is dated on the day of the second shift.
   * - :guilabel:`Maximum hours per day`
     - :guilabel:`At most (hours)`
     - The hours of the shifts of each day.
   * - :guilabel:`Maximum hours per week`
     - :guilabel:`At most (hours)`, :guilabel:`Averaged over (weeks)`, :guilabel:`Counted from`
     - The hours of each calendar week. With :guilabel:`Averaged over (weeks)` above 1, the
       average of fixed windows of that many weeks: the hours of the window divided by its number
       of weeks. The windows repeat from the :guilabel:`Counted from` day, also before it; set it
       to the first day of your working-time frame. The average is not reduced for a person who
       joins or leaves within a window.
   * - :guilabel:`Minimum weekly rest`
     - :guilabel:`At least (hours)`
     - The longest uninterrupted rest of each calendar week. A rest belongs to the week it starts
       in and counts in full, also when it runs into the next week; the free time from the start of
       the week to its first shift counts too. The rest after the last planned shift satisfies the
       rule, and a week with no shift has no breach.
   * - :guilabel:`Maximum consecutive working days`
     - :guilabel:`At most (days)`
     - The number of days in a row with at least one shift.
   * - :guilabel:`Maximum consecutive night shifts`
     - :guilabel:`At most (night shifts)`
     - The number of night shifts on consecutive days. A shift is a night shift only when its shift
       type is marked :guilabel:`Night Shift` (see :doc:`configuration`). A shift drawn by hand
       without a shift type is never a night shift.

The limit of a type in hours must be more than 0 and at most 48 (rest between shifts), 24 (hours
per day) or 168 hours (hours per week, weekly rest). Days and night shifts are whole numbers from 1
to 31, and an average covers 1 to 52 weeks. Next to the limit, the form repeats it in words, for
example `at most 48 h a week on average over 16 weeks`.

What counts
-----------

- The shifts of the plan layer count, drafts and published ones alike, with their current values.
  Open shifts, which nobody holds yet, do not count.
- Only **work** and **on duty** time counts. A standby shift is rest for every rule.
- The hours of a shift are its :guilabel:`Hours`: the real elapsed time minus the unpaid break,
  times the :guilabel:`Counts as Hours` share, or the hours a planner entered by hand.
- Days are the local days of the shift's site. Calendar weeks start on the first day of the week of
  the company's language.
- A rule checks the shifts of its own company.

A shift over midnight counts on the day it starts when its shift type has :guilabel:`Counts on the
Start Day` (the default), or when it has no shift type. Otherwise its hours are split between the
days it touches, by the real time on each side of midnight; it then also counts as a working day on
each of these days. A night shift always counts as one night, on the day it starts.

.. _planning/rule-create:

Create a rule
=============

Go to :menuselection:`Planning --> Configuration --> Working-time rules` (also reachable from the
:guilabel:`Rules` link of the :guilabel:`Working-time rules` setting) and click :guilabel:`New`:

- :guilabel:`Name`: the name the planner and the list of breaches show, for example `Rest between
  shifts`;
- :guilabel:`Type`: see :ref:`planning/rule-types`. The form shows the fields of the chosen type
  only;
- the limit, and for :guilabel:`Maximum hours per week` the :guilabel:`Averaged over (weeks)` (1
  checks every calendar week) and, above 1, the :guilabel:`Counted from` day;
- :guilabel:`Strictness`: see :ref:`planning/rule-strictness`;
- :guilabel:`Also check the hours really worked`: see :ref:`planning/rules-actual`. It is ticked by
  default;
- :guilabel:`Roles` and :guilabel:`Workplaces`, in the :guilabel:`Scope` group: see below;
- :guilabel:`Legal Reference` and :guilabel:`Note`, in the :guilabel:`Reference` group: free text,
  for example where a value comes from and why it was chosen. They are notes for the reader;
  nothing checks them.

In a multi-company database, the :guilabel:`Company` of a rule cannot be changed once it is
saved; duplicate the rule into the other company instead.

The breaches are listed strictest first, then in the order of the rules in the list (drag the
handle to change it). Filters of the rules list: :guilabel:`Blocking`, :guilabel:`Warning`,
:guilabel:`Info`, :guilabel:`Loaded from a rule set` and :guilabel:`Archived`.

Archive a rule to stop checking it: its breaches are deleted, overridden ones included. A restored
rule checks the shifts again.

Scope
-----

The scope only chooses whom and where a rule reports:

- :guilabel:`Roles`: only the people who hold one of these roles are reported. Empty
  (:guilabel:`Everyone`) means everyone;
- :guilabel:`Workplaces`: only a breach with at least one shift at one of these workplaces, or
  below them, is reported. Empty (:guilabel:`Every workplace`) means every workplace.

All of a person's work counts, wherever it takes place: a rule scoped to one workplace still adds
up the hours the person works elsewhere.

.. _planning/rule-strictness:

Strictness
----------

- :guilabel:`Info` and :guilabel:`Warning`: the breaches are shown, nothing more;
- :guilabel:`Blocking`: the breaches are shown, and the shifts they involve cannot be
  :ref:`published <planning/rules-publish>` until a planning administrator overrides the breach.

Saving a shift is never blocked, whatever the strictness. On the hours really worked, every breach
only shows.

.. screenshot:: services-planning-rule-form
   :menu: Planning ‣ Configuration ‣ Working-time rules ‣ New
   :shows: A working-time rule form of type "Maximum hours per week": the name, the "At most (hours)" limit 48 with its summary in words, "Averaged over (weeks)" 16, "Counted from", Strictness "Blocking", "Also check the hours really worked" ticked; the Scope group with Roles "Everyone" and Workplaces "Every workplace" and the scope text; the Reference group with Legal Reference and Note.
   :highlight: The limit with its summary, and the Scope group (red frames).
   :data: Demo company; rule "Average weekly working time", limit 48, 16 weeks.
   :notes: English UI, light theme, 1440px width, crop to the form.

After a change
--------------

When a rule is created, changed, archived or restored, the breaches of the company are calculated
again in the background. This may take a few minutes; until then the planner may still show the
former breaches. A change of the strictness alone relabels the existing breaches at once.

The breaches of a person are also checked again when their shifts change, and on the hours really
worked when an arrival, a leaving, a move or a call-in is recorded.

.. _planning/rule-sets:

Rule sets
=========

A *rule set* is a ready-made group of rules that you can load into your company and then edit. Rule
sets are optional: you can also create every rule by hand.

Go to :menuselection:`Planning --> Configuration --> Rule sets`, or click :guilabel:`Load a rule
set` in the :guilabel:`Working-time rules` setting (administrators only). The list shows the sets
with their :guilabel:`Country`, their :guilabel:`Number of Rules`, and whether they are
:guilabel:`In this company`. Open a set to read its rules, their limits and strictness.

To load a set, click :guilabel:`Load into this company` and confirm. Only planning administrators
can load a set, into the company they are working in:

- the message tells how many rules were loaded, then the list of the rules opens. Check every
  value, the scope and the strictness before you rely on them;
- a loaded rule is the company's own rule. Change, archive or delete it like any other rule; it
  never changes when the set changes. The filter :guilabel:`Loaded from a rule set` finds these
  rules, and their form shows :guilabel:`Loaded From`;
- loading a set twice does not duplicate its rules: only the rules that are not in the company yet
  are added, and a rule you archived counts as being there. When every rule of the set is in the
  company, :guilabel:`Load into this company` is hidden and the set says so;
- a rule averaged over several weeks is counted from the first day of the current week: set
  :guilabel:`Counted from` to the first day of your own working-time frame.

The sets that come with the application are the same for every company and cannot be changed.
Change the rules you loaded from them instead.

.. _planning/rules-planner:

Breaches on the planner
=======================

For planners and administrators, the :doc:`planner <planner>` shows the open breaches of the plan:

- a **marker** on each bar that takes part in a breach. Its shape and color give the level of the
  strictest breach of the shift (:guilabel:`Info`, :guilabel:`Warning` or :guilabel:`Blocking`). The
  bar's tooltip lists the breaches as "rule: breach", for example `Rest between shifts: Rest before
  the first shift of 3/12/2026: 9 h; at least 11 h required.`, at most ten lines and then "…and N
  more";
- **chips** under the name of each employee row, one per strictness, with the number of breaches of
  the visible period: `1 blocking`, `2 warnings`, `3 info`. Their tooltip lists the breaches;
- the :guilabel:`With rule breaches` filter in the search, which keeps the shifts with an open
  breach.

The shifts a breach marks are those to change to fix it: the two shifts around a short rest, the
shifts of a long day, the shift that passes the weekly limit and the later ones of the week, the two
shifts around the longest weekly rest, and the first day or night beyond the limit of a run.

.. _planning/rule-breaches:

The Rule breaches list
======================

Go to :menuselection:`Planning --> Reporting --> Rule breaches` (planners and administrators). The
list opens on the :guilabel:`Open` breaches, with the :guilabel:`Employee`, the :guilabel:`Rule`,
the :guilabel:`Layer` (:guilabel:`Plan` for the planned shifts, :guilabel:`Actual` for the hours
really worked), the :guilabel:`Strictness`, the period (:guilabel:`From`, :guilabel:`To`), the
:guilabel:`Measured` value, the :guilabel:`Limit`, the :guilabel:`Breach` in words and the
:guilabel:`Status` (:guilabel:`Open` or :guilabel:`Overridden`). The override columns can be added
from the optional columns.

Filters: :guilabel:`Open`, :guilabel:`Overridden`, :guilabel:`Blocking`, :guilabel:`Warning`,
:guilabel:`Info`, :guilabel:`Plan`, :guilabel:`Actual` and :guilabel:`Period`. Group by
:guilabel:`Person`, :guilabel:`Rule`, :guilabel:`Layer`, :guilabel:`Strictness` or
:guilabel:`Status`.

Open a breach to see its shifts; :guilabel:`Open shifts` lists them, so that you can change them.
Breaches are written by the application only: nobody creates, edits or deletes them by hand. A
breach disappears by itself when the shifts no longer break the rule.

.. screenshot:: services-planning-rule-breaches
   :menu: Planning ‣ Reporting ‣ Rule breaches
   :shows: The Rule breaches list with the Open filter: rows of three employees with the Layer badges Plan and Actual, the Strictness badges Blocking, Warning and Info, From, To, Measured, Limit, the Breach sentence and the Status; the Override button in the header after selecting two rows.
   :highlight: The Layer and Strictness columns, and the Override button (red frames).
   :data: Demo company; rules "Rest between shifts" (Blocking) and "Consecutive working days" (Warning); breaches on the plan and on the actual layer.
   :notes: English UI, light theme, 1440px width, full window.

.. _planning/rules-publish:

Blocking rules and publishing
=============================

An open breach of a :guilabel:`Blocking` rule stops the publication of the shifts it involves, for
every user, administrators included. The involved shifts are the ones the breach measures, for
example the shifts of the week for a weekly limit.

In the :guilabel:`Publish shifts` window (see :ref:`planning/publish`):

- the :guilabel:`Rule breaches` counter shows the breaches of the shifts in scope by strictness,
  for example `1 blocking · 2 warnings`;
- with a blocking breach, a red alert reads "Publishing is not possible while blocking rule
  breaches are open. A planning administrator can override them.", with :guilabel:`Show rule
  breaches`, and :guilabel:`Publish` cannot be clicked;
- right after a change, the rules of some people may not have been checked yet: the window names
  them and asks to try again in a moment. Nothing is published meanwhile.

The :guilabel:`Publish` button of a single shift follows the same rule: nothing is published, and
the message lists the blocking breaches.

Breaches of :guilabel:`Info` and :guilabel:`Warning` rules never stop publishing.

.. _planning/rules-override:

Override a breach
=================

A planning administrator can accept a breach of the plan with a reason. In the :guilabel:`Rule
breaches` list, select the breaches and click :guilabel:`Override`, or click :guilabel:`Override`
on an open breach. The :guilabel:`Override rule breaches` window lists them; type the
:guilabel:`Reason` (why these breaches are accepted) and click :guilabel:`Override`.

- An overridden breach no longer stops publishing and is no longer shown on the planner. Its form
  keeps :guilabel:`Overridden By`, :guilabel:`Overridden On`, :guilabel:`Measured When Overridden`
  and the :guilabel:`Override Reason`.
- If the breaches changed between opening the window and confirming it (a planner moved a shift
  meanwhile), nothing is overridden: review them again.
- If the shifts change later so that the breach gets worse than when it was overridden, it opens
  again; the earlier override stays on it as history. A breach that stays the same or gets better
  stays overridden.
- Breaches of the hours really worked cannot be overridden: they only show.

.. _planning/rules-actual:

Rules on the hours really worked
================================

Only when :guilabel:`Keep plan and actual apart` is switched on in the :ref:`settings
<planning/settings>`, the rules can also check what people really worked on the actual layer (see
:doc:`shift_sessions`). A rule does so while :guilabel:`Also check the hours really worked` is
ticked on it.

- The hours are counted from the arrival that counts to the real leaving (or the
  :guilabel:`Worked until` time), for the people marked present or late. A shift whose person moved
  to another workplace counts as one shift.
- Hours at a site that opens no shift sessions are not counted.
- Nothing is blocked on the actual layer, and these breaches cannot be overridden. A breach of a
  :guilabel:`Blocking` rule is called **severe** there.

These breaches show:

- in the :guilabel:`Rule breaches` list, with the :guilabel:`Layer` :guilabel:`Actual`;
- on the :menuselection:`Planning --> Actual` view, for planners and administrators: a marker on the
  bars, and with the rows by :guilabel:`Employee` the chips under the name, for example `1 severe`
  or `2 warnings`;
- on the :doc:`shift start board <shift_sessions>`: a marker on the card of a person who came,
  :guilabel:`Rule breach` or :guilabel:`Severe rule breach`, shown to the people who run the board
  and to the planners, and only while an active rule of the company checks the hours really
  worked.

Unticking :guilabel:`Also check the hours really worked` on a rule, or switching :guilabel:`Keep
plan and actual apart` off, removes the breaches of the hours really worked; the breaches of the
plan stay.

Who can do what
===============

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Access right
     - Working-time rules
   * - :guilabel:`User: own shifts`, :guilabel:`Shift leader`
     - No rule, breach, marker or chip. Shift leaders who run a shift start board see its rule
       markers.
   * - :guilabel:`Planner`
     - Read the rules and the :guilabel:`Rule breaches`, see the markers and the chips, and
       publish what no blocking breach stops.
   * - :guilabel:`Administrator`
     - Everything above, plus create, change and archive the rules, load a rule set, and override
       breaches.

.. seealso::
   - :doc:`planner`
   - :doc:`shift_sessions`
   - :doc:`configuration`
   - :doc:`hour_quota`
