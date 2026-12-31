.. _website/catalog/popups:

======
Popups
======

The :doc:`eYssen Catalog <../catalog>` offers popups for announcements and offers. After you have added
one to your page, you decide when it appears and for whom.

To add one, open the :guilabel:`Insert a block` popup, go to :menuselection:`eYssen Catalog -->
Popups`, and click :guilabel:`Insert` on a card.

Formats
=======

The design determines the format:

- a window over the page;
- a notification bar over the full width, at the top or the bottom of the page;
- a small window at the top or the bottom that leaves the page usable.

For the bar and the small window, the preview shows an outline of a page behind the offer. It is not
inserted.

.. _website/catalog/popups/edit:

Change an inserted popup
========================

In the website editor, click the content of the popup and use its options in the
:guilabel:`Customize` tab:

- :guilabel:`Position` and :guilabel:`Size`.
- :guilabel:`Backdrop` darkens the page behind the popup. It is off for the bar and the small window.
- :guilabel:`Close Button Color`.
- :guilabel:`Display rule`, with its time, scroll depth and campaign, as described below.
- :guilabel:`Show on`: :guilabel:`This page` or :guilabel:`All pages`.

Edit the texts, the photo and the button like in any other block.

.. _website/catalog/popups/trigger:

When the popup appears
======================

Choose a :guilabel:`Display rule`:

- :guilabel:`Delay`: after the :guilabel:`Wait time`, counted from the opening of the page.
- :guilabel:`On scroll`: when the visitor has scrolled down to the :guilabel:`Scroll depth`
  (:guilabel:`25%`, :guilabel:`50%`, :guilabel:`75%` or :guilabel:`100%` of the scrollable
  distance).
- :guilabel:`Time and scroll`: when the wait time is over and the visitor is at the scroll depth or
  below it.
- :guilabel:`Inactivity`: when the visitor does nothing for the wait time. Moving the pointer,
  touching, typing and scrolling restart the timer. It does not run while another browser tab is in
  front.
- :guilabel:`Exit intent`: when the pointer leaves the page. On small screens, 5 seconds after the page
  was opened.
- :guilabel:`Link click`: when the visitor clicks a link to the popup. Copy the anchor of the popup and
  paste it into the link.

A new popup waits 5 seconds, uses a scroll depth of 50%, and stays away for 7 days after it was closed. For
:guilabel:`Time and scroll` and :guilabel:`Inactivity`, the wait time can be 1 to 600 seconds.

.. note::
   On a page that is too short to scroll, a popup with :guilabel:`On scroll` or :guilabel:`Time and
   scroll` never appears.

:guilabel:`Hide after closing (days)` sets how long the popup stays away after the visitor closes it or
clicks its main button. With 0 days, it can appear again when the page is reloaded.

.. important::
   Popups that open at the same time can cover each other. When you use several popups on a page, give
   them display rules or campaigns that do not coincide.

Show the popup for one campaign
===============================

Fill in :guilabel:`UTM campaign` to show the popup only to visitors who arrive through a certain
campaign link. Leave it empty for all visitors.

.. example::
   With `spring`, the popup appears on a page opened with `?utm_campaign=spring` in its address. It
   does not appear with `Spring`, because capitals matter.

Only the address of the current page counts. When the visitor goes on to a page without the
parameter, the popup does not appear there. To create campaign links, see
:doc:`../../reporting/link_tracker`.

.. screenshot:: website-catalog-popup-customize
   :menu: Website ‣ Edit ‣ (popup of the eYssen Catalog) ‣ Customize
   :shows: The "Customize" tab of an inserted catalog popup with "Position", "Size", "Backdrop", "Display rule", "Wait time", "Scroll depth", "Hide after closing (days)", "UTM campaign" and "Show on", and the popup open on the page.
   :highlight: The "Display rule" and "UTM campaign" options (red frames).
   :data: Display rule "Time and scroll", 15 seconds, 75%, 7 days, campaign "spring".
   :notes: English UI, light theme, 1440px width.

Show a coupon code
==================

To show a coupon code, write it into the text of the popup.

.. important::
   The popup only displays the code. Neither the popup nor its button applies a discount. Create the
   discount separately, see :doc:`/applications/sales/sales/products_prices/loyalty_discount`.

.. tip::
   A popup on one of your pages may have a :guilabel:`Copy code` button. Edit the code directly in
   the popup; without a code, the button is not displayed.

When you :ref:`duplicate a page <website/pages/duplicate-page>`, its popups are independent of the
originals: a visitor who closed the popup on one page still sees it on the other.
