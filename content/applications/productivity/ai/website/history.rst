===================
AI changes and undo
===================

Every website change made by the AI is recorded with what the content looked like before, so it can
be undone in one click: new pages, page and footer edits, new blocks, menu changes, custom CSS,
brand kits applied by the AI, SEO texts, translations and website imports.

The list of changes
===================

Open :menuselection:`Website --> Configuration --> AI changes`. The list shows the
:guilabel:`Applied` changes by default, with the date, the :guilabel:`Kind of change` (for example
:guilabel:`Page edited`, :guilabel:`Footer edited`, :guilabel:`New page`, :guilabel:`SEO` or
:guilabel:`Translation`), a summary, the author and the status. Use the filters :guilabel:`Undone`
and :guilabel:`My changes`, or group by :guilabel:`Kind of change` or :guilabel:`Author`.

The history is never purged: every AI change stays in the list and can be undone later, as long as
the content has not been changed since (or with :guilabel:`Undo anyway`). A website moved to another company
takes its AI change history along.

Undo a change
=============

Click :guilabel:`Undo` on a line, or open the change and click :guilabel:`Undo`, then confirm. The
content touched by the change is put back as it was: the texts and blocks of the page, the menu
items, the CSS, the SEO fields and their translations. Pages and menu items the change created are
removed. The change gets the status :guilabel:`Undone`, with who undid it and when.

You can also undo from the website editor (see :doc:`editor`) or ask the AI panel, for example
"Undo my last website change". The AI then proposes the undo, which you confirm.

To bring an undone change back, open the undo in the list and click :guilabel:`Redo`. If the
content was changed since the undo, the redo is refused; :guilabel:`Redo anyway` overwrites those
later changes. An undo or a redo that brings an embed code back to the page first asks you to
review the code (see :ref:`ai/website/embed-code`).

.. _ai/website/undo-new-page:

Undo a new page or menu item
----------------------------

The undo of a :guilabel:`New page` or a :guilabel:`Menu item added` change removes what the AI
created, and keeps what people made where it can:

- **The page's view.** If another view extends the view of the new page, for example after a change
  in the HTML/CSS editor, the page and its menu item are deleted, and the page's view is archived
  instead of deleted. The message after the undo then adds *The page's view is archived instead of
  deleted: another view extends it.*
- **Menu items made by hand.** Menu items that people added and that link to the page, or that sit
  under a menu item the undo removes, are handled one by one. If you may change it, an item that
  existed before the AI change, or that holds other items or a mega menu, stays without its link to
  the page, and an item under a removed menu item moves up one level (when the removed item is
  not at the top of the menu). The others are deleted with the page or the menu item.

Before you undo such a change, its form says which menu items are concerned, under :guilabel:`This
undo also changes menu items this change did not create:` (*This undo also deletes menu items this
change did not create: …*, *Menu items this change did not create move up a level: …*, *Menu items
this change did not create stay, without their link to the page: …*). The menu items you may not
see are counted, not named. After the undo, the message adds *Menu items this change did not create
were deleted with it, moved up a level or unlinked from its page.*

When the AI is asked to undo a change that archives the page's view or changes menu items that
people made, it always proposes the undo for you to confirm, even with the
:guilabel:`Apply without asking` write mode.

Undoing needs the same rights as the changes: the website designer right and the
:guilabel:`Customize UI & schema` capability. With the :guilabel:`Edit existing website content`
capability, you can undo your own page changes.

When an undo is refused
-----------------------

- **A later AI change touched the same content.** Undo the later change first: always undo the
  newest change first. The message names the later changes.
- **The content was changed by hand since** (in the editor or by another tool). The form shows
  :guilabel:`Changed since this AI change:` with what changed. A normal undo would overwrite that
  work, so it is refused. If you really want the earlier state back, click :guilabel:`Undo anyway`
  and confirm: your later changes are lost, and pages or menu items created by the AI change are
  deleted even if they were edited since. The AI itself never forces an undo.
- **The database refuses the change**, for example because a value is too large or a linked record
  is gone. The message reads *The database refused this change, so nothing was changed.* The page
  stays as it was; the details are in the server log for your administrator. The same message is
  given by the other website changes of the AI (a generated page, SEO texts, a translation, a brand
  kit, an import or its undo) when the database refuses them.

.. note::
   A website import is undone from the import itself, with :guilabel:`Undo import` (see
   :doc:`import`). It is listed here so that later changes can see it, but it has no
   :guilabel:`Undo` button.
