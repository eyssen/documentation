.. _website/catalog/ai:

====================
Adapt blocks with AI
====================

You can insert a block of the :doc:`eYssen Catalog <../catalog>` and open it in the AI assistant of the
website editor in one step. You describe in your own words what to change.

Requirements
============

Go to :menuselection:`Settings --> AI`, enable :guilabel:`eYssen Catalog in the AI Website Assistant` in
the :guilabel:`More AI Features` section, and :guilabel:`Save`. Also set a main AI model (see
:doc:`/applications/productivity/ai/models_and_providers`).

The :guilabel:`Adapt with AI` button is shown to users who can use the AI in the website editor. They have
all of the following:

- access to the AI (:guilabel:`AI: User`, which internal users have by default);
- the :guilabel:`Editor and Designer` access right for Website;
- the :guilabel:`Edit existing website content` or the :guilabel:`Customize UI & schema` capability.

See :doc:`/applications/productivity/ai/feature_access` for the capabilities. The catalog is free,
but your AI provider may charge for each request.

The button is available while you edit a page of the website, but not on other pages, such as those of
products or blog posts.

Adapt a block
=============

#. Open the :guilabel:`eYssen Catalog` tab of the :guilabel:`Insert a block` popup and click
   :guilabel:`Adapt with AI` on an item. The block is inserted unchanged and selected, and the
   :guilabel:`AI` tab of the editor opens.
#. Write what you want, for example `Rewrite the cards for a cycling tour, keep the colors`, and send the
   request.
#. The AI works on the saved page. If you are asked to save the page first, click :guilabel:`Save`.
#. Review the proposed changes and accept or reject them. You can undo accepted changes.

Everything else works as for any other block, including generated pictures: see :doc:`AI in the website
editor </applications/productivity/ai/website/editor>`.

.. screenshot:: website-catalog-ai-draft
   :menu: Website ‣ Edit ‣ Blocks ‣ (a category) ‣ eYssen Catalog ‣ (an item) ‣ Adapt with AI
   :shows: The website editor after "Adapt with AI": the inserted card block selected on the page, and the "AI" tab of the side panel with the selected block and a request.
   :highlight: The "AI" tab with the request field (red frame).
   :data: A card block with the request "Rewrite the cards for a cycling tour, keep the colors".
   :notes: English UI, light theme, 1440px width.

Landing pages cannot be adapted as a whole. Insert the page, then select its sections one by one and change
them in the :guilabel:`AI` tab.

.. tip::
   Before you publish the page, check facts, prices and dates in the texts, and where the buttons lead.
