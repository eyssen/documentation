====================
Filters and formulas
====================

.. _workbooks/filters:

Global filters
==============

A global filter applies to several data sources at once, for example one period for a list, a pivot
table and two charts.

#. Open the :guilabel:`Szűrők` ("Filters") panel and click :guilabel:`Új szűrő` ("New filter").
#. Enter a label and choose the type: :guilabel:`Szöveg` ("Text"), :guilabel:`Dátum` ("Date"),
   :guilabel:`Kapcsolat` ("Relation"), :guilabel:`Szám` ("Number"), :guilabel:`Igen vagy nem` ("Yes
   or no") or :guilabel:`Választólista` ("Selection list").
#. For each data source, check the proposed field. A source without a field is not filtered.
#. In :guilabel:`Alapérték megnyitáskor` ("Default when opened"), choose the value that applies when
   the workbook is opened. A relation to users also offers :guilabel:`Aktuális felhasználó`
   ("Current user").
#. Click :guilabel:`Alkalmazás` ("Apply").

A date filter can use a date range, a relative period such as the last 30 days, a rolling period or
a fixed period. For a comparison, set the offset of a source to `-1`: the source then shows the
previous period.

When you choose another value in a filter, only your own view changes. To change the default for
everyone, edit the filter.

:guilabel:`Aktív szűrők használata a többi megnyitott munkafüzetemben` ("Use the active filters in
my other open workbooks") passes your current filters to workbooks that read cells from this one. It
only works in your browser and ends when you close the workbook.

.. _workbooks/formulas:

Formulas for live data
======================

Each data source has a number, which you use in the formulas. The number is shown in the
:guilabel:`Adatok` ("Data") panel.

.. list-table::
   :header-rows: 1
   :widths: 48 52

   * - Formula
     - Result
   * - ``=ODOO.LIST(1)``
     - All columns of list 1. ``=ODOO.LIST(1,20)`` returns the first 20 rows
   * - ``=ODOO.LIST(1,3,"name")``
     - One value: the field of the third row
   * - ``=ODOO.ROWS(1,"name",1000)``
     - One column of the list, up to 1,000 rows
   * - ``=ODOO.LIST.HEADER(1,"name")``
     - The title of a column
   * - ``=PIVOT(1)``
     - The whole pivot table 1
   * - ``=PIVOT.VALUE(1,"amount:sum","city","Budapest")``
     - One value of the pivot table
   * - ``=PIVOT.HEADER(1,"#city",2)``
     - The second group title of the pivot table
   * - ``=ODOO.FILTER.VALUE("Period")``
     - The value of the global filter with that label
   * - ``=ODOO.FILTER.LABEL("Status")``
     - The value of a filter as people read it, for example in a report title

When the accounting functions are installed, you can also read account balances with
``ODOO.BALANCE``, ``ODOO.DEBIT``, ``ODOO.CREDIT``, ``ODOO.RESIDUAL`` and ``ODOO.PARTNER.BALANCE``,
and the fiscal year with ``ODOO.FISCALYEAR.START`` and ``ODOO.FISCALYEAR.END``. For balances by
account tag, see :doc:`working_papers`.

.. _workbooks/named-ranges:

Named ranges
============

A name makes a formula easier to read. Select the cells, open :guilabel:`Műveletek` ("Actions"),
enter the name under :guilabel:`Elnevezett tartományok` ("Named ranges") and click
:guilabel:`Hozzáadás` ("Add"). The name starts with a letter or an underscore, has no spaces and
does not look like a cell address.

.. example::
   If the cells are named `Amount`, ``=SUM(Amount)`` adds them up.

.. _workbooks/linked-cells:

Cells from another workbook
===========================

A formula can read a cell or a range from another workbook. Write the title of the workbook in
square brackets, then the sheet and the address::

   =INDIRECT("[Sales forecast]Sheet1!B4")
   =SUM(INDIRECT("[Sales forecast]Sheet1!B2:B20"))

The value is read with your own access rights. The formula returns an error when:

- you cannot read the other workbook, or you do not have the :guilabel:`Access to export feature`
  right;
- several workbooks you can read have the same title;
- the sheet or the address does not exist.

The other workbook is read with the default values of its filters.
