.. _website/catalog/ai:

======================
AI drafts and pictures
======================

With the **eYssen Catalog AI** app, you describe a block in your own words and AI prepares a draft.
You check it in the preview, change it by hand if needed, and insert it. Nothing is added to the
page before you click :guilabel:`Insert`.

Requirements
============

:ref:`Install <general/install>` the **eYssen Catalog AI** app and set a main AI model (see
:doc:`/applications/productivity/ai/models_and_providers`). Pictures also need an
:guilabel:`Image Model`.

The buttons are shown to users who have all of the following:

- access to the AI (:guilabel:`AI: User`, which internal users have by default);
- the :guilabel:`Editor and Designer` access right for Website;
- the :guilabel:`Ask (Q&A)` capability;
- the :guilabel:`Edit existing website content` capability, which is off by default, or the
  :guilabel:`Customize UI & schema` capability.

See :doc:`/applications/productivity/ai/feature_access` for the capabilities. The catalog is free,
but your AI provider may charge for each request.

Create a new block
==================

You do not need to connect the database to the catalog for this.

#. Open the :guilabel:`Insert a block` popup and click :guilabel:`New block with AI`.
#. Choose a layout, or keep :guilabel:`Automatic layout` to let AI select one.
#. Describe the block: subject, tone, number of cards, colors, button. To set the link of the
   button, write a path of your website in the request, such as `/shop`.
#. Click :guilabel:`Generate preview`.
#. Check the result, adjust it (see :ref:`website/catalog/customize`), and click :guilabel:`Insert`.

If you go back to the list, the draft is kept until you close the popup: click :guilabel:`Resume AI
block` to continue.

Adapt an existing design
========================

Click :guilabel:`Adapt with AI` on an item of the catalog, on one of the supported templates in the
:guilabel:`Built-in` tab, or in the :guilabel:`Customize block` settings. Under :guilabel:`What
should AI change?`, write what you want, for example `Rewrite the cards for a cycling tour, keep the
colors`, and click :guilabel:`Generate preview`.

You can repeat this with further requests. :guilabel:`Undo AI` takes back the last one. For a popup,
the settings and texts you changed by hand since then are kept.

Landing pages cannot be adapted as a whole. Insert the page, then edit the blocks with
:doc:`AI in the website editor </applications/productivity/ai/website/editor>`.

.. screenshot:: website-catalog-ai-draft
   :menu: Website ‣ Edit ‣ Blocks ‣ (a category) ‣ eYssen Catalog ‣ (an item) ‣ Adapt with AI
   :shows: The "Customize block" settings with the "What should AI change?" field, "Generate preview" and "Undo AI", next to the preview of a card block that AI has rewritten.
   :highlight: The request field and the "Generate preview" button (red frames).
   :data: A card block with the request "Rewrite the cards for a cycling tour, keep the colors".
   :notes: English UI, light theme, 1440px width, crop to the popup.

Check the draft
===============

- **Links**: the destination of each button is listed above :guilabel:`Insert`. AI never chooses an
  address. Your path is used if the request contains one path and the draft has one button.
  If the request contains no path, the link stays as it was; in a new block, it leads to the contact
  form. In other cases, for example with several paths or a full web address, :guilabel:`Check the
  button links manually. Only local paths are supported.` is shown.
- **Missing button**: some layouts cannot show a button. If you asked for one, choose :guilabel:`Use
  a call to action` to change the layout, if offered, or :guilabel:`Keep without button`.
- **Coupon codes and campaigns**: AI can suggest the format and the display rule of a popup. You
  enter the coupon code and the UTM campaign yourself.
- **Photos**: if AI has changed the subject of a catalog block, check whether the original photos
  still fit.
- **Text**: check facts, prices and dates before you publish the page.

.. _website/catalog/ai/images:

Create a picture
================

If an image model is set, :guilabel:`AI image` is available for :guilabel:`Text and image`,
:guilabel:`Image and text` and :guilabel:`Cover images` blocks, for cards with pictures, and for the
photos of a flexible grid.

#. Open :guilabel:`AI image` in the settings of the block, card or photo, or click :guilabel:`Create
   image with AI` on the picture in the preview, if shown. A description is prepared from the text
   of the block. Change it under :guilabel:`Describe the picture`, or write your own.
#. Choose the :guilabel:`Aspect ratio`. :guilabel:`Automatic (fit the block)` suits the place of the
   picture in the design.
#. Click :guilabel:`Generate image`.
#. Fill in the :guilabel:`Alternative text`, which describes the picture to visitors who cannot see
   it.

:guilabel:`Restore original image` puts the previous picture back in the block.

.. important::
   Each generated picture may cost money. It is saved in the public media library at once, and it
   stays there if you restore the original image or do not insert the block. Do not put confidential
   information in the description.

What is sent to the AI provider
===============================

- your request and your language;
- when you adapt a block, its texts and settings. For a popup, also what its button opens: the
  contact form, the shop or a section of the page;
- when you open :guilabel:`AI image`, the title and the text of the block or card, to prepare the
  description. When you click :guilabel:`Generate image`, the description.

The link addresses, coupon code, UTM campaign and photos stored in the block are not sent. Anything
you write in the request itself is.
