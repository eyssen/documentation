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

Install *Spreadsheet · Workbooks* from :menuselection:`Apps`. The other apps extend it:

.. list-table::
   :header-rows: 1
   :widths: 30 30 16 24

   * - App
     - Needs, besides the workbooks
     - Installed automatically
     - What it adds
   * - *Spreadsheet · Workbook Accounting*
     - The accounting functions for spreadsheets
     - Yes
     - :doc:`Working papers <spreadsheets/working_papers>` and balances by account tag
   * - *Spreadsheet · Workbook Dashboards*
     - The :doc:`Dashboards <dashboards>` app
     - Yes
     - :doc:`Dashboards made from workbooks <spreadsheets/dashboards>`
   * - *Spreadsheet · Document management*
     - The :doc:`Documents <documents>` app
     - No
     - :doc:`Workbooks in folders <spreadsheets/documents>`
   * - *Spreadsheet · Quotation calculator*
     - The Sales app
     - No
     - :doc:`A workbook for each quotation <spreadsheets/quotation_calculator>`
   * - *Spreadsheet · AI assistance*
     - The :doc:`AI <ai>` app
     - No
     - :doc:`Formula and report suggestions <spreadsheets/ai>`

An app that is installed automatically appears as soon as everything it needs is installed.

.. note::
   The labels inside the workbook editor, and some menus and windows, are in Hungarian in every user
   language. These pages quote such a label as it appears on the screen, followed by its meaning in
   English: :guilabel:`Mentés` ("Save").
