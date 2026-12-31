==============================
AI help in the workbook editor
==============================

The AI can suggest a formula, or prepare a list or a pivot table from a description. Nothing is
added to the workbook until you accept it.

To install it, go to :menuselection:`Settings --> AI`, enable :guilabel:`AI in Workbooks` in the
:guilabel:`More AI Features` section, and click :guilabel:`Save`. The workbooks are installed along
with it if needed. The :doc:`AI <../ai>` app needs a :doc:`configured provider
<../ai/models_and_providers>`. The
:guilabel:`AI-asszisztens` ("AI assistant") section is only shown to people who can edit the
workbook and are allowed to ask the AI.

Suggest a formula
=================

#. Select the cell for the result and open :guilabel:`Műveletek` ("Actions").
#. In :guilabel:`Mit számoljunk ki?` ("What should we calculate?"), describe the calculation and
   name the cells, for example `Add up C2:C40 where column B is Paid`.
#. Click :guilabel:`Képlet javaslata` ("Suggest formula").
#. Check the formula, then click :guilabel:`Beszúrás` ("Insert").

The formula can only use calculation functions and the sheets of the open workbook.

Suggest a report
================

#. Choose the type of record in :guilabel:`Riport modellje` ("Report model").
#. Describe the report, for example `Untaxed amount by salesperson and month`.
#. Click :guilabel:`Riportterv` ("Report plan").

The proposed list or pivot table opens in the :guilabel:`Adatok` ("Data") panel. Check the fields
and filters, change what is needed and insert it. You need the :guilabel:`Access to export feature`
right.

What is sent to the AI
======================

Only your description is sent, and for a report also the field names of the record type you chose.
The content of the cells and the records is not sent.

.. caution::
   Text that you type in the description does go to the AI provider. Do not enter customer data
   there unless your company allows it for that provider.
