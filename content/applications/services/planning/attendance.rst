===========
Attendances
===========

When both **Planning** and **Attendances** are installed, the check-ins and check-outs of the
employees fill the shift start board: a person who checks in at the kiosk or in the database is
marked present or late on their shift, and their check-out records when they left. The shift
leader marks by hand only the exceptions, and the worked hours follow the real times.

.. important::
   The link works only while :guilabel:`Keep plan and actual apart` is switched on in the
   :ref:`settings <planning/settings>`, and only for the shifts of a
   :doc:`shift session <shift_sessions>` that was opened.

What a check-in does
====================

A check-in marks the person's shift in the open session of their site:

- :guilabel:`Present` when the check-in is no later than the planned start plus the site's
  :guilabel:`Grace Period for Late Arrival (minutes)` (5 minutes by default). The worked hours then
  count from the planned start: an arrival inside the grace period loses nothing, and an early
  check-in adds nothing;
- :guilabel:`Late` when the check-in is later. The worked hours count from the check-in.

Set the grace period on the site, in :menuselection:`Planning --> Configuration --> Workplaces`
(see :ref:`planning/workplaces`). The workplaces below the site use the site's value; `0` means no
grace.

A check-out records the leaving (:guilabel:`Left at` on the actual shift). The worked hours run up
to it: leaving early shortens them, and staying late counts, up to the start of the person's next
shift. While the person is still checked in, the card shows the arrival followed by a dash
(`06:55 → –`), and :guilabel:`attendance` tells that the values come from the check-ins.

Check-ins made before the session is opened are read when it opens: someone who checked in at
05:45 for a shift at 06:00 is marked as soon as the leader opens the session.

The board shows a check-in at its next refresh; at busy moments it can take a few minutes.

Which shift a check-in belongs to
---------------------------------

A check-in belongs to one shift only: the earliest shift of the person whose window holds it. The
window of a shift runs from two hours before its start to its end. If the person does not check
out, the check-in continues into their next shift of the same session (a split shift with a gap,
for example): that shift is marked present too, and the leaving is recorded on the last one.

Only the shifts of the person's own company count.

What is not a leaving
---------------------

Some check-outs are not taken as the moment the person left:

- an automatic check-out, made by the **Attendances** application after the working hours;
- a check-out within a minute of the check-in (a double tap at the kiosk): the check-in still gives
  the arrival;
- a check-out more than 16 hours after the check-in (a forgotten check-out).

In these cases :guilabel:`Left at` stays empty, and the shift counts to its planned end.

Marks made by hand win
======================

A shift leader can always mark a person on the board. A mark made by hand wins over the check-ins
for the presence and the arrival: a person marked absent stays absent when they check in, and a
late arrival set by hand is kept. The leaving always follows the check-out, whoever marked the
person. The source is shown on the card (:guilabel:`attendance` or :guilabel:`manual`) and on the
actual shift (:guilabel:`Set by`: :guilabel:`Automatically` or :guilabel:`By hand`).

To hand a person back to the check-ins, tap their card and choose :guilabel:`Reset to attendance`
(the item reads :guilabel:`Not marked` while the person has not checked in).

A wrong time is corrected in **Attendances**: change or delete the attendance there, and the board
follows.

Checked in, not planned
=======================

The board lists, under :guilabel:`Checked in, not planned`, the employees of the company who
checked in between two hours before the start of the session and its end, or are still checked in,
but have no shift that day. Only the name and the check-in time are shown. People are left off the
list when they:

- are already on the board of an open session;
- have a published shift that starts that day, on any site;
- are on time off (with the **Time Off** application);
- have a check-in that already counts on one of their shifts (staying late after a shift, for
  example).

Click :guilabel:`Call in` on a line: the call-in window opens with the person picked; choose the
:guilabel:`Workplace` and click :guilabel:`Call in`. The call-in starts at their check-in time (not
before the start of the session), and its leaving follows their check-out. Once called in, the
person leaves the list on every board.

The list is shown to the people who run the open session: the shift leaders of the site and of
its workplaces, and the planning administrators. It is not shown on a closed session nor on a
read-only board.

.. screenshot:: services-planning-attendance-board
   :menu: Planning ‣ Shift start ‣ Open board
   :shows: The shift start board of an open session with the Attendances application: cards showing "06:55 → –" and "06:02 → 14:05" with the "attendance" source, one card marked "manual", one card "not arrived" with "planned 06:00", and the "Checked in, not planned" list with a person, their check-in time and the Call in button.
   :highlight: The time lines of two cards, the source markers, and the "Checked in, not planned" list (red frames).
   :data: Site "Warehouse" with workplaces "Picking" and "Loading dock", six planned people, four checked in, one person checked in without a shift.
   :notes: English UI, light theme, 1440px width, full window.

Closing a session while people are checked in
=============================================

When the leader closes a session, its people are brought up to date with their check-ins once more,
and the close window says how many are still checked in. Their leaving is still recorded when they
check out within 12 hours after the session's end. After that, or for any other change, the closed
session no longer follows the check-ins.

Rules and hour quota
====================

The worked hours that come from the check-ins are the ones the
:doc:`working-time rules <working_time_rules>` check on the hours really worked, and the ones the
:doc:`hour quota <hour_quota>` counts on the actual layer.

Limits
======

- **No shift session, nothing recorded.** A check-in is written only on a shift of an open
  session (or, for the leaving, of a session that ended less than 12 hours ago). If nobody opens a
  session for a site, its check-ins stay in **Attendances** only.
- **Two sites in one day.** A check-in belongs to one shift, and continues only within the same
  session. A person who works on two sites in a row must check out at the first site and check in
  again at the second; otherwise the leader of the second site marks them by hand.
- **A closed session takes the leaving only.** A check-in after the session is closed does not mark
  the person; an administrator can reopen the session.

.. seealso::
   - :doc:`shift_sessions`
   - :doc:`/applications/hr/attendances`
