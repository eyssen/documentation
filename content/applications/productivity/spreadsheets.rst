:show-content:

============
Spreadsheets
============

.. toctree::
   :titlesonly:

   spreadsheets/workbooks
   spreadsheets/data_sources
   spreadsheets/filters_formulas
   spreadsheets/sharing
   spreadsheets/documents
   spreadsheets/quotation_calculator
   spreadsheets/working_papers
   spreadsheets/dashboards
   spreadsheets/ai
   spreadsheets/spreadsheet_oca

Spreadsheets let you build your own sheets inside the database, with formulas, formatting and
charts, and fill them with live data from the other apps.

.. _spreadsheets/which-app:

Which app do you use?
=====================

Two apps provide spreadsheets. Both appear as :guilabel:`Spreadsheets` on the main screen, so check
the menus to see which one is installed:

.. list-table::
   :header-rows: 1
   :stub-columns: 1
   :widths: 24 38 38

   * -
     - *Spreadsheet · Workbooks*
     - *Spreadsheet Oca*
   * - Menus
     - :guilabel:`Workbooks`, :guilabel:`Templates`
     - :guilabel:`Configuration` with :guilabel:`Spreadsheets Tags`
   * - Access rights
     - Category :guilabel:`Spreadsheets`, with :guilabel:`Spreadsheet user` and
       :guilabel:`Spreadsheet manager`
     - Category :guilabel:`Spreadsheet`, with :guilabel:`User` and :guilabel:`Manager`
   * - Button in list, pivot and graph views
     - :guilabel:`Insert in workbook`
     - :guilabel:`Add to spreadsheet`
   * - Documentation
     - :doc:`spreadsheets/workbooks` and the pages that follow it
     - :doc:`spreadsheets/spreadsheet_oca`

.. warning::
   Install only one of the two apps in a database. They store their spreadsheets in the same place
   but work differently, and there is no tool that converts the spreadsheets of one app to the
   other. If *Spreadsheet Oca* is already in use, download the spreadsheets you need as Excel files
   before you change anything, and try the change on a copy of the database first.

.. _spreadsheets/optional-apps:

Apps around the workbooks
=========================

Install *Spreadsheet · Workbooks* from :menuselection:`Apps`. The features around it are installed
with a switch in the settings, or automatically as soon as everything they need is installed:

.. list-table::
   :header-rows: 1
   :widths: 32 38 30

   * - What it adds
     - How it is installed
     - Needs, besides the workbooks
   * - :doc:`Working papers <spreadsheets/working_papers>` and balances by account tag
     - Automatically
     - The accounting functions for spreadsheets
   * - :doc:`Dashboards made from workbooks <spreadsheets/dashboards>`
     - Automatically
     - The :doc:`Dashboards <dashboards>` app
   * - :doc:`Excel files viewed, compared and edited in the documents <spreadsheets/documents>`
     - Automatically
     - The :doc:`Document Management <documents>` app
   * - :doc:`A workbook for each quotation <spreadsheets/quotation_calculator>`
     - :menuselection:`Sales --> Configuration --> Settings`, :guilabel:`Quotations & Orders`
       section, :guilabel:`Quotation Calculator`
     - The Sales app
   * - :doc:`Formula and report suggestions <spreadsheets/ai>`
     - :menuselection:`Settings --> AI`, :guilabel:`More AI Features` section, :guilabel:`AI in
       Workbooks`
     - The :doc:`AI <ai>` app

The two switches also install the workbooks, if they are not installed yet.

.. note::
   Together with the :doc:`Document Management <documents>` app, the menu of the workbooks is inside
   the Documents app: :menuselection:`Documents --> Spreadsheets`.

.. note::
   The labels inside the workbook editor, and some menus and windows, are in Hungarian in every user
   language. These pages quote such a label as it appears on the screen, followed by its meaning in
   English: :guilabel:`Mentés` ("Save").
