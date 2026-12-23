.. _website/catalog/popups:

======
Popups
======

The :doc:`eYssen Catalog <../catalog>` offers popups for announcements and offers. You decide what
they look like, when they appear and for whom.

To add one, open the :guilabel:`Insert a block` popup, go to :menuselection:`eYssen Catalog -->
Popups`, and click :guilabel:`Customize` on a card.

Format and position
===================

:guilabel:`Popup format`:

- :guilabel:`Popup`: a window over the page. Its :guilabel:`Position` is :guilabel:`Top`,
  :guilabel:`Middle` or :guilabel:`Bottom`.
- :guilabel:`Notification bar`: a bar over the full width, at the :guilabel:`Top` or the
  :guilabel:`Bottom`.
- :guilabel:`Slide-in`: a small window that slides in from the side, at the :guilabel:`Top` or the
  :guilabel:`Bottom`.

For the bar and the slide-in, the preview shows an outline of a page behind the offer. It is not
inserted.

.. _website/catalog/popups/trigger:

When the popup appears
======================

Choose a :guilabel:`Display rule`:

- :guilabel:`Delay`: after the :guilabel:`Wait time (s)`, counted from the opening of the page.
- :guilabel:`On scroll`: when the visitor has scrolled down to the :guilabel:`Scroll depth`
  (:guilabel:`25%`, :guilabel:`50%`, :guilabel:`75%` or :guilabel:`100%` of the scrollable
  distance).
- :guilabel:`Time and scroll`: when the wait time is over and the visitor is at the scroll depth or
  below it.
- :guilabel:`Inactivity`: when the visitor does nothing for the wait time. Moving the pointer,
  touching, typing and scrolling restart the timer. It does not run while another browser tab is in
  front.
- :guilabel:`Exit intent`: when the pointer leaves the page through the top edge. On touchscreens,
  after 5 seconds of inactivity.

The wait time is a whole number from 1 to 600 seconds.

.. note::
   On a page that is too short to scroll, a popup with :guilabel:`On scroll` or :guilabel:`Time and
   scroll` never appears.

:guilabel:`Hide after closing (days)` sets how long the popup stays away after the visitor closes
it or clicks its main button: 0, 1, 7 or 30 days. With 0 days, it can appear again when the page is reloaded.

Automatic popups do not overlap. If another popup is open when the display rule is met, the new one
is not shown, and it does not wait for its turn. The cookies bar does not count. When you use
several popups on a page, give them display rules or campaigns that do not coincide.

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

Show a coupon code
==================

Enter the code in :guilabel:`Existing coupon code`. The popup shows it with a :guilabel:`Copy code`
button.

.. important::
   The popup only displays the code. Neither the popup nor the button applies a discount. Create the
   discount separately, see :doc:`/applications/sales/sales/products_prices/loyalty_discount`.

.. screenshot:: website-catalog-popup-customize
   :menu: Website ‣ Edit ‣ Blocks ‣ (a category) ‣ eYssen Catalog ‣ Popups ‣ Customize
   :shows: The "Customize block" settings of a popup with "Popup format", "Display rule", "Wait time (s)", "Scroll depth", "Hide after closing (days)", "UTM campaign" and "Existing coupon code", and on the left a slide-in over the outline of a page, with the coupon code and the "Copy code" button.
   :highlight: The "Popup format" and "Display rule" fields (red frames).
   :data: Format "Slide-in", display rule "Time and scroll", 15 seconds, 75%, campaign "spring", coupon code "SPRING15".
   :notes: English UI, light theme, 1440px width, crop to the popup.

.. _website/catalog/popups/edit:

Change an inserted popup
========================

In the website editor, click the content of the popup and use its options in the
:guilabel:`Customize` tab:

- :guilabel:`Display rule`, :guilabel:`Wait time`, :guilabel:`Scroll depth`, :guilabel:`Hide after
  closing (days)` and :guilabel:`UTM campaign` work as described above. Here, any whole number of
  days is accepted.
- The display rule :guilabel:`Link click` opens the popup from a link. Copy the anchor of the popup
  and paste it into the link.
- :guilabel:`Position` and :guilabel:`Size`. A notification bar has no size.
- :guilabel:`Show on`: :guilabel:`This page` or :guilabel:`All pages`.
- :guilabel:`Dim page` darkens the page behind the popup. It is off for the bar and the slide-in.
- :guilabel:`Text background` colors the part with the text, and :guilabel:`Banner background` the
  area around it. The latter is shown only where that area is visible.

To change the coupon code, edit it directly in the popup. To remove it, delete the whole code; the
:guilabel:`Copy code` button disappears when you save.

.. tip::
   The display rules and the campaign filter are available for the built-in popups too.

When you :ref:`duplicate a page <website/pages/duplicate-page>`, its popups are independent of the
originals: a visitor who closed the popup on one page still sees it on the other.
