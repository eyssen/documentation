====================
Workbooks in folders
====================

The *Spreadsheet · Document management* app connects the workbooks with the :doc:`Documents
<../documents>` app: you can open Excel and CSV files as workbooks, and keep workbooks in folders.
Install it from :menuselection:`Apps`. It needs *Spreadsheet · Workbooks* and *Document Management*.

Open a file as a workbook
=========================

Select or open an XLSX, CSV or ``.osheet.json`` file in :menuselection:`Documents --> Documents` and
use the :icon:`fa-cog` :guilabel:`Actions` menu:

- :guilabel:`Munkalapok előnézete` ("Preview of the sheets") shows the content without changing
  anything. In the chatter, the table icon of an attachment does the same;
- :guilabel:`Open in workbook` opens the file in the editor;
- :guilabel:`Átalakítás munkafüzetté` ("Convert to workbook") lets you choose how to convert it.

Convert a file
--------------

In :guilabel:`Átalakítás` ("Conversion"), choose:

- :guilabel:`Önálló másolat` ("Independent copy"): the workbook has no connection with the file;
- :guilabel:`Forráskapcsolat megtartása` ("Keep the link to the source"): the workbook stays
  connected to the file and its folder. This is the default;
- :guilabel:`Forráskapcsolat és az eredeti elrejtése a mappából` ("Link to the source, and hide the
  original from the folder").

With a connected workbook, you can also take over the readers, editors and folder rights of the
file, and let the workbook follow later changes of the internal rights. For a CSV file, check the
encoding and the separator with :guilabel:`Előnézet` ("Preview") before you convert.

Create a workbook in a folder
=============================

On the folder form, click :guilabel:`Új munkafüzet` ("New workbook"). Choose a template or leave the
field empty, enter a name and click :guilabel:`Létrehozás` ("Create"). The button is not available
on automatic folders. The :guilabel:`Workbooks` button lists the workbooks of the folder.

A document manager can set who has access to the workbooks of a folder in
:guilabel:`Munkafüzet-olvasók` ("Workbook readers") and :guilabel:`Munkafüzet-szerkesztők`
("Workbook editors"). These groups only apply to a workbook when :guilabel:`A mappa és szülőmappái
csoportjai is hozzáférnek` ("The groups of the folder and its parent folders also have access") is
ticked in its :guilabel:`Sharing` tab.

.. screenshot:: productivity-workbooks-documents-tab
   :menu: Spreadsheets ‣ Workbooks ‣ (open a workbook linked to a document)
   :shows: The Sharing tab of a workbook with the "Dokumentumok" group: the folder, the document, the original document, the option for folder groups and the shortcut folders.
   :highlight: The "Dokumentumok" group (red frame).
   :data: Workbook "Price list 2026" in the folder "Contracts".
   :notes: English UI, light theme, 1440px width.

To show a workbook in more folders, add them in :guilabel:`Parancsikonok ezekben a mappákban`
("Shortcuts in these folders"). A shortcut does not give access to the workbook.

Keep the file up to date
========================

When a workbook is linked to a document, :guilabel:`Mentés` ("Save") in the editor also updates the
file. Changes that are only synchronized do not.

If someone replaced the file in the meantime, saving is refused, so that their file is not
overwritten. To continue with that file, click :guilabel:`Munkafüzet cseréje a fájl új verziójára`
("Replace the workbook with the new version of the file") on the workbook form.

.. important::
   To remove a linked workbook, archive it with :guilabel:`Kapcsolt munkafüzet archiválása`
   ("Archive linked workbook") on the document. If you then delete the archived workbook, its linked
   file is deleted too. The file that was originally converted is kept.
