==============
Shift sessions
==============

A *shift session* is the start of a shift on a site, as it really takes place. Opening a session
copies the **published** plan of the site for a time window into the **actual** layer: from then on,
the shift leader marks on a board who is present, late or absent, and adjusts the team to reality.

.. important::
   The actual layer is optional: this page applies only when :guilabel:`Keep plan and actual apart`
   is switched on in the :ref:`settings <planning/settings>`, which is off on a new database and
   otherwise hides the :guilabel:`Actual`, :guilabel:`Shift start` and :guilabel:`Planned versus
   actual` menus.

Open a session
==============

Go to :menuselection:`Planning --> Shift start`. The list shows the sessions that are open or of
today, with, for each, the site, the day, the time, the person responsible, the state, and the
number of people planned, present and absent. Click :guilabel:`Open shift session`, and fill in:

- :guilabel:`Site`: a site you lead (administrators may open any site of their companies). The
  session covers the site and every workplace below it;
- :guilabel:`Day` and the window: the :guilabel:`From` and :guilabel:`To` times, in the time zone of
  the site. Pick a :guilabel:`Shift Type` to fill them for the chosen day. A :guilabel:`To` time
  that is before or equal to the :guilabel:`From` time is the next day. The :guilabel:`Window` shows
  the resulting start and end. A session lasts at most 24 hours, and two sessions of one site cannot
  overlap;
- :guilabel:`Responsible`: the person in charge of the session (you, by default).

The window shows :guilabel:`Published shifts to load`, the :guilabel:`Open shifts not filled` and
the :guilabel:`Drafts left out`. Only the published shifts that have an employee and start inside
the window are loaded; drafts are never loaded: publish the plan first (see
:ref:`planning/publish`). A warning is displayed if a session already exists for the window.
Click :guilabel:`Open and go to board`.

Published shifts of the window that cannot be loaded are counted as :guilabel:`Left Out` on the
session: their employee or workplace is archived, the employee works for another company now, or
the shift overlaps an earlier one of the same employee.

When the **Attendances** application is installed, the people who already checked in are marked
at once when the session opens (see :doc:`attendance`).

.. screenshot:: services-planning-session-open
   :menu: Planning ‣ Shift start ‣ Open shift session
   :shows: The "Open shift session" dialog with the site, the day, the responsible, the From and To times, the shift type badges, and the three counters (published shifts to load, open shifts not filled, drafts left out).
   :highlight: The three counters and the "Open and go to board" button (red frames).
   :data: Site "Warehouse", day today, shift type "Morning", 24 published shifts to load.
   :notes: English UI, light theme, crop to the dialog.

The shift start board
=====================

The board shows the session as a header (site, day, time window, and whether the session is
:guilabel:`Open` or :guilabel:`Closed`), counters (:guilabel:`Planned`, :guilabel:`Present`,
:guilabel:`Absent`, :guilabel:`Not marked`), and one column per workplace of the site. In each
column, every person is a card, and the number present out of the number planned is displayed in
the header. Open shifts not filled are shown as :guilabel:`Open shift`, and the skills the
workplace requires as :guilabel:`Needs: ...`. The board refreshes itself every 30 seconds, and
says when it is :guilabel:`Offline`, displaying the time of the last data.

The shift leaders of the site and of its workplaces, and the planning administrators, change the
board; planners and the other readers of the session can only read it. Opening and closing a
session is for the shift leaders of the site and the administrators. A closed session is read only.

Read the cards
--------------

A card shows the name of the person and their state:

- :guilabel:`Present` or :guilabel:`Late` for a person who came, with the real times below the
  name: the arrival and the leaving, as `06:55 → 14:10`. While the person is still checked in, the
  leaving is a dash (`06:55 → –`). The times come from the check-ins of the **Attendances**
  application (see :doc:`attendance`) or from the marks made on the board;
- the source of these values: :guilabel:`attendance` (from the check-ins) or :guilabel:`manual`
  (set by hand on the board);
- :guilabel:`not arrived`, in red, for a person still not marked once the start of their shift plus
  the site's :guilabel:`Grace Period for Late Arrival (minutes)` has passed, with the planned start
  (`planned 06:00`). The grace period is set on the site (see :ref:`planning/workplaces`);
- :guilabel:`called in` for a person called in, and :guilabel:`Moved from ...` for a person moved
  to another workplace;
- :guilabel:`Skill missing` when the person does not hold the skills of the workplace, and
  :guilabel:`also elsewhere` when they have another shift at the same time in another session;
- a rule breach marker, see :ref:`planning/board-rules`.

Mark the people
---------------

Tap a card to open its menu:

- :guilabel:`Present`: the worked hours count from the start of the shift;
- :guilabel:`Late…`: asks the :guilabel:`Arrived at` time (now, by default) and :guilabel:`Mark
  late`. The worked hours count from the arrival;
- :guilabel:`Absent`: the person moves to the :guilabel:`Absent` list;
- :guilabel:`Not marked`: back to the initial state. When the **Attendances** application is linked
  and the person has checked in, this item is :guilabel:`Reset to attendance`: the mark made by
  hand is dropped, and the person is marked again from their check-ins;
- :guilabel:`Move to…`: sends the person to another workplace of the site (the shift is then
  :guilabel:`Moved`, and the card shows :guilabel:`Moved from ...`). A card can also be dragged to
  another column;
- :guilabel:`Remove`: for people who were called in only. It removes the call-in from the session;
  a planned person is marked absent instead.

:guilabel:`Mark all present` at the bottom of a column marks the people still not marked; those
already marked late, present or absent are kept. A person marked absent is listed under
:guilabel:`Absent` (with the check-in time if they checked in all the same): tap them to
:guilabel:`Mark present` or reset them.

A mark made on the board always wins over the check-ins for the presence and the arrival; the
leaving still follows the check-out (see :doc:`attendance`).

When a workplace requires skills, the board tells which workplaces suit a person, with
:guilabel:`Suitable for this workplace` or :guilabel:`Required skill missing` while moving or
calling them in.

Call in someone
---------------

The :guilabel:`Free now` list shows the employees with a planning role who have no shift in the
window of the session (and, with the time off feature, are not off for the whole window). Tap one,
drag them to a column, or click :guilabel:`Call in` and search the :guilabel:`Person`, then choose
the :guilabel:`Workplace` and click :guilabel:`Call in`: a shift is added to the actual layer from
now to the end of the session (or to the person's next shift in it), with the origin
:guilabel:`Called in`. To undo it, tap the card and choose :guilabel:`Remove`.

With the **Attendances** application, the board also lists the people who checked in without a
shift, under :guilabel:`Checked in, not planned` (see :doc:`attendance`).

.. _planning/board-rules:

Rule breaches on the board
--------------------------

When a person who came works against a :doc:`working-time rule <working_time_rules>` that checks
the hours really worked, their card gets a marker: :guilabel:`Rule breach`, or :guilabel:`Severe
rule breach` for a rule set to :guilabel:`Blocking`. Hover or tap the marker to read the breaches
in words (the rule, the day or period, the measured value and the limit).

The marker is shown to the people who run the board and to the planners, and only when an active
rule of the company checks the hours really worked. It informs only: nothing is blocked on the
actual layer.

Close the session
-----------------

Click :guilabel:`Close session`. If people are still not marked, the window tells how many; confirm
to close anyway. With the **Attendances** application, the window also says how many people are
still checked in: "Still checked in: N. Their leaving is recorded when they check out within 12
hours after the session's end." Within these 12 hours, a check-out still records the leaving on the
closed session; nothing else changes on it.

A closed session becomes read only. Only a planning administrator can reopen it, with
:guilabel:`Reopen` in the :guilabel:`Shift start` list or on the session; the shifts can then be
changed again until the session is closed again.

.. screenshot:: services-planning-shift-board
   :menu: Planning ‣ Shift start ‣ Open board
   :shows: The shift start board of a site: header with the site, the day, the window and the Open badge; the four counters; two workplace columns with person cards in different states (present, late, not marked); the Absent and Free now lists; the Call in and Close session buttons.
   :highlight: The counters, one card with its menu open, and the Call in button (red frames).
   :data: Site "Warehouse" with workplaces "Picking" and "Loading dock", eight people.
   :notes: English UI, light theme, 1440px width, full window.

Actual layer and reports
========================

The Actual view
---------------

:menuselection:`Planning --> Actual` (shift leaders and planners) is a read-only scheduler of what
happened, by default grouped by workplace in the day scale. The bar of a person who did not come is
shown in the warning color, a person not marked yet is muted, and a shift that was moved or called
in is outlined; the planned shift stays visible behind the bar as a faded ghost, with the planned
values in its tooltip. Each row displays the worked hours, and the :guilabel:`People` line under
the time line counts the people who came.

For planners and administrators, the Actual view also shows:

- a marker on the bars that break a :doc:`working-time rule <working_time_rules>` on the hours
  really worked;
- with the rows by :guilabel:`Employee` (the :guilabel:`Rows` switch), chips under the name: the
  :doc:`hour quota <hour_quota>` of each period as worked hours against the due hours
  (`36 / 40 h`, the tooltip reads `Worked … h`), and the rule breaches counted by
  strictness (`1 severe`, `2 warnings`, `3 info`). A breach of a :guilabel:`Blocking` rule reads
  *severe* here, as nothing is blocked on the actual layer.

Click a bar to open the actual shift. It records the :guilabel:`Attendance` (:guilabel:`Expected`,
:guilabel:`Present`, :guilabel:`Late`, :guilabel:`Absent`), the :guilabel:`Origin`
(:guilabel:`Planned`, :guilabel:`Moved`, :guilabel:`Called in`), and the times:

- :guilabel:`Arrived at`: the arrival that counts for the worked hours;
- :guilabel:`Checked in at`: the first check-in of the person for this shift, from Attendances;
- :guilabel:`Left at`: when the person really left, from their check-out. Empty: no leaving is
  recorded, and the shift counts to its end;
- :guilabel:`Set by`: :guilabel:`Automatically` when the attendance and the arrival follow
  Attendances, :guilabel:`By hand` when they were set on the board;
- :guilabel:`Worked until`: where the counted time ends when the person left early or stayed late;
- :guilabel:`Worked Hours`, see below.

Filters: :guilabel:`Present`, :guilabel:`Late`, :guilabel:`Absent`, :guilabel:`Not marked`,
:guilabel:`Moved`, :guilabel:`Called in`, :guilabel:`Set by hand` and :guilabel:`My sites`.

How worked hours are counted
----------------------------

The :guilabel:`Worked Hours` of an actual shift run from the counted arrival to the real leaving:

- the counted arrival is the start of the shift for a person present (an arrival within the site's
  grace period counts as on time), and the arrival time for a person late. Worked hours never start
  before the planned start;
- the end is the :guilabel:`Left at` time when a leaving is recorded, earlier or later than the
  planned end: leaving early shortens the hours, and staying late counts, up to the start of the
  person's next shift (and at most 24 hours after the start). Without a leaving, the shift counts to
  its planned end;
- the unpaid break is deducted (never more than the time worked), and the result is multiplied by
  the :guilabel:`Counts as Hours` share of the shift.

The worked hours are zero while the person is not marked and when they are absent.

Planned versus actual
---------------------

:menuselection:`Planning --> Reporting --> Planned versus actual` compares, per shift, the
:guilabel:`Planned Hours` with the :guilabel:`Worked Hours`, and gives the :guilabel:`Variance
Hours`, with the counts of :guilabel:`Planned`, :guilabel:`Present`, :guilabel:`Absent`,
:guilabel:`Late`, :guilabel:`Moved` and :guilabel:`Called in` people, in a pivot, a graph or a
list. Three measures give the minutes against the planned shift:

- :guilabel:`Late Minutes`: how long after the planned start a late person arrived;
- :guilabel:`Left Early Minutes`: how long before the end of the planned shift the person left;
- :guilabel:`Stayed Late Minutes`: how long after the end of the planned shift the person left.

The last two are given for planned shifts only (not for call-ins); with no leaving recorded, they
are zero. The worked hours are counted as described above.

The :guilabel:`Not loaded` filter finds the published shifts that a session covered but did not load
(left out at the opening, or published after it); :guilabel:`Session opened` keeps the shifts of an
opened session. Group the data by site, planned or actual workplace, role, employee, shift type, or
day, week and month. Shift leaders see the sites they lead, planners everything in their companies.
