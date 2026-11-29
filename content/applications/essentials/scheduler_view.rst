==============
Scheduler view
==============

The *scheduler* view displays records as time bars, laid out on a time line, in one row per
resource: for example, one row per employee, per workplace, or per role. It is used by the
:doc:`Planning </applications/services/planning>` application, to plan shifts, and appears in the
view switcher of the lists that offer it.

.. screenshot:: essentials-scheduler-view-overview
   :menu: Planning ‣ Planner
   :shows: A scheduler view in the week scale: rows of employees on the left with their total hours, a header with the days, and several colored shift bars; one bar striped (draft) and one outlined.
   :highlight: The row headers, the toolbar and one bar (red frames).
   :data: Demo company "YourCompany HU"; five employees with shifts over one week.
   :notes: English UI, light theme, 1440px width, full window.

Navigate
========

Above the time line:

- the :icon:`oi-arrow-left` and :icon:`oi-arrow-right` buttons move to the previous or the next
  period, and :guilabel:`Today` comes back to the current one;
- the :guilabel:`Day`, :guilabel:`Week` and :guilabel:`Month` buttons change the scale, when the
  view offers several;
- :guilabel:`Rows` switches the grouping of the rows, when the view offers several (for example
  between employees, workplaces and roles);
- the :icon:`fa-compress` (:guilabel:`Compact rows`) button reduces the height of the rows;
- the search bar filters the records, as in any other view.

The title next to these buttons tells which period is displayed. Day and month names, and the order
of the day, the month and the year, follow the language of your user. The hours of the time line
and of the tooltips follow your time format (24-hour or 12-hour clock).

A row that holds many bars shows their number next to its name, and a message warns when too many
records are found and only the first ones are displayed.

.. _essentials/scheduler-view/toolbar:

Action buttons of the view
--------------------------

A view can add its own action buttons to the toolbar, next to the title of the period and before
:guilabel:`Compact rows`. Which buttons you see depends on the view and on your access rights. In
:doc:`Planning </applications/services/planning>`, for example, planners get the
:guilabel:`Generate from patterns` button.

These buttons work on the period that is displayed: the action receives the first and the last day
of the time line and the current scale, so a button can pre-fill a period in its dialog. The
buttons are disabled while the view is loading. When the action is done or its dialog is closed, the
view reloads and shows what changed.

Read the rows
=============

.. screenshot:: essentials-scheduler-view-row-details
   :menu: Planning ‣ Planner
   :shows: Two rows of a scheduler view in the week scale: the row name with a load such as "36 / 40", two small colored labels (chips) below it, a shaded period in the row, and a summary line under the time line.
   :highlight: The load, the chips, the shaded period and the summary line (red frames).
   :data: Demo company; one employee with a chip in each of two colors and a shaded day.
   :notes: English UI, light theme, 1440px width, crop to the left half of the time line.

Besides its name, a row can show more information:

- **A load**: a figure under the name, such as ``36 / 40``, compares what is planned in the row with
  its capacity. It turns red and bold when the row is over its capacity. A row without a capacity
  shows the load alone.
- **Chips**: small colored labels under the name. The color tells the state: green is fine, yellow
  asks for attention, red is a problem and grey is neutral. Hover a chip to read its full text and
  its details; a chip that is too long for the row is cut, and the tooltip shows it whole. A row
  with chips is taller than the others.
- **Shaded periods**: a colored background behind the bars, for example for time off or for the
  hours outside the working time of the row. Hover the shading to read its name.

Under the time line, a **summary line** adds one figure per column, for example the number of
people who work each day. Its name is shown at the left, like a row name.

Bar markers and notes
=====================

A bar can carry a **marker**, which tells you that the record needs a look. The marker has three
levels. Each level has its own shape and color, so that you can tell them apart even without the
color:

.. list-table::
   :header-rows: 1
   :widths: 20 25 55

   * - Level
     - Mark at the end of the bar
     - Meaning
   * - Info
     - Teal dot
     - A remark; nothing is wrong.
   * - Warning
     - Amber triangle
     - Something deserves attention.
   * - Danger
     - Red diamond
     - A problem; the strictest level.

A colored ring in the color of the level is drawn around the whole bar. On a bar that is too narrow
for the mark, for example a short record on the month scale, only the ring and a colored border are
shown. When several levels apply to a record, the strictest one is displayed.

Hover a bar to read its tooltip: the full text of the bar and its period. When the record has
**notes**, they are listed in the tooltip, one line per note, with a stripe in the color of their
level. Screen readers announce the level and the notes together with the bar, so they do not depend
on the tooltip.

.. screenshot:: essentials-scheduler-view-markers
   :menu: Planning ‣ Planner
   :shows: Three bars with an info, a warning and a danger marker, and the tooltip of the danger bar listing its notes.
   :highlight: The three marks and the tooltip notes (red frames).
   :data: Demo company; three shifts with notes.
   :notes: English UI, light theme, 1440px width, crop to the bars and the tooltip.

Ghost bars
----------

When a record is related to another one that the view does not display, the other one is drawn as
a **ghost**: a faded bar with a dashed outline, behind the bars of the row. In Planning, for
example, the planned shift of a person can show behind the shift that was really worked.

Hover a ghost to read a tooltip with its text and its period, and the name of the shaded periods
that it overlaps. A ghost is only there to compare: you cannot click, move or resize it, and
dragging over it does not create a record. A bar that lies over a ghost is handled as usual.

Work with the bars
==================

The bars are handled with the mouse (or the finger):

- click a bar to open it in a dialog;
- drag a bar to move it in time, or to another row (which reassigns it, e.g., to another employee);
- drag the edges of a bar to change its start or its end;
- drag over an empty space of a row to create a record for the selected period;
- select several bars to move, copy or delete them together;
- right-click a bar to open a menu with :guilabel:`Split here`, :guilabel:`Duplicate` and
  :guilabel:`Delete`; copy and paste bars to duplicate them elsewhere on the time line;
- press :kbd:`Esc` during a drag to cancel it.

A change that is not allowed is refused with a message and the bar returns to its place; when the
change needs a confirmation, a :guilabel:`Confirmation` dialog asks for it (:guilabel:`Apply`).
Deleting asks :guilabel:`Delete this record?`.

Copy a period
-------------

When the view allows it, the :guilabel:`Copy period` button copies all the records of a period to
another: select the :guilabel:`Source period`, the :guilabel:`Target start date` (which must lie
outside the period to copy), and click :guilabel:`Copy`. A notification tells how many records were
copied, or that there are :guilabel:`No records to copy in this period.`
