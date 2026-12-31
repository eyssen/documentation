:show-content:

.. _website/catalog:

==============
eYssen Catalog
==============

The **eYssen Catalog** adds ready-made blocks, popups and complete landing pages to the website
editor. You choose a design and insert it into your page. What you insert is an ordinary part of your
page: you edit it like any other :doc:`building block <building_blocks>`.

To use it, go to :menuselection:`Website --> Configuration --> Settings`, enable :guilabel:`eYssen
Catalog` in the :guilabel:`Website Builder` section, and :guilabel:`Save`. The blocks can also be changed
with AI (see :doc:`catalog/ai_drafts`).

.. warning::
   If you disable :guilabel:`eYssen Catalog` again, the catalog blocks that are already on your pages lose
   their style.

Using the catalog requires the :guilabel:`Editor and Designer` access right for Website. Browsing,
inserting and editing blocks is free.

.. _website/catalog/connect:

Connect your database
=====================

The database is connected once, for all its website editors.

#. Open a page of your website, click :guilabel:`Edit`, and click a category in the
   :guilabel:`Blocks` tab, or drag it onto the page. The :guilabel:`Insert a block` popup opens.
#. Click the :guilabel:`eYssen Catalog` tab, next to :guilabel:`Built-in`.
#. Enter your :guilabel:`Email address` and click :guilabel:`Send verification code`.
#. Enter the six-digit :guilabel:`Verification code` you received by email. It is valid for 10
   minutes. If it does not arrive, click :guilabel:`Resend code`, or :guilabel:`Change email` to
   correct the address.
#. If the optional fields are shown, you can fill in the contact name, the company and a label for
   the database. Tick :guilabel:`Email me about new versions of saved items` to be notified. If a
   new catalog account is created, :guilabel:`Weekly digest for a new account` groups these
   notifications in a weekly email.
#. Click :guilabel:`Connect this Odoo database`.

The database is then linked to a free catalog account under your email address. If you already have
an account, it is used.

.. note::
   The connection belongs to this database. It is kept when the web address changes. In a copy of the
   database, in a neutralized database, or after the database was renamed, the catalog asks you to
   connect again.

.. screenshot:: website-catalog-connect
   :menu: Website ‣ Edit ‣ Blocks ‣ (a category) ‣ eYssen Catalog
   :shows: The "Insert a block" popup with the "Built-in" and "eYssen Catalog" tabs, and the connection form: "Email address", the "Send verification code" button and the "Why connect your database?" text under it.
   :highlight: The "eYssen Catalog" tab and the "Send verification code" button (red frames).
   :data: A database that is not connected yet; email address "editor@example.com".
   :notes: English UI, light theme, 1440px width, crop to the popup.

.. _website/catalog/data:

What is sent to eyssen.com
--------------------------

- To connect: your email address, the code, your language, an identifier of the database, and the
  optional details you filled in.
- When you open the catalog: the identifier of the connection, the language of the page and your own
  language.
- After you save a page with catalog items: which item was saved, its version, language and type
  (block or landing page), when it was first saved, how many copies are in use, and the eYssen
  version. This is how available updates are identified.

The content of your pages and your edits are not sent. Visitors of your website do not connect to
the catalog.

The name of the editor is not sent by default. To include it, an administrator goes to
:menuselection:`Website --> Configuration --> Settings` and enables :guilabel:`Share catalog editor
names and IDs` in the :guilabel:`eYssen Catalog` section. The setting applies to the whole database.

Find a block
============

In the :guilabel:`eYssen Catalog` tab, narrow down the list on the left:

- by type: :guilabel:`All blocks`, :guilabel:`Landing pages`, :guilabel:`Calls to action`,
  :guilabel:`Cards`, :guilabel:`Text and image`, :guilabel:`Image and text`, :guilabel:`Cover
  images`, :guilabel:`Quote block`, :guilabel:`Flexible grid`, :guilabel:`Buttons`,
  :guilabel:`Popups`. Only the types that can be inserted where you are working are listed;
- by theme, under :guilabel:`Categories`.

Then use :guilabel:`Search by name or tags…`:

- The search looks at the names of the items, their tags and the synonyms of the tags. It does not
  look at the text inside the blocks. Capitals, accents and hyphens make no difference.
- With several words, an item must match all of them.
- Up to six matching tags are suggested, each with the number of items. Click a suggestion, or a tag
  on a card, to add it to the search. Each tag narrows the list further. Click a selected tag to
  remove it.
- :guilabel:`Clear search` removes the text and the tags, and keeps the type or category.

The number next to the search field shows how many items match. Only the first ones are displayed; click
:guilabel:`Show more` below them for the next ones. If nothing is left, :guilabel:`No compatible blocks match your selection.` is shown.

Click the preview of an item to enlarge it, then switch between :icon:`fa-desktop`
(:guilabel:`Desktop`) and :icon:`fa-mobile` (:guilabel:`Mobile`). :guilabel:`Back to blocks` returns
to the list, with your search. Under :guilabel:`More`, you find the other tags, the version of the
item and the versions you already use.

.. tip::
   In the :guilabel:`Built-in` tab, :guilabel:`Enlarge previews` shows the built-in templates one
   below the other in a larger size. :guilabel:`Compact previews` returns to the usual view.

.. screenshot:: website-catalog-browse
   :menu: Website ‣ Edit ‣ Blocks ‣ (a category) ‣ eYssen Catalog
   :shows: The catalog in the "Insert a block" popup: block types and categories on the left, the search field with one selected tag and suggested tags, and item cards with a preview, tags and the "Insert" button.
   :highlight: The search field with the tags, and the "Insert" button of one card (red frames).
   :data: A connected database, type "All blocks", one tag selected.
   :notes: English UI, light theme, 1440px width, crop to the popup.

Insert a block
==============

Click :guilabel:`Insert` to add the item to the page as it is shown in the preview. Then change its texts,
photos, colors and layout in the website editor (see :ref:`website/catalog/edit`). The photos used are
copied to your own media library. If a photo cannot be copied, nothing is inserted.

The catalog contains these types of blocks:

- :guilabel:`Calls to action`, :guilabel:`Text and image`, :guilabel:`Image and text` and
  :guilabel:`Cover images` combine a text with up to three photos.
- :guilabel:`Cards` shows one to six cards, with photos, with drawings or with text only.
- :guilabel:`Flexible grid` shows one to six elements in a row or in several rows: the first one with a
  photo, the others with text. On mobile, the elements are usually shown below each other.
- :guilabel:`Quote block` shows a quotation, and :guilabel:`Buttons` a button, with a short text if the
  design has one.
- :guilabel:`Popups` and :guilabel:`Landing pages` are described on their own pages: :doc:`catalog/popups`
  and :doc:`catalog/landing_pages`.

.. _website/catalog/links:

Buttons and links
=================

By default, the buttons lead to `/contactus`, the contact form. The text of the button is then
filled in as the subject. To fix the subject, add it to the link, for example
`/contactus?subject=Quotation`. It then no longer follows the text of the button.

To change where a button leads, click it in the website editor and edit its link. For a jump on the same
page, enter `#` followed by the ID of the section (see :ref:`website/building_blocks/anchor`).

.. important::
   A link to the contact form does not book or register the visitor. Before you publish the page,
   point the buttons to your own booking, quotation or shop page where needed, and try out the links. The
   editor does not report a link to a section that does not exist.

.. _website/catalog/edit:

Edit after inserting
====================

Click a text to rewrite it, or an image to replace it. Click the block to change its options in the
:guilabel:`Customize` tab. They are the usual options of the website editor, such as the background, the
color preset, the spacing and the number of columns (see :ref:`website/building_blocks/edit`). Cards can be
moved, duplicated and deleted one by one.

The catalog also adds its own shapes to the lists of the editor:

- for a picture: :guilabel:`Diagonal`, :guilabel:`Arch`, :guilabel:`Soft arch`, :guilabel:`Round corner`,
  :guilabel:`Oval`, :guilabel:`Arch with arc` and :guilabel:`Medallion`;
- for a background: :guilabel:`Rings`, :guilabel:`Tint`, :guilabel:`Veil`, :guilabel:`Glow`,
  :guilabel:`Halo` and :guilabel:`Slope`.

When you replace a photo, its shape is kept. Set the cropping again if needed.

.. note::
   Some catalog blocks on your pages may have the options :guilabel:`Block palette`,
   :guilabel:`Content alignment` and :guilabel:`Vertical spacing`, and cards :guilabel:`Desktop
   columns` and :guilabel:`Max. mobile columns`. If you pick a :guilabel:`Background` color for such
   a block, it replaces the palette.

Popups have further options (see :ref:`website/catalog/popups/edit`).

.. _website/catalog/saved:

Saved items and updates
=======================

Inserted blocks do not change when the catalog changes. When a newer version of an item you use is
published, its card shows :guilabel:`Update available`. Under :guilabel:`More`, compare the version
of the item with the versions after :guilabel:`In use`, and read the notes on the new version if
there are any. :guilabel:`Insert` adds a new copy with the new version. It does not replace the
block on your page: move your changes over, then delete the old block.

Administrators see all saved items in :menuselection:`Website --> Saved catalog items`, with the
:guilabel:`Editor` who saved them, the :guilabel:`Revision`, the :guilabel:`Content Language` and
the number of :guilabel:`Copies` in use. :guilabel:`Pending` means that the last change has not been
reported to eyssen.com yet. If a report fails, it is tried again after the time in :guilabel:`Retry
At`. The list is read-only.

Languages
=========

The catalog is requested in the language of the page you are editing, which can differ from the
language of your own user. The card shows the language of the text you get. Inserted texts are
:doc:`translated <../configuration/translate>` like the rest of the page.

.. toctree::
   :titlesonly:

   catalog/landing_pages
   catalog/popups
   catalog/ai_drafts
