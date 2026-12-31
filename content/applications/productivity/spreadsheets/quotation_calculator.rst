====================
Quotation calculator
====================

A quotation calculator is a workbook that belongs to one quotation. It shows the lines of the
quotation, lets you calculate prices or quantities with formulas, and writes the results back.

To install it, go to :menuselection:`Sales --> Configuration --> Settings`, enable
:guilabel:`Quotation Calculator` in the :guilabel:`Quotations & Orders` section, and click
:guilabel:`Save`. The workbooks are installed along with it if needed. To use it, you need the
:guilabel:`Spreadsheet user` level and the right to edit the quotation.

Open the calculator
===================

Open a quotation, click the :icon:`fa-cog` :guilabel:`Actions` button and select
:guilabel:`Quotation calculator`. The first time, the calculator is created; after that, the same
workbook opens. Everyone who can edit the quotation and uses workbooks can edit its calculator.

The quotation lines are on their own sheet and stay connected to the quotation. This list and its
filter cannot be deleted. Use other sheets for your calculation.

Start from a template
---------------------

To give every calculator the same structure, prepare a workbook, make it a :guilabel:`Template`, and
select it in the calculator template field of a :doc:`quotation template
</applications/sales/sales/sales_quotations/quote_template>`. The calculators of quotations with
that quotation template then start as a copy of it.

Write results back
==================

You can write to the lines while the order is a quotation, is not locked and belongs to the active
company. The available fields are :guilabel:`Quantity`, :guilabel:`Unit price`, :guilabel:`Discount
%` (only if you may give discounts), :guilabel:`Description`, :guilabel:`Lead time` and
:guilabel:`Sequence`.

#. Select the cell with the result and open :guilabel:`Műveletek` ("Actions").
#. Under the field to change, choose the quotation line.
#. Click :guilabel:`Preview change`, check the old and the new value, and confirm.

:guilabel:`Érték beolvasása` ("Read value") does the opposite: it copies the current value of the
line to the cell.

.. screenshot:: productivity-workbooks-quotation-calculator
   :menu: Sales ‣ Orders ‣ Quotations ‣ (open a quotation) ‣ Actions ‣ Quotation calculator
   :shows: The calculator of a quotation with a calculation sheet, and the "Műveletek" panel with the Unit price block, the selected quotation line and the "Preview change" button.
   :highlight: The "Preview change" button (red frame).
   :data: Quotation S00025 with three lines, unit price calculated from cost and margin.
   :notes: English UI, light theme, 1440px width.

Connect cells to lines
----------------------

To write the same cells again later, save the connection with :guilabel:`Kapcsolat mentése` ("Save
connection"). For a column of results, select the cells and click :guilabel:`Kijelölés
összekapcsolása sorban` ("Connect the selection in order"): the first cell goes to the first line,
the second to the second, up to 100 lines.

A connected cell can also be written when you leave the workbook, with :guilabel:`Visszaírás
kilépéskor` ("Write back on exit"). You approve the value first. The approval is valid for five
minutes and ends when the workbook changes. :guilabel:`Ajánlat frissítése` ("Update quotation")
writes the approved values at once, and :guilabel:`Elvetés` ("Discard") drops them.

You can also connect a cell from its context menu: right-click the cell and choose
:guilabel:`Ajánlati mező kapcsolása` ("Connect quotation field").

A connection belongs to one quotation line. To connect a cell to a position in the list instead,
open :guilabel:`Kapcsolat listapozíció alapján` ("Connection by list position") under the field in
the :guilabel:`Műveletek` ("Actions") panel, choose the list, and enter the :guilabel:`Sorszám`
("Number") of the line; the first line is 1. After the list is sorted again, the cell writes to the
line that is now at this position. If the line changes after your approval, you have to approve
again.

To change a saved connection, click :guilabel:`Kapcsolat szerkesztése` ("Edit connection").

Changes are logged in the chatter of the workbook.

Other fields of the line
------------------------

An administrator can allow more fields in :menuselection:`Spreadsheets --> Approved write-back
fields`. Tick :guilabel:`Csak az ajánlatkalkulátorban` ("Only in the quotation calculator") on the
field. See :ref:`workbooks/write-back`.

What happens to the calculator
==============================

- When you duplicate a quotation, its calculator is duplicated too, and points to the lines of the
  copy.
- When you select another quotation template, the calculator is archived, and the next one starts
  from the template you selected.
- When you delete a quotation, its calculator is deleted. A calculator that is filed in a document
  folder is archived instead.
