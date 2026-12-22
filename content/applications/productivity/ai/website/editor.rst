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
:guilabel:`Customize UI & schema` capability; otherwise the tooltip says which right is missing.

The dialog opens as its own :guilabel:`AI` tab of the editor's side panel. While that tab is
active the side panel is wider; the other tabs keep their usual width. If the
AI cannot answer because of the provider (a sign-in, credit or quota problem), the tab shows the
same red banner as the AI panel, with the fix to make. Under :guilabel:`Selected block:` it shows the block you
work on (with "(footer)" for a footer block); :guilabel:`Whole page` goes back to the whole page.

To resize the panel, drag its left edge, or double-click the edge to get the default width. With the
keyboard, press :kbd:`Tab` to reach the edge (it is named :guilabel:`Resize the AI panel`), then use
:kbd:`Left` and :kbd:`Right` to move it (:kbd:`Shift` for bigger steps), :kbd:`Home` for the
narrowest width, :kbd:`End` for the widest one the window allows, and :kbd:`Enter` for the default
width. The width you choose is remembered.

.. note::
   The AI only works on the saved page. If the page has unsaved changes, the dialog asks you to save
   it first: click :guilabel:`Save`, or :guilabel:`Never mind` to keep editing. Your unsaved edits
   stay as they are, and the request is dropped.

Ask and review
==============

#. Type your request, or click one of the quick buttons: :guilabel:`Rewrite shorter`,
   :guilabel:`More persuasive`, :guilabel:`Change colours`, :guilabel:`Translate` or
   :guilabel:`SEO`. Press :guilabel:`Send` (or :kbd:`Ctrl+Enter`).
#. The dialog shows the steps live while the AI works, for example "Reading the page…" or
   "Proposing 3 changes…", and then its answer.
#. Each proposed change appears as a card with a summary. Click :guilabel:`Accept` to apply it or
   :guilabel:`Reject` to drop it. With the :guilabel:`Apply without asking` write mode, the changes
   are applied at once, with the exceptions described below.
#. After a change is applied, the editor reloads the page and stays in edit mode. The changed blocks
   are briefly outlined, so you can see what the AI did.

:guilabel:`AI change applied.` is then shown with an :guilabel:`Undo AI change` button that puts the
page back as it was.

When an undo from the dialog (:guilabel:`Undo AI change`, or :guilabel:`Undo` in the list of the
day) also archives the view of a new page or changes menu items that people made, a line under the
request box gives the same message as the :guilabel:`Undo` button of the AI changes list (see
:ref:`ai/website/undo-new-page`), and a screen reader reads it. The line goes with your next
request, accept or undo, or when you close the dialog.

If the change is saved but the page cannot be reloaded, the dialog says :guilabel:`The page could
not be reloaded.` The change is still in the history, with its :guilabel:`Undo` button. Reload the
editor yourself to see it.

.. important::
   Two kinds of change are always proposed first, even with the :guilabel:`Apply without asking`
   write mode, so that you decide:

   - a change that removes or replaces code of the page, for example an embedded code block or a
     script;
   - a change that uses a picture from an address on the internet (see :doc:`edit_pages`). The
     picture is not downloaded until you click :guilabel:`Accept`, and the other changes of the same
     request wait with it. The rule also holds when you carry on in the AI panel with a conversation
     that the editor started. A picture of Unsplash, a generated picture or a picture of your own
     media is not concerned.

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
:guilabel:`Undo` button. If an undo is refused because the content changed since (by hand or by a
later AI change), the message explains why and links to the change, where :guilabel:`Undo anyway`
is available (see :doc:`history`).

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

- The dialog works on website pages and on the footer. Pages generated by an application (the
  shop, the blog…) have no content the AI can edit here.
- The dialog continues your own AI conversation only, never someone else's.
- A chat model must be configured; otherwise the dialog says that an administrator must set one.
- The dialog only uses the tools that read and change the pages of the website. It does not import a
  website: start an import from its wizard or from the AI panel (see :doc:`import`).
