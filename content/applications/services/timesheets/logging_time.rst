============
Logging time
============

Time is recorded on the lines of the timesheet lists and on the :guilabel:`Timesheets` tab of a
task. The lists can also be shown as Kanban cards, pivot tables, and graphs.

.. _timesheets/activities:

Time spent on activities
========================

With the :doc:`Activities </applications/essentials/activities>` app installed, a timesheet entry
can be linked to an activity, with an optional :guilabel:`Start Date` and :guilabel:`End Date`. The
activity's allocated hours are then the sum of the time logged on it, and its remaining hours are
the estimated hours minus that sum. These values are stored in the database, but the standard
screens do not show them.

Deleting an activity does not delete the time logged on it; the entries only lose their link.

.. seealso::
   :doc:`services`
