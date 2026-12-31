======================
Workbooks in documents
======================

When the :doc:`Documents <../documents>` app and the workbooks are both installed, Excel files can
be opened, compared and edited in the browser, wherever they are: in a folder or attached to a
record. The part that connects the two is installed automatically.

The menu of the workbooks is then inside the Documents app, under :menuselection:`Documents -->
Spreadsheets`. Every user of the workbooks also gets access to the Documents app.

View an Excel file
==================

Click an Excel file (XLSX, XLSM) to see it as a workbook in the viewer. Everybody who may read the
file sees it, also without access to the workbooks. Nothing can be changed there. XLS, ODS and CSV
files are shown as a simple table; :guilabel:`Open as XLSX Copy` saves such a file as an Excel file
next to it, which you can then edit.

.. _spreadsheets/documents/edit:

Edit an Excel file
==================

#. Open the file in the viewer and click :guilabel:`Edit`. You need the right to change the file,
   access to the workbooks, and the right to export data.
#. If the editor cannot keep everything that is in the file, a window lists what would be missing
   after you save, for example comments in cells, macros or some charts. Click :guilabel:`Edit` to
   go on, or :guilabel:`Edit a Copy` to leave the file as it is and work in a new one.
#. Make your changes. They are stored in the workbook of the file, which is the same for everybody
   who edits it.
#. Click :guilabel:`Save to File` to write them into the Excel file. The content before stays as a
   :ref:`version <documents/versions>`. :guilabel:`Save as New Version` does the same and lets you
   give the version a name.

The line under the title shows the name and the version of the file, and whether your changes are
already in it. The file itself changes only when you save: who only opens or downloads it does not
see the unsaved changes. The editor asks before you leave with unsaved changes.

.. screenshot:: productivity-workbooks-documents-edit
   :menu: Documents ‣ Documents ‣ (open an Excel file) ‣ Edit
   :shows: The editor with an Excel file: the buttons "Save to File" and "Save as New Version" and the line with the file name, the version and the status "There are changes here that are not in the file yet".
   :highlight: The two save buttons and the status line.
   :data: File "Price list 2026.xlsx" in the folder "Contracts", with one changed cell.
   :module: document_management_spreadsheet
   :notes: English UI, light theme, 1440px width.

.. note::
   - Only a copy can be edited of a file with macros (XLSM) and of a template (XLTX). Files
     protected with a password cannot be edited.
   - The formulas in a workbook that comes from an Excel file do not read data of your database.
   - Such a workbook cannot be published, or used as a dashboard or a template. Share, rename, move
     and delete the file instead.

When the file has changed
-------------------------

If somebody uploads or restores another content of the file, its workbook takes it over. If the
workbook has changes that are not in the file yet, a message offers a choice:

- :guilabel:`Save as Copy` keeps what you see in a new file;
- :guilabel:`Load New Content` shows what is in the file now. Your changes stay among the earlier
  states of the workbook.

Compare two versions
====================

Open the versions of an Excel file, and click :guilabel:`Compare` in the menu of a version. The two
versions are compared cell by cell. The list shows the new, changed and deleted cells and sheets;
click a line to see the cell. Only the contents are compared, not colors, formats, charts and
pictures.

Versions and earlier states
===========================

The :guilabel:`Verziók` ("Versions") panel of the editor has up to three lists: the
:guilabel:`Versions of the file`, the :guilabel:`Earlier states of the workbook`, and the
:guilabel:`Single changes`. After you restore an earlier state or a single change, click
:guilabel:`Save to File` to bring it into the file.

Before you uninstall
====================

To uninstall the connection, an administrator first closes the workbooks of the files under
:menuselection:`Settings --> Apps --> Keep or Export Documents`, with :guilabel:`Close the
Workbooks`. The files and their versions stay; the notes, discussions and earlier states of the
workbooks are deleted.
