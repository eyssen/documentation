========================
AI in the website editor
========================

While you edit a page, you can ask the AI to change it without leaving the editor. The requests are
ordinary AI conversations limited to the website tools and to the page you are editing (see
:doc:`edit_pages`).

Open the AI dialog
==================

- Click :guilabel:`AI` in the top bar of the website editor to work on the whole page.
- Or select a block and click the :guilabel:`Ask AI` button (magic wand) in the block's options
  toolbar to work on that block. This works for the blocks of the page and of the footer.

The buttons are shown to internal users of the AI. They work for website designers with the
:guilabel:`Customize UI & schema` or the :guilabel:`Edit existing website content` capability;
otherwise the tooltip says which right is missing. With :guilabel:`Edit existing website content`
only, you can change texts, links, pictures and styles of existing pages (see
:ref:`ai/website/content-only`).

The dialog opens as its own :guilabel:`AI` tab of the editor's side panel. While that tab is
active the side panel is wider; the other tabs keep their usual width. If the
AI cannot answer because of the provider (a sign-in, credit or quota problem), the tab shows the
same red banner as the AI panel, with the fix to make.

To resize the panel, drag its left edge, or double-click the edge to get the default width. With the
keyboard, press :kbd:`Tab` to reach the edge (it is named :guilabel:`Resize the AI panel`), then use
:kbd:`Left` and :kbd:`Right` to move it (:kbd:`Shift` for bigger steps), :kbd:`Home` for the
narrowest width, :kbd:`End` for the widest one the window allows, and :kbd:`Enter` for the default
width. The width you choose is remembered.

.. note::
   The AI only works on the saved page. If the page has unsaved changes, the dialog asks you to save
   it first: click :guilabel:`Save`, or :guilabel:`Never mind` to keep editing. Your unsaved edits
   stay as they are, and the request is dropped.

Choose what the AI works on
===========================

While the AI tab is open, click anything on the page to select it: a block, or one element of it
such as a title, a button, a picture or a card. The selection is framed on the page, and
:guilabel:`Selected block:` shows where it is, from the block down to the element. A footer block
is marked "(footer)".

- Click a name in that path to select the enclosing element or block.
- Click :guilabel:`Whole page` to work on the whole page again.
- Open :guilabel:`Page outline` to pick an element from a list. Type in the search box to find a
  text, a button or a block. The outline is not available in translate mode or for a website area.

With a selection, the AI changes that element only. If your request concerns something outside it,
select the enclosing block or the whole page first. If the element was changed or removed meanwhile,
the dialog asks you to select it again.

When you select a button that opens a contact form, a line reminds you what the button does, for
example that it does not subscribe or register the visitor.

.. _ai/website/areas:

Header, popups and other areas
------------------------------

Some content does not belong to one page. To edit it, open the list above the selection, which
first shows :guilabel:`Page or selected block`, and choose one of the areas found on the page you
are editing. Choose :guilabel:`Page or selected block` again to go back to the page.

- **Header layout and elements**: the header template, how the header behaves when the visitor
  scrolls, and which elements it shows (text, language selector, search box, social links and
  button).
- **Header button**: the text, link and style of the button in the header.
- **Shared popups**: the texts, links, pictures and styles of the popups shown on all pages.
- **Template area**: the free areas of the shop, blog and event pages.
- **Website content**: the website description of a product or of a product category, and the
  content of a blog, a blog post or an event.

In template areas and website content, the AI can also add, move, duplicate and remove blocks. Click
:guilabel:`Show available changes` to ask what is possible in the area.

.. important::
   An area can appear on other pages, or on several websites. Its changes are therefore always
   proposed first, even with the :guilabel:`Apply without asking` write mode.

Areas need the :guilabel:`Customize UI & schema` capability. For website content you also need the
right to edit the record, and the :doc:`AI access rules <../access_policy>` must allow writing that
field.

Ask and review
==============

#. Type your request, or click one of the quick buttons. They fill in the request box, so that you
   can complete the request before you send it. Press :guilabel:`Send` (or :kbd:`Ctrl+Enter`).

   The buttons depend on the selection: :guilabel:`Translate` and :guilabel:`SEO` for the whole
   page, :guilabel:`Improve alt text` for a picture, :guilabel:`Shorten label` for a button or a
   link, and :guilabel:`Rewrite shorter`, :guilabel:`More persuasive` and the options of the block
   for other elements. With :guilabel:`Edit existing website content` only, fewer buttons are shown.
#. The dialog shows the steps live while the AI works, for example "Reading the page…" or
   "Proposing 3 changes…", and then its answer.
#. Each proposed change appears as a card with a summary, and the blocks it concerns are
   highlighted on the page. When a card holds several changes, they are applied together. Click
   :guilabel:`Accept` to apply it or :guilabel:`Reject` to drop it. With the :guilabel:`Apply
   without asking` write mode, the changes are applied at once, with the exceptions described
   below.
#. After a change is applied, the editor reloads the page and stays in edit mode. The changed blocks
   are briefly outlined, so you can see what the AI did.

:guilabel:`AI change applied.` is then shown with an :guilabel:`Undo AI change` button that puts the
page back as it was. After an undo, :guilabel:`Redo` applies the change again.

When an undo from the dialog (:guilabel:`Undo AI change`, or :guilabel:`Undo` in the list of the
day) also archives the view of a new page or changes menu items that people made, a line under the
request box gives the same message as the :guilabel:`Undo` button of the AI changes list (see
:ref:`ai/website/undo-new-page`), and a screen reader reads it. The line goes with your next
request, accept or undo, or when you close the dialog.

If the change is saved but the page cannot be reloaded, the dialog says :guilabel:`The page could
not be reloaded.` The change is still in the history, with its :guilabel:`Undo` button. Reload the
editor yourself to see it.

.. important::
   Some changes are always proposed first, even with the :guilabel:`Apply without asking` write
   mode, so that you decide:

   - a change in a website area (see :ref:`ai/website/areas`);
   - every change when you have the :guilabel:`Edit existing website content` capability only;
   - an embed code (see :ref:`ai/website/embed-code`);
   - a new section name that also renames the link to that section at the top of a landing page. The
     card lists the link with its old and new text;
   - a change that removes or replaces code of the page, for example an embedded code block or a
     script;
   - a picture replaced with a generated one (see *Generated pictures* below);
   - a change that uses a picture from an address on the internet (see :doc:`edit_pages`). The
     picture is not downloaded until you click :guilabel:`Accept`, and the other changes of the same
     request wait with it. The rule also holds when you carry on in the AI panel with a conversation
     that the editor started. A picture of Unsplash or of your own media is not concerned.

Generated pictures
------------------

When the AI proposes to replace a picture with a generated one, you see the new picture before you
decide:

#. Click :guilabel:`Generate preview` on the card. Generating a picture may incur a charge. The
   current picture stays in place meanwhile.
#. Look at the preview. The picture is composed for the frame it goes into, so that the subject
   stays visible with rounded or slanted edges and on a phone.
#. Click :guilabel:`Replace picture` to use exactly the picture you reviewed, or
   :guilabel:`Reject` to keep the original.

If the generation fails, the original picture is kept and you can try again. Generated pictures need
an image model (see :doc:`../models_and_providers`).

.. _ai/website/embed-code:

Embed code
----------

When no building block does the job, for example for a map or a booking widget of another service,
the AI can propose an *Embed Code* block with HTML and scripts. This needs the :guilabel:`Website
code` capability, which is off by default (see :doc:`setup`). It works on pages, in the footer and
in the template areas, but not in translate mode.

The card says how the code would run:

- :guilabel:`Embed Code · Isolated frame`: the code runs in a frame of its own and cannot reach the
  rest of the page.
- :guilabel:`Embed Code · Website`: the code runs directly on your site and can affect visitors and
  administrators.

To review it:

#. Read the warnings. They name the external addresses the code uses and tell you when it contains
   scripts or a form, and when the page is already published.
#. Open :guilabel:`Review the complete code`. When an existing block is replaced,
   :guilabel:`Current code` shows what is there today.
#. Optionally, click :guilabel:`Run preview in an isolated frame` to try it.
#. Tick :guilabel:`I have reviewed the code and approve running it on this website.` and click
   :guilabel:`Accept`.

.. warning::
   Only approve code that you understand or that comes from a service you trust. Published pages
   change immediately.

The applied blocks are listed in :menuselection:`Website --> Configuration --> AI embeds`, with
the website, the page, the author and the date. :guilabel:`Check on page` tells you whether the
block is still on the page unchanged. AI administrators can also click :guilabel:`Undo` there. If
the undo would bring earlier code back, it is refused in this list: use :guilabel:`Undo` in the
website editor, where you review the code first.

Check the desktop and mobile layout
===================================

Click :guilabel:`Check both sizes` to compare the desktop and the mobile layout of the page or of
the selected element. The dialog shows both previews side by side, and tells for each size whether
the content fits, is hidden or overflows. For a picture, it also shows how much of it is visible
in its frame.

The check runs in your browser: it sends nothing to the AI and changes nothing. To let the AI look
at the layout, select a block and use the quick button :guilabel:`Check layout`: the AI suggests
fixes without editing.

Stop the AI
===========

While the AI works, the dialog shows :guilabel:`Working…`, and the page is locked: you cannot click,
type or use keyboard shortcuts in it, and you cannot send another request. You can still scroll the
page and read the dialog.

To end the request, click :guilabel:`Stop`. The dialog asks to confirm: *Stop the AI? It stops
before its next step and drops the answer it is working on. Changes it already made stay, and you
can undo them.*

- Click :guilabel:`Stop` again to confirm. The dialog shows :guilabel:`Stopping…`. As soon as the
  stop is recorded, the page is unlocked, so you can edit it again. The request is over once the
  dialog shows :guilabel:`Stopped.`: you can then send a new one.
- Click :guilabel:`Keep working` to let the AI go on.

The close button of the dialog is disabled while the AI works. While it stops, you can close the
dialog: the answer of the stopped request is then dropped.

What the AI did before the stop stays: the changes it proposed are listed as cards, and the changes
it applied are in the history with their :guilabel:`Undo` button. Its answer is dropped.

If the AI had already finished when you stopped it, the answer is shown as usual, with the note
*The AI finished before your stop reached it.* If the stop request fails
(:guilabel:`The stop request failed.`), the AI goes on and the page stays locked. The
:guilabel:`Stopped.` note goes when you accept a change or undo one.

Keyboard and screen readers
===========================

The dialog can be used without a mouse. The quick buttons, the request box, :guilabel:`Send`,
:guilabel:`Stop` and the cards are reached with :kbd:`Tab`.

- When you click :guilabel:`Stop`, the focus moves to :guilabel:`Keep working`. After you choose,
  the focus stays in the dialog. If the focus is in the page when the request ends, it is not moved.
- A screen reader announces :guilabel:`Working…`, :guilabel:`Stopping…`, :guilabel:`Reloading the
  page…`, :guilabel:`Stopped.` and the note that the AI finished before your stop. It also reads
  the questions (save the page, reload the page, stop the AI) together with their buttons, and
  announces the errors.

History of the day
==================

:guilabel:`AI changes of this page today` lists the AI changes of the page and of the footer made
today, newest first, with who made them, a :guilabel:`Details` link to the change and an
:guilabel:`Undo` button. An undone change is marked with the undo that reverted it, and the undo
has a :guilabel:`Redo` button. With a website area selected, the list shows the changes of that
area. If an undo is refused because the content changed since (by hand or by a later AI change),
the message explains why and links to the change, where :guilabel:`Undo anyway` is available (see
:doc:`history`).

Translate mode
==============

When you open the dialog in the editor's translate mode (see
:doc:`/applications/websites/website/configuration/translate`), it shows :guilabel:`Translate mode`
and a :guilabel:`Translate this page with AI` button. The AI translates the texts of the page into
the language shown; the translation is proposed, and you accept or reject it like any other change.
You can also ask questions about the page or its translation. Changes to the structure of the page
are refused in this mode: make them in the default language.

Limits
======

- The dialog works on website pages, on the footer and on the website areas (see
  :ref:`ai/website/areas`). The other parts of the pages generated by an application (the shop,
  the blog…) cannot be edited here.
- The dialog continues your own AI conversation only, never someone else's.
- A chat model must be configured; otherwise the dialog says that an administrator must set one.
- The dialog only uses the tools that read and change the pages of the website. It does not import a
  website: start an import from its wizard or from the AI panel (see :doc:`import`).
