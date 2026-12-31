=============
Configuration
=============

Field Service is switched on per project by assigning it a :ref:`project category
<project/categories>` that has the field service options enabled. This keeps ordinary projects
untouched while intervention projects get the extra fields, tabs, and buttons.

.. _field_service/settings:

Settings
========

Go to :menuselection:`Project --> Configuration --> Settings`. In the :guilabel:`Tasks Management`
block:

#. Enable :guilabel:`Project Worksheet` and save. This also installs :guilabel:`Project Product`
   and enables :guilabel:`Project Categories` and :guilabel:`Pricelist on Tasks`.
#. Enable :guilabel:`Field Service` (*Mark categories as field service. Their tasks need a location,
   which the worksheet prints*) and save.

.. _field_service/category:

Enabling field service on a category
====================================

Go to :menuselection:`Project --> Configuration --> Project Categories`, add or edit a category,
and tick the options you need:

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Option
     - Effect on the tasks of every project using this category
   * - :guilabel:`Field Service`
     - Makes the :guilabel:`Location` field of the task mandatory, so the technician knows where the
       intervention takes place.
   * - :guilabel:`Worksheet`
     - Gives the customer the :guilabel:`View Timesheet` button on the task in the portal, which
       downloads the :doc:`worksheet <worksheets>`.
   * - :guilabel:`Product`
     - Adds the :guilabel:`Products` tab, where the materials used during the intervention are
       recorded, and the :guilabel:`Create Quotation` button.
   * - :guilabel:`SLA`
     - Applies the :doc:`SLA policies <../project/sla>` of the project to the tasks.

.. screenshot:: services-field-service-category-options
   :menu: Project ‣ Configuration ‣ Project Categories
   :shows: The form (list row in edit mode) of a project category named "Field Service", with the Field Service, Worksheet and Product checkboxes ticked.
   :highlight: The Field Service, Worksheet and Product checkboxes (red frame).
   :data: Demo company; categories "Field Service", "Internal", "Support".
   :module: project, project_worksheet, project_product
   :notes: English UI, light theme, 1440px width, crop to the category row.

.. note::
   An option only appears once its setting is enabled; :guilabel:`SLA` needs
   :doc:`Project SLA <../project/sla>`. Use the :guilabel:`Field Service` filter in the search bar
   of the category list to find the categories that already act as field service categories.

.. _field_service/project:

Assigning the category to a project
===================================

Open a project's settings, and in the :guilabel:`Project Categories` field add the field service
category. A project can carry several categories; the field service behavior is activated as soon as
**one** of them has the corresponding option.

The categories are also shown on the project cards in Kanban view and in the project list, and the
search panel offers a :guilabel:`Category` filter and grouping.

.. tip::
   To create intervention projects that are always configured the same way, add the category to a
   :ref:`project template <project/templates>`. Projects created from that template receive the
   category, the stages, the tags, and the starting tasks automatically.

.. screenshot:: services-field-service-project-categories
   :menu: Project ‣ Projects ‣ (open a project) ‣ Settings
   :shows: The project settings form with the "Project Categories" tag field filled with the "Field Service" tag.
   :highlight: The Project Categories field (red frame).
   :data: Project "Boiler maintenance 2026" with category "Field Service".
   :module: project
   :notes: English UI, light theme, 1440px width, crop to the top of the settings tab.

.. seealso::
   - :doc:`../project/categories`
   - :doc:`../project/templates`
