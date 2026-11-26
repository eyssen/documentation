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
   :module: web_scheduler, planning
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

A row that holds many bars shows their number next to its name, and a message warns when too many
records are found and only the first ones are displayed.

Work with the bars
==================

The bars are handled with the mouse (or the finger):

- click a bar to open it in a dialog;
- drag a bar to move it in time, or to another row (which reassigns it, e.g., to another employee);
- drag the edges of a bar to change its start or its end;
- drag over an empty space of a row to create a record for the selected period;
- select several bars to move, copy or delete them together;
- right-click a bar to open a menu with :guilabel:`Split`, :guilabel:`Duplicate` and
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
