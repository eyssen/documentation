==============
Shift sessions
==============

A *shift session* is the start of a shift on a site, as it really takes place. Opening a session
copies the **published** plan of the site for a time window into the **actual** layer: from then on,
the shift leader marks on a board who is present, late or absent, and adjusts the team to reality.

Open a session
==============

Go to :menuselection:`Planning --> Shift start`. The list shows the sessions that are open or of
today, with, for each, the site, the day, the time, the person responsible, the state, and the
number of people planned, present and absent. Click :guilabel:`Open shift session`, and fill in:

- :guilabel:`Site`: a site you lead (administrators may open any site of their companies). The
  session covers the site and every workplace below it;
- :guilabel:`Day` and the window: the :guilabel:`From` and :guilabel:`To` times, in the time zone of
  the site. Pick a :guilabel:`Shift type` to fill them for the chosen day. A :guilabel:`To` time that
  is before or equal to the :guilabel:`From` time is the next day;
- :guilabel:`Responsible`: the person in charge of the session.

The window shows :guilabel:`Published shifts to load`, the :guilabel:`Open shifts not filled` and
the :guilabel:`Drafts left out`. Drafts are never loaded: publish the plan first (see
:ref:`planning/publish`). A warning is displayed if a session already exists for the window.
Click :guilabel:`Open and go to board`.

Published shifts of the window that cannot be loaded are counted as :guilabel:`Left Out` on the
session: their employee or workplace is archived, the employee works for another company now, or
the shift overlaps an earlier one of the same employee.

.. screenshot:: services-planning-session-open
   :menu: Planning ‣ Shift start ‣ Open shift session
   :shows: The "Open shift session" dialog with the site, the day, the responsible, the From and To times, the shift type badges, and the three counters (published shifts to load, open shifts not filled, drafts left out).
   :highlight: The three counters and the "Open and go to board" button (red frames).
   :data: Site "Warehouse", day today, shift type "Morning", 24 published shifts to load.
   :module: planning
   :notes: English UI, light theme, crop to the dialog.

The shift start board
=====================

The board shows the session as a header (site, day, time window, and whether the session is
:guilabel:`Open` or :guilabel:`Closed`), counters (:guilabel:`Planned`, :guilabel:`Present`,
:guilabel:`Absent`, :guilabel:`Not marked`), and one column per workplace of the site. In each
column, every person is a card with their name and state, and the number present out of the number
planned is displayed in the header. Open shifts not filled are shown as :guilabel:`Open shift`, and
the skills the workplace requires as :guilabel:`Needs: ...`. The board refreshes itself every
30 seconds, and says when it is :guilabel:`Offline`, displaying the time of the last data.

Only the shift leaders of the site change the board; the other users can read it. A closed session
is read only.

Mark the people
---------------

Tap a card to open its menu:

- :guilabel:`Present`;
- :guilabel:`Late…`: asks the :guilabel:`Arrived at` time and :guilabel:`Mark late`. The worked hours
  count from the arrival;
- :guilabel:`Absent`: the person moves to the :guilabel:`Absent` list;
- :guilabel:`Not marked`: back to the initial state;
- :guilabel:`Move to…`: sends the person to another workplace of the site (the shift is then
  :guilabel:`Moved`, and the card shows :guilabel:`Moved from ...`). A card can also be dragged to
  another column;
- :guilabel:`Remove`: for people who were called in.

:guilabel:`Mark all present` at the bottom of a column marks the people still not marked; those
already marked late, present or absent are kept. A person marked absent is listed under
:guilabel:`Absent`: tap them to :guilabel:`Mark present` or reset them.

When a workplace requires skills, the board tells which workplaces suit a person, with
:guilabel:`Suitable for this workplace` or :guilabel:`Required skill missing` while moving or
calling them in.

Call in someone
---------------

The :guilabel:`Free now` list shows the employees who have no shift in the window of the session
(and, with the time off feature, are not off for the whole window). Tap one, or click
:guilabel:`Call in` and search the :guilabel:`Person`, then choose the :guilabel:`Workplace` and
click :guilabel:`Call in`: a shift is added to the actual layer, with the origin :guilabel:`Called
in`.

Close the session
-----------------

Click :guilabel:`Close session`. If people are still not marked, the window tells how many. A
closed session becomes read only; only a planning administrator can reopen it (:guilabel:`Reopen`).

.. screenshot:: services-planning-shift-board
   :menu: Planning ‣ Shift start ‣ Open board
   :shows: The shift start board of a site: header with the site, the day, the window and the Open badge; the four counters; two workplace columns with person cards in different states (present, late, not marked); the Absent and Free now lists; the Call in and Close session buttons.
   :highlight: The counters, one card with its menu open, and the Call in button (red frames).
   :data: Site "Warehouse" with workplaces "Picking" and "Loading dock", eight people.
   :module: planning
   :notes: English UI, light theme, 1440px width, full window.

Actual layer and reports
========================

:menuselection:`Planning --> Actual` (shift leaders and planners) is a read-only scheduler of what
happened, by default grouped by workplace in the day scale. The bar of a person who did not come is
shown in the warning color, a person not marked yet is muted, and a shift that was moved or called
in is outlined; the planned shift stays visible behind as a ghost. An actual shift records the
:guilabel:`Attendance` (:guilabel:`Expected`, :guilabel:`Present`, :guilabel:`Late`,
:guilabel:`Absent`), the :guilabel:`Origin` (:guilabel:`Planned`, :guilabel:`Moved`,
:guilabel:`Called in`), the :guilabel:`Arrived at` time and the :guilabel:`Worked Hours`
(zero while expected and when absent). Filters: :guilabel:`Present`, :guilabel:`Late`,
:guilabel:`Absent`, :guilabel:`Not marked`, :guilabel:`Moved`, :guilabel:`Called in`, and
:guilabel:`My sites`.

:menuselection:`Planning --> Reporting --> Planned versus actual` compares, per shift, the
:guilabel:`Planned Hours` with the :guilabel:`Worked Hours`, and gives the :guilabel:`Variance
Hours`, with the counts of :guilabel:`Planned`, :guilabel:`Present`, :guilabel:`Absent`,
:guilabel:`Late`, :guilabel:`Moved` and :guilabel:`Called in` people and the :guilabel:`Late
Minutes`, in a pivot, a graph or a list. The :guilabel:`Not loaded` filter finds the published
shifts that a session covered but did not load (left out at the opening, or published after it).
Group the data by site, workplace, role, employee, shift type, or day, week and month. Shift leaders
see the sites they lead, planners everything in their companies.
