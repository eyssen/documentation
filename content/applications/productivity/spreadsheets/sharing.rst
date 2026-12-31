=========================
Share outside the company
=========================

The :guilabel:`Megosztás` ("Sharing") panel of a workbook creates links for customers, vendors and
other people who are not internal users. Only the owner and managers with the :guilabel:`Access to
export feature` right see it. To share with colleagues, use the :guilabel:`Sharing` tab of the
workbook form instead (see :ref:`workbooks/access`).

There are three ways to share:

- **frozen values**: the recipient sees the values of the moment the link was made;
- **data entry**: the recipient fills in the cells you selected;
- **live sharing**: the recipient opens the workbook, or chosen sheets, and sees later changes.

Every link has a validity in days, set in :guilabel:`Érvényesség napokban` ("Validity in days"): 7
by default, 30 at most.

.. caution::
   A link that has no recipient can be opened by anyone who receives it, without logging in. Anyone
   can forward it.

.. _workbooks/share-values:

Share frozen values
===================

#. Select the cells and open the :guilabel:`Megosztás` ("Sharing") panel. To share everything, tick
   :guilabel:`Minden munkalap rögzítése formázással és diagramokkal, a rejtett lapokkal együtt`
   ("Freeze every sheet with formatting and charts, including the hidden sheets").
#. Set the validity.
#. To limit the link to one person, enter the ID of their contact in :guilabel:`Partnerazonosító`
   ("Contact ID"). They must then log in to the portal. Without it, the link is public.
#. Click :guilabel:`Link készítése` ("Create link") and send the link.

A selection can have 5,000 rows and 100 columns at most.

.. important::
   When you share every sheet, the hidden sheets are included. Check them first.

.. _workbooks/share-entry:

Let a partner fill in cells
===========================

#. Select the cells to fill in: one rectangle of 2,000 cells at most, without formulas.
#. Tick :guilabel:`Élő adatbevitel a kijelölt cellákba` ("Live entry into the selected cells").
#. Choose what the cells accept: :guilabel:`Szöveg` ("Text"), :guilabel:`Szám` ("Number") or
   :guilabel:`Igen vagy nem` ("Yes or no").
#. Enter the contact ID and create the link.

The recipient logs in, types a value and presses :kbd:`Enter` or leaves the field: the value goes to
your workbook under their name. They can also paste several cells at once. If one of the pasted
values is not valid, none of them is stored.

.. note::
   Create another link after you restore a version or insert, delete or move rows and columns.

.. _workbooks/share-live:

Share live
==========

Tick :guilabel:`Élő megosztás a szerkesztőben` ("Live sharing in the editor") and choose the access:

.. list-table::
   :header-rows: 1
   :widths: 46 54

   * - Option
     - Access
   * - :guilabel:`Portálpartner · szerkesztés` ("Portal partner · editing")
     - One partner edits the whole workbook
   * - :guilabel:`Portálpartner · olvasás` ("Portal partner · reading")
     - One partner reads the whole workbook
   * - :guilabel:`Portálpartner · laponkénti jogosultság` ("Portal partner · rights per sheet")
     - One partner gets the right you set on each sheet
   * - :guilabel:`Portálpartner · aktív lap szerkesztése` ("Portal partner · edit the active sheet")
     - One partner edits the open sheet
   * - :guilabel:`Portálpartner · aktív lap olvasása` ("Portal partner · read the active sheet")
     - One partner reads the open sheet
   * - :guilabel:`Link birtokosa · olvasás` ("Holder of the link · reading")
     - Anyone with the link reads the whole workbook
   * - :guilabel:`Link birtokosa · szerkesztés` ("Holder of the link · editing")
     - Anyone with the link edits the whole workbook

A portal partner needs an active portal account and logs in. Public links are valid for 7 days at
most. Before a link that allows editing is created, a version is saved that you can restore.

.. warning::
   With the options for the whole workbook, the recipient sees every sheet and every formula,
   including the hidden sheets, and all later changes. With :guilabel:`Link birtokosa · szerkesztés`
   ("Holder of the link · editing"), anyone who gets the link can change the workbook without
   logging in.

The whole workbook can only be shared if it has no data sources, locked sheets or images from other
websites, and is not a template. Otherwise, make a copy first with :guilabel:`Műveletek` ("Actions")
and :guilabel:`Másolat rögzített Odoo-adatokkal` ("Copy with frozen Odoo data"), and share the copy.

Rights per sheet
----------------

At first, no sheet is shared. Choose for each sheet:

- :guilabel:`Nincs hozzáférés` ("No access");
- :guilabel:`Élő olvasás` ("Live reading") or :guilabel:`Élő szerkesztés` ("Live editing"): the
  partner sees all cells and formulas of the sheet. Its formulas cannot refer to sheets that are
  not shared live;
- :guilabel:`Rögzített értékek` ("Frozen values"): the values of this moment, without formulas;
- :guilabel:`Rögzített értékek és élő számbevitel` ("Frozen values and live number entry") or
  :guilabel:`Rögzített értékek és élő szövegbevitel` ("Frozen values and live text entry"): the
  partner fills in the range you enter, for example `B2:B20`;
- :guilabel:`Élő adatforrás · olvasás` ("Live data source · reading"): only for a sheet that holds a
  single list.

.. note::
   A live data source shows up to 2,000 records that were loaded when you created the link. The
   partner only sees the records that both you and they may read. Create another link to include
   records added later. A link can have five such sheets at most.

Withdraw a link
===============

The panel lists the links of the workbook. Click :guilabel:`Visszavonás` ("Withdraw") next to a
link, or :guilabel:`A munkafüzet saját linkjeinek visszavonása` ("Withdraw the links of the
workbook"). On the workbook form, :guilabel:`Revoke public links` does the same for all links.
Archiving the workbook also ends them.

Files that a recipient has already downloaded are not affected.
