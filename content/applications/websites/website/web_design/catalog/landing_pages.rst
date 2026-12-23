.. _website/catalog/landing-pages:

=============
Landing pages
=============

A landing page of the :doc:`eYssen Catalog <../catalog>` is a set of 2 to 12 matching blocks that
you insert in one step.

Insert a landing page
=====================

#. To use a separate address, first :ref:`create an empty page <website/pages/page_creation>`. The
   catalog adds the blocks to the page you are editing; it does not create a page.
#. Click :guilabel:`Edit`, open the :guilabel:`Insert a block` popup, and go to
   :menuselection:`eYssen Catalog --> Landing pages`.
#. Click a preview to see the whole page, on desktop and on mobile. Under :guilabel:`More`, the
   blocks are listed in their order. The search also finds a landing page by the tags of its blocks.
#. Click the insert button, which shows the number of blocks (e.g., :guilabel:`Insert 8 blocks`).

A landing page cannot be customized before insertion. Afterwards, edit, move, duplicate or delete
each block separately. One undo removes the whole landing page again.

If the page has no main title yet, the title of the opening block becomes the main title (H1) of the
page.

.. note::
   Only landing pages whose blocks can all be inserted at the chosen place are listed. Popups are
   not part of landing pages; insert them separately (see :doc:`popups`).

.. screenshot:: website-catalog-landing-page-preview
   :menu: Website ‣ Edit ‣ Blocks ‣ (a category) ‣ eYssen Catalog ‣ Landing pages
   :shows: An enlarged landing page in the catalog, with "Back to blocks", the "Desktop" and "Mobile" buttons and the "Insert 8 blocks" button above the preview.
   :highlight: The "Desktop" and "Mobile" buttons and the insert button (red frames).
   :data: A connected database, a landing page of eight blocks.
   :notes: English UI, light theme, 1440px width, crop to the popup.

Links between the sections
==========================

In many landing pages, the button of the opening block leads to the second section. Longer pages can
have a small menu in the opening block, with links to further sections. The links work within the
inserted landing page, also if you insert the same one twice.

- When you change the short label above the title of a section, a link with the same text changes
  too. A link text that you wrote yourself is kept.
- When you delete a section that the opening block links to, :guilabel:`Remove the linked section?`
  lists the links that are deleted with it. Confirm with :guilabel:`Remove section and links`.
- When you duplicate the opening block, the copied links still lead to the original sections.

The other buttons lead to the contact form by default. Adapt them before you publish the page (see
:ref:`website/catalog/links`).

.. tip::
   When you select a section, its options are titled :guilabel:`Section`, followed by the name of
   the section. This helps to find your way on a long page.

If :guilabel:`The page was not fully saved. Check your changes and try again.` appears, your changes
are still in the editor. Correct what is needed and click :guilabel:`Save` again.
