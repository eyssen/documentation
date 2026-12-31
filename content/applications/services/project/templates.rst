=================
Project templates
=================

**Project templates** store the setup you repeat on every similar project: the stages, the tags,
the starting tasks, and whether timesheets and billing are allowed. Creating a project from a
template applies all of it at once.

To use templates, go to :menuselection:`Project --> Configuration --> Settings` and, in the
:guilabel:`Tasks Management` block, enable :guilabel:`Project Templates` (*Create projects with the
stages, tags and tasks of a template*). Installing the :doc:`SLA feature <sla>` enables the setting
as well.

.. _project/templates:

Creating a template
===================

Go to :menuselection:`Project --> Configuration --> Project Templates` and click :guilabel:`New`.
Give the template a unique :guilabel:`Name`, then fill in:

:guilabel:`Stages`
   - :guilabel:`Existing Stages` – pick task stages that already exist in the database.
   - :guilabel:`New Stages` – type the stage names to be created, separated by commas, for
     example `New, In Progress, Paused|, Testing, Closed|`. A name that ends with a `|` character
     creates a **folded** stage in the Kanban view.

:guilabel:`More`
   - :guilabel:`Timesheets` and :guilabel:`Billable` – the corresponding project settings.
   - :guilabel:`Tags` – project tags to apply.
   - :guilabel:`Tasks` – the tasks to create in the new project, **one per line**.
   - :guilabel:`Company` – in a multi-company database, the company the template belongs to.

:guilabel:`Category`
   - :guilabel:`Categories` – the :doc:`project categories <categories>` to apply, and with them the
     optional features of the project. This section is shown when :guilabel:`Project Categories` is
     enabled.

The :guilabel:`sequence` handle in the template list controls the order in which the templates are
offered.

.. screenshot:: services-project-template-form
   :menu: Project ‣ Configuration ‣ Project Templates
   :shows: A project template form named "Field service intervention", with existing stages selected, a comma-separated new-stage list, Timesheets and Billable enabled, tags, three task lines, and a category.
   :highlight: The "New Stages" and "Tasks" fields (red frame).
   :data: Template "Field service intervention"; stages "New, On site|, Invoiced|"; tasks "Site survey", "Intervention", "Handover".
   :module: project
   :notes: English UI, light theme, 1440px width, crop to the form sheet.

Creating a project from a template
==================================

Click :guilabel:`New` in the project list or Kanban view and select the :guilabel:`Template` in
the window that opens. The window then takes over the categories, :guilabel:`Timesheets`, and
:guilabel:`Billable` of the template. When the project is created, eYssen applies the template:

- the existing stages and the newly created stages are added to the project, in the order given;
- the tags and the categories of the template are copied onto the project;
- the tasks listed in the template are created, in the order they appear;
- the :guilabel:`Timesheets` and :guilabel:`Billable` settings are applied.

.. important::
   The template is applied **when the project is created**. Changing the template on an existing
   project, or editing a template afterwards, does not modify projects that already exist.

.. screenshot:: services-project-template-selection
   :menu: Project ‣ Projects ‣ New
   :shows: The window for a new project with the Template field set to "Field service intervention".
   :highlight: The Template field (red frame).
   :data: Project "Boiler maintenance 2026".
   :module: project
   :notes: English UI, light theme, 1440px width, crop to the project settings.

.. seealso::
   - :doc:`categories`
   - :doc:`project_management`
