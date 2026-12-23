:show-content:

.. _website/catalog:

==============
eYssen Catalog
==============

The **eYssen Catalog** adds ready-made blocks, popups and complete landing pages to the website
editor. You choose a design, adapt it if needed, and insert it into your page. What you insert is an
ordinary part of your page: you edit it like any other :doc:`building block <building_blocks>`.

To use it, :ref:`install <general/install>` the **eYssen Catalog** app. To prepare blocks and
pictures with AI as well, install the **eYssen Catalog AI** app (see :doc:`catalog/ai_drafts`).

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
   The connection belongs to this database and its web address. If the address changes, or in a
   neutralized copy of the database, the catalog asks you to connect again.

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

If nothing is left, :guilabel:`No compatible blocks match your selection.` is shown.

Click the preview of an item to enlarge it, then switch between :icon:`fa-desktop`
(:guilabel:`Desktop`) and :icon:`fa-mobile` (:guilabel:`Mobile`). :guilabel:`Back to blocks` returns
to the list, with your search. Under :guilabel:`More`, you find the other tags, the version of the
item and the versions you already use.

.. tip::
   In the :guilabel:`Built-in` tab, :guilabel:`Enlarge previews` shows the built-in templates one
   below the other in a larger size. :guilabel:`Compact previews` returns to the usual view.

.. screenshot:: website-catalog-browse
   :menu: Website ‣ Edit ‣ Blocks ‣ (a category) ‣ eYssen Catalog
   :shows: The catalog in the "Insert a block" popup: block types and categories on the left, the search field with one selected tag and suggested tags, and item cards with a preview, tags, "Customize" and "Insert".
   :highlight: The search field with the tags, and the "Customize" button of one card (red frames).
   :data: A connected database, type "All blocks", one tag selected.
   :notes: English UI, light theme, 1440px width, crop to the popup.

Insert a block
==============

Click :guilabel:`Insert` to add the item as it is, or :guilabel:`Customize` to adapt it first. The
photos used are copied to your own media library. If a photo cannot be copied, nothing is inserted.

.. _website/catalog/customize:

Customize before inserting
==========================

:guilabel:`Customize` opens the block with a preview on the left and its settings on the right.
Which settings are shown depends on the block. The preview follows every change.

**Text**: change the :guilabel:`Title`, :guilabel:`Description` and :guilabel:`Button text`. Leave
the button text empty for a block without a button. A block of the type :guilabel:`Buttons` always
needs a label. Some designs also have a :guilabel:`Section label`, the short line above the title.

**Style**:

- :guilabel:`Composition` arranges the text and the photos: :guilabel:`Classic`,
  :guilabel:`Editorial`, :guilabel:`Cinematic`, :guilabel:`Modular` or :guilabel:`Organic`. Only
  some designs offer it.
- :guilabel:`Block palette` sets the colors, independently of the composition: :guilabel:`Website
  theme`, :guilabel:`Rose`, :guilabel:`Mint`, :guilabel:`Sand` or :guilabel:`Midnight`.
- :guilabel:`Content alignment` is :guilabel:`Default`, :guilabel:`Start`, :guilabel:`Center` or
  :guilabel:`End`.
- :guilabel:`Vertical spacing` is :guilabel:`Default`, :guilabel:`Compact` or :guilabel:`Spacious`.

:guilabel:`Insert` adds the customized block. :guilabel:`Reset` goes back to the original.
:guilabel:`Back` returns to the list and keeps your changes: open the same item again to go on. The
changes are lost when you close the popup or insert another item, and eYssen asks for confirmation
first.

Cards
-----

A card block has 1 to 6 cards. :guilabel:`Add card` adds one. The buttons of each card move it up or
down, or remove it. Also choose:

- :guilabel:`Desktop columns`, from 1 to 6, and :guilabel:`Max. mobile columns`, 1 or 2;
- :guilabel:`Pictures`: :guilabel:`Original photos` (or :guilabel:`Image placeholders` if the item
  has none), :guilabel:`Cat illustrations`, :guilabel:`Dog illustrations` or :guilabel:`Text only`.

.. _website/catalog/flexible-grid:

Flexible grid
-------------

A :guilabel:`Flexible grid` combines 1 to 6 different elements in one block. For each element, set:

- :guilabel:`Content`: :guilabel:`Text`, :guilabel:`Photo`, :guilabel:`Quotation` or
  :guilabel:`Highlight`;
- :guilabel:`Width`: how many twelfths of the row the element takes;
- a title, a text, and optionally a button with its own link.

Elements that do not fit in a row continue in the next one. On mobile, they are shown below each
other.

.. example::
   A photo of `8 / 12` next to a highlighted offer of `4 / 12` fills the first row. A quotation of
   `12 / 12` takes the whole second row.

Photos
------

You replace the photos after insertion, in the website editor. A message above :guilabel:`Insert`
tells you when:

- a photo is missing and a placeholder is shown;
- the same photo is used more than once;
- the :guilabel:`Classic` composition shows only the first of several photos. The other
  compositions show up to three.

.. _website/catalog/links:

Buttons and links
=================

In the :guilabel:`Customize block` settings, :guilabel:`Link` accepts:

- a path on your website, such as `/shop`. If the path is not in the page list, a warning is shown.
  Check it for typing errors. Custom addresses are allowed;
- `#` followed by the ID of a section on the same page, such as `#contact`. The section must exist
  (see :ref:`website/building_blocks/anchor`).

:guilabel:`Insert` stays disabled while a link is not valid. To link to another website, insert the
block first and change the link in the website editor.

By default, the buttons lead to `/contactus`, the contact form. The text of the button is then
filled in as the subject. To fix the subject, add it to the link, for example
`/contactus?subject=Quotation`. It then no longer follows the text of the button.

.. important::
   A link to the contact form does not book or register the visitor. Before you publish the page,
   point the buttons to your own booking, quotation or shop page where needed.

The links of catalog blocks are checked again when you save the page. The page is not saved while a
button has no label or no destination, or while a link leads to a section that is not on the page.

.. _website/catalog/edit:

Edit after inserting
====================

Click a text to rewrite it, or an image to replace it. Click the block to change its options in the
:guilabel:`Customize` tab:

- :guilabel:`Block palette`, :guilabel:`Content alignment` and :guilabel:`Vertical spacing`, with
  the same choices as before insertion. If you pick a :guilabel:`Background` color, it replaces the
  palette. If you pick a palette, it replaces the background color and keeps a background image;
- for cards, :guilabel:`Desktop columns` and :guilabel:`Max. mobile columns`. You cannot choose more
  columns than there are cards. These options replace the usual :guilabel:`Layout` choice between
  grid and columns.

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
