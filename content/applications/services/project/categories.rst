==================
Project categories
==================

**Project categories** classify your projects and, at the same time, switch on the optional
features of a project. A category is a colored tag that carries a set of options; every project
that uses the category inherits those options, and so do its tasks.

To use categories, go to :menuselection:`Project --> Configuration --> Settings` and, in the
:guilabel:`Tasks Management` block, enable :guilabel:`Project Categories` (*Group projects by
category*). Installing :guilabel:`Project SLA`, :guilabel:`Project Product`, or
:guilabel:`Project Worksheet` from the same block enables the setting as well.

.. _project/categories:

Creating a category
===================

Go to :menuselection:`Project --> Configuration --> Project Categories` and click :guilabel:`New`.
Fill in the :guilabel:`Project Category` name, pick a :guilabel:`Color`, and set the options you
want the category to enable:

.. list-table::
   :header-rows: 1
   :widths: 25 45 30

   * - Option
     - What it adds to the projects and tasks
     - Available when this setting is enabled
   * - :guilabel:`Field Service`
     - Makes the intervention :guilabel:`Location` of the tasks mandatory.
     - :guilabel:`Project Worksheet`, then :guilabel:`Field Service`
   * - :guilabel:`Worksheet`
     - The :guilabel:`View Timesheet` button of the customer portal, which downloads the
       :doc:`worksheet <../field_service/worksheets>`.
     - :guilabel:`Project Worksheet`
   * - :guilabel:`Product`
     - The :guilabel:`Products` tab on the task, and the quotation creation.
     - :guilabel:`Project Product`
   * - :guilabel:`SLA`
     - The :doc:`SLA policies <sla>` and the :guilabel:`SLAs` tab on the task.
     - :guilabel:`Project SLA`

Category names must be unique. Categories you no longer use can be archived instead of deleted, so
that existing projects keep their history.

.. screenshot:: services-project-category-list
   :menu: Project ‣ Configuration ‣ Project Categories
   :shows: The project category list in edit mode with three categories ("Field Service", "Support", "Internal") and the option checkbox columns.
   :highlight: The option checkbox columns (red frame).
   :data: Demo company "YourCompany HU"; categories "Field Service" (Field Service, Worksheet, Product ticked), "Support" (SLA ticked), "Internal" (none ticked).
   :module: project, project_worksheet, project_product, project_sla
   :notes: English UI, light theme, 1440px width, crop to the list.

Using categories on projects
============================

Open a project's settings and add one or more categories in the :guilabel:`Project Categories`
field. The categories are then displayed:

- on the project cards in Kanban view and as a column in the project list;
- in the search panel of the project list, where :guilabel:`Category` is available both as a filter
  field and as a grouping;
- on every task of the project, in the :guilabel:`Project Categories` field.

A project takes on a feature as soon as **at least one** of its categories enables it, so features
can be combined by adding several categories.

.. tip::
   Add the categories to a :ref:`project template <project/templates>` so that new projects are
   created with the right features already switched on.

.. _project/task-pricelist:

Pricelist on tasks
==================

To quote the work of a task at the customer's prices, enable :guilabel:`Pricelist on Tasks` in the
:guilabel:`Tasks Management` block of :menuselection:`Project --> Configuration --> Settings`
(*Take the pricelist of the customer over to new tasks and always show the customer*). Installing
:guilabel:`Project Product` or :guilabel:`Project Worksheet` enables it as well.

The :guilabel:`Customer` field is then always shown on the task, and a :guilabel:`Pricelist` field
is added to it, shown when pricelists are enabled for sales. When a :guilabel:`Customer` is
selected, the customer's pricelist is filled in automatically; it can be changed manually
afterwards. Tasks that are :guilabel:`Done` or :guilabel:`Canceled` keep the pricelist they had.

The pricelist determines the prices of the :ref:`products used on the task
<field_service/products-tab>` and the currency of the quotation created from it.

.. seealso::
   - :doc:`templates`
   - :doc:`sla`
   - :doc:`../field_service/configuration`
