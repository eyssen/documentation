=========================
Dashboards from workbooks
=========================

A workbook can become a dashboard in the :doc:`Dashboards <../dashboards>` app, and an existing
dashboard can be edited as a workbook.

*Spreadsheet · Workbook Dashboards* is installed automatically when *Spreadsheet · Workbooks* and
the Dashboards app are installed. To make or change dashboards, you need the :guilabel:`Admin` level
in the :guilabel:`Dashboard` category, the :guilabel:`Spreadsheet user` level and the
:guilabel:`Access to export feature` right.

Turn a workbook into a dashboard
================================

#. Open the workbook and the :guilabel:`Műveletek` ("Actions") panel.
#. Choose a dashboard section and click :guilabel:`Create dashboard`.
#. Check the result. The dashboard is not published yet, and only dashboard administrators have
   access to it.
#. Set the groups that may see it in :menuselection:`Dashboards --> Configuration --> Dashboards`.
#. Publish it with :guilabel:`Publish` in the panel, or with :guilabel:`Is Published` in the
   configuration.

You can also start from a view: click :guilabel:`Insert in workbook`, then choose :guilabel:`Új
vezérlőpult (piszkozat)` ("New dashboard (draft)").

Edit a dashboard
================

Open the dashboard and click :guilabel:`Szerkesztés` ("Edit"), or go to :menuselection:`Dashboards
--> Configuration --> Dashboards`, open the section and click :guilabel:`Edit in workbook`. On an
open dashboard you can also click:

- :guilabel:`Másolat` ("Copy") to make an unpublished copy, and leave the original as it is;
- :guilabel:`Közzététel kezelése` ("Manage publication") to publish the dashboard or withdraw it.

.. important::
   Only :guilabel:`Mentés` ("Save") updates the dashboard. Until then, the readers see the previous
   content, even though your changes are stored in the workbook. Saving does not change who can see
   the dashboard or whether it is published.

If someone else changed the dashboard in the meantime, you are asked to reopen it from the
Dashboards app.

.. tip::
   A standard dashboard can be replaced when its app is updated. Edit a copy to keep your version.

.. _workbooks/dashboard-samples:

Create a dashboard for a business area
======================================

The app can build a first version for an area such as sales opportunities, purchasing,
manufacturing, stock, accounting, subscriptions or project hours.

#. Go to :menuselection:`Dashboards --> Configuration --> Ágazati minták` ("Samples by area").
#. In :guilabel:`Terület` ("Area"), choose the area. Only the areas whose app is installed and whose
   records you can read can be used.
#. In :guilabel:`Célcsoport` ("Target group"), choose the dashboard section in which the dashboard
   is created.
#. To limit the data, choose one of your saved searches in :guilabel:`Mentett keresés` ("Saved
   search"). The areas for support tasks, recruitment referrals and rental need a saved search or a
   tag, because otherwise the app cannot tell which records belong to them.
#. Click :guilabel:`Tervezet készítése` ("Create draft").

The draft contains totals, a chart by group, the monthly trend, a sheet with indicators and the
latest 1,000 records. It is not published. Review it, adapt it and publish it as described above.

To use other records, choose a type in :guilabel:`Saját adatforrás` ("Own data source"), then the
field to group by, the date, the amount to add up, and one to three saved searches as indicators.

.. screenshot:: productivity-workbooks-dashboard-samples
   :menu: Dashboards ‣ Configuration ‣ Ágazati minták
   :shows: The window for creating a dashboard for a business area, with the area, the dashboard section, the saved search and the button for creating the draft.
   :highlight: The "Terület" field and the "Tervezet készítése" button (red frames).
   :data: Area "Beszerzés" (purchasing), section "Logistics".
   :notes: English UI, light theme, 1440px width.

Hour targets and job offers
---------------------------

The project hours dashboard compares the hours of each employee with a monthly target. Set the
common target in :guilabel:`Havi óracél munkatársanként` ("Monthly hour target per employee"), or
derive it from the working calendar with :guilabel:`Havi órakeret a munkanaptárból` ("Monthly hours
from the working calendar").

Individual targets and the history of job offers can be kept in :menuselection:`Dashboards -->
Configuration --> Havi óracélok és állásajánlatok` ("Monthly hour targets and job offers"). The menu
is only shown to users in the group :guilabel:`Vezérlőpultok – közös HR-adatok kezelése`
("Dashboards – manage shared HR data").

Recurring revenue
-----------------

The recurring revenue dashboard keeps the number and the monthly value of the active subscriptions
you can see, once a month when it is opened. It has no value for a month in which nobody opened it.
