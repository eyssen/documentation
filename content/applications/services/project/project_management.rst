:show-content:
:hide-page-toc:

==================
Project management
==================

eYssen Project uses the **Kanban** project management system. This means all projects are broken
down into tasks, which are categorized on a whiteboard according to what production phase they are
in.

.. admonition:: Did you know?

   The word **Kanban** comes from Japanese and refers to the "visual board" management method.

.. _project_management/configuration:

Configuration
=============

Open the **Project** app and click :guilabel:`Create` to start a new project. Enter a
:guilabel:`Name` for your project and click :guilabel:`Create Project`.

You can customize your existing **projects** from the dashboard by clicking the drop-down toggle
button (:guilabel:`⋮`) on your project's **card**.

.. screenshot:: services-project-card-menu
   :menu: Project ‣ Projects
   :shows: A project card on the Kanban dashboard with its vertical-ellipsis menu open, showing the View, Settings, Reporting and colour sections.
   :highlight: The open card menu (red frame).
   :data: Project "Boiler maintenance 2026".
   :module: project
   :notes: English UI, light theme, 1440px width, crop to the card and its open menu.

This enables a new menu divided into four parts:

- :guilabel:`View`: see an overview of your project's components, such as its :guilabel:`Tasks`,
  :guilabel:`Milestones` and :guilabel:`Project Updates`. Depending on which apps you have
  activated, more options may be available, such as :guilabel:`Documents`. All uploaded files can be
  found under this menu, as well as in the **Documents** app, under :guilabel:`Projects`;
- :guilabel:`Reporting`: analyze your project's progress and profitability through graphics and
  statistics;
- **Color**: make a line of color appear on the left side of the card so that your project is more
  recognizable;
- :guilabel:`Settings`: you can change the following:

  - the :guilabel:`Name` of the project;
  - the :guilabel:`Name of the tasks` found under that project;
  - the :guilabel:`Customer` for whom the project is intended;
  - the :guilabel:`Tags` used for filtering;
  - the :guilabel:`Company` responsible for the project;
  - the employee designated as :guilabel:`Project Manager`;
  - the :guilabel:`Planned Date` of the project;
  - the total :guilabel:`Allocated Hours` for that project.

Additionally, you can mark the project as :guilabel:`Favorite`, allowing you to find it using the
:guilabel:`My Favorites` filter on the Kanban view;

.. screenshot:: services-project-settings-form
   :menu: Project ‣ Projects ‣ (open a project) ‣ Settings
   :shows: The project settings form with the project name, the customer, the company, the project manager, the planned date and the allocated hours, and the Favorite star.
   :highlight: The Project Manager, Planned Date and Allocated Hours fields (red frame).
   :data: Project "Boiler maintenance 2026", manager "Mitchell Admin", 120 allocated hours.
   :module: project
   :notes: English UI, light theme, 1440px width, crop to the top of the form.

Further settings are available under the :guilabel:`Settings` tab. Most of them are *only* available
depending on the activated apps.

Visibility and collaboration
----------------------------

eYssen allows you to set visibility settings for each project, enabling you to make your project
available to everyone in your organization or restrict access to certain internal or external users.

To do so, go to the project's :guilabel:`Settings` tab and choose the desired :guilabel:`Visibility`
option:

- :guilabel:`Invited internal users (private)`: Only users following the project and users with the
  Project Administrator :doc:`access right </applications/general/users/access_rights>` can
  access the project and its tasks.
- :guilabel:`All internal users`: All internal users can access the project and all of its tasks.
- :guilabel:`Invited portal users and all internal users (public)`: All internal users can access
  the project and all of its tasks. When following a project, :doc:`portal users
  </applications/general/users/portal>` only have access to the specific tasks they are following.
  This option is selected by default.

Inviting external users
-----------------------

To invite external users, make sure that :guilabel:`Invited portal users and all internal users
(public)` is selected, then click :guilabel:`Share Project` at the top of the project’s settings.
The following options are available:

- Copy and share the :guilabel:`Public Link` displayed at the top of the pop-up window. Anyone with
  this link can access the project in read mode.
- Or click :guilabel:`Add a line`, select a :guilabel:`Collaborator`, choose the
  :guilabel:`Access Mode`, and check the box to send an invitation to their email address.

  There are three types of :guilabel:`Access Mode` for collaborators:

  - :guilabel:`Read`: Collaborators can view tasks but cannot edit them.
  - :guilabel:`Edit with limited access`: Collaborators can view and edit the tasks they follow.
  - :guilabel:`Edit`: Collaborators can view and edit all tasks.

To revoke an invited collaborator's access, click :guilabel:`Share Project` at the top of the
project’s settings, then click the :icon:`fa-trash-o` :guilabel:`(trash)` icon.

.. note::
   Internal users without access to the project can still access a task if the URL has been shared
   with them. For projects set as :guilabel:`Invited internal users (private)`, they must also
   be a follower of the task.

Scheduling activities
=====================

You can schedule **activities** (ex. :guilabel:`Call`, :guilabel:`Meeting`, etc.) per project by
clicking on the **clock** icon on a project. Doing so opens a list with already scheduled activities
and allows planning **new** activities by clicking :guilabel:`+ Schedule an activity`. On the pop-up
window, select the :guilabel:`Activity Type`, enter a :guilabel:`Summary` for that activity, a
:guilabel:`Due Date`, and assign it to an employee. According to the :guilabel:`Activity Type`, you
may have **additional options** available.

.. note::
   If an activity is **already** scheduled, the icon may change to a **phone**, **group of people**,
   or other.

.. _project/project-management/top-bar:

Top bar
=======

In project management, reviewing the various records and documents related to a project is often
necessary. eYssen Project’s **top bar** provides quick access to these essential resources. You can
customize each project's top bar to match its specific needs.

To set up the top bar for a project, go to the :guilabel:`Project` app, click the project's card,
then click the top bar :icon:`fa-sliders` :guilabel:`(sliders)` button. In the bar that appears
above the search bar, click the :icon:`fa-sliders` :guilabel:`(sliders)` button to select the records
you want to display, such as timesheets, sales orders, invoices, documents, dashboards, etc.

You can then click the buttons to access the related records without leaving the Project app. To
return to your project tasks' Kanban view, click the :guilabel:`Tasks` button in the top bar.

.. screenshot:: services-project-top-bar
   :menu: Project ‣ Projects ‣ (open a project)
   :shows: The top bar above the task Kanban view, with the sliders button clicked and the selection menu of the records to display open.
   :highlight: The open selection menu (red frame).
   :data: Project "Boiler maintenance 2026" with timesheets and sales orders available.
   :module: project
   :notes: English UI, light theme, 1440px width, crop to the top bar and the open menu.

Custom top bar buttons
----------------------

You can also create your own buttons to access more specific views:

#. Click an existing top bar button to access the view.
#. Customize the view with keywords, filters, and grouping options using the search bar.
#. Click the :icon:`fa-sliders` :guilabel:`(sliders)` button in the top bar and select
   :guilabel:`Save View`.
#. Edit the default button name if necessary, then enable :guilabel:`Shared` if you want to share
   the button with other users.

.. _project_management/settings:

Application settings
====================

Go to :menuselection:`Project --> Configuration --> Settings` to switch on the optional features of
the app:

:guilabel:`Tasks Management`
   - :guilabel:`Recurring Tasks` – auto-generate the tasks of regular activities. See
     :doc:`tasks/recurring_tasks`.
   - :guilabel:`Task Dependencies` – determine the order in which tasks must be performed. See
     :doc:`tasks/task_dependencies`.
   - :guilabel:`Project Stages` – track the progress of the projects themselves, not only of their
     tasks.
   - :guilabel:`Milestones` – track the major progress points that must be reached.
   - :guilabel:`Task Priority Levels` – four priorities instead of a single star. See
     :ref:`project/tasks/priorities`.
   - :guilabel:`Project Categories` – group projects by category. See :doc:`categories`.
   - :guilabel:`Field Service` – shown when :guilabel:`Project Worksheet` is installed. See
     :doc:`../field_service/configuration`.
   - :guilabel:`Project Templates` – create projects from a template. See :doc:`templates`.
   - :guilabel:`Pricelist on Tasks` – see :ref:`project/task-pricelist`.
   - :guilabel:`Project SLA` – deadlines and escalation for tasks. See :doc:`sla`.
   - :guilabel:`Project Product` – record the products used on tasks. See
     :doc:`../field_service/product_management`.
   - :guilabel:`Project Worksheet` – printable and signable reports of tasks. See
     :doc:`../field_service/worksheets`.
   - :guilabel:`Gantt Chart of the Tasks` – tasks on a timeline. See :doc:`gantt_planning`.

:guilabel:`Time Management`
   - :guilabel:`Timesheets` – log the time spent on projects and tasks. See :doc:`../timesheets`.

:guilabel:`Analytics`
   - :guilabel:`Customer Ratings` – ask customers to rate the work done on their tasks.

.. screenshot:: services-project-settings-page
   :menu: Project ‣ Configuration ‣ Settings
   :shows: The Project settings page with the Tasks Management, Time Management and Analytics blocks and their options.
   :highlight: The Tasks Management block (red frame).
   :data: Recurring Tasks, Task Dependencies, Project Stages, Milestones, Task Priority Levels, Project Categories, Project Templates, Timesheets and Customer Ratings all enabled.
   :module: project, hr_timesheet
   :notes: English UI, light theme, 1440px width, crop to the settings blocks.

The :guilabel:`Configuration` menu also holds the lists that these features rely on:
:guilabel:`Project Stages`, :guilabel:`Task Stages`, :guilabel:`Tags`, :guilabel:`Activity Types`,
and :guilabel:`Activity Plans`.

.. _project_management/ratings:

Customer ratings
================

Once :guilabel:`Customer Ratings` are enabled, open a project, go to the :guilabel:`Settings` tab,
and tick :guilabel:`Customer Ratings`. Then choose when the rating request is sent:

- :guilabel:`Rating when reaching a stage` – the request is sent as soon as the task reaches a
  stage on which a rating email template is defined;
- :guilabel:`Periodical rating` – requests are sent at the chosen :guilabel:`Frequency` for as long
  as the task stays in such a stage.

The rating email template is set on the task stage. The ratings received are shown on the task, on
the project card, and in :menuselection:`Project --> Reporting --> Customer Ratings`.

.. _project_management/reporting:

Reporting
=========

:menuselection:`Project --> Reporting` offers:

- :guilabel:`Tasks Analysis` – the tasks of all your projects in list, pivot, and graph views, to
  compare volumes, allocated hours, and lead times across projects, assignees, stages, and
  customers;
- :guilabel:`Customer Ratings` – the ratings received, when the feature is enabled;
- :guilabel:`SLA Analysis` – with :guilabel:`Project SLA` installed, see :doc:`sla`.

.. toctree::
   :titlesonly:

   project_management/project_dashboard
   project_management/project_profitability
