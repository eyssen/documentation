=====================
Recurring newsletters
=====================

A recurring newsletter sends an issue every week, or every few weeks, to a mailing list. You design
the email once; each issue is filled with current content from your calendar, a weekly menu, your
online shop, your events or your blog.

.. note::
   Install the *Recurring Newsletters* app: open :guilabel:`Apps`, remove the :guilabel:`Apps`
   filter from the search bar, and search for its name. The *Email Marketing* and *Calendar* apps are
   installed with it.

Newsletters are personal: each user of Email Marketing sees and manages only the newsletters they
created, in the companies they have selected. The emails sent are visible under
:menuselection:`Email Marketing --> Mailings`, like any other mailing.

Prepare the email template
==========================

:ref:`Create a mailing <email_marketing/create_email>` and leave it in draft. It serves as the
template of every issue.

- Type ``[agenda]`` alone in its own paragraph, exactly once, where the content has to appear.
- Type ``[week]`` wherever you want the dates of the issue: in the subject, in the
  :guilabel:`Preview Text` or in the body.
- Keep the unsubscribe link in the email.
- Check the :guilabel:`Send From` and :guilabel:`Reply To` addresses.

The subject, the preview text, the body and these two addresses are taken over into each issue. The
recipients and the attachments of the template are not. Do not send the template itself: it has to
stay in draft.

Create a newsletter
===================

#. Go to :menuselection:`Email Marketing --> Recurring newsletters` and click :guilabel:`New`.
#. Enter a name and select the :guilabel:`Email template` and the :guilabel:`Mailing list`.
#. Select the :guilabel:`Content source` and its options (see
   :ref:`email_marketing/recurring-sources`).
#. Set the schedule:

   - :guilabel:`First delivery date`: its weekday is the delivery day of all issues;
   - :guilabel:`Repeat every (weeks)`: `1` for every week, up to `52`;
   - :guilabel:`Local time` and :guilabel:`Time zone`: the delivery time;
   - :guilabel:`Require approval`: see :ref:`email_marketing/recurring-approval`.

#. Select the :guilabel:`Content period`: :guilabel:`Next Monday through Sunday`, or
   :guilabel:`Next seven days`, starting the day after the delivery.
#. Click :guilabel:`Refresh preview` to see the next issue.
#. Turn on :guilabel:`Enabled` to start the schedule.

.. screenshot:: email-marketing-recurring-newsletter-form
   :menu: Email Marketing ‣ Recurring newsletters ‣ (open a newsletter)
   :shows: A recurring newsletter form with the Refresh preview button, the "Preview only. No emails will be queued." banner, the Content group with the Calendar source and tag, the Schedule group, the Introduction group and the list of issues.
   :highlight: The Enabled, Preview only and Require approval options (red frame).
   :data: Newsletter "Weekly programme", mailing list "Newsletter", calendar tag "Public programme", delivery on Fridays at 09:00, one completed preview.
   :notes: English UI, light theme, 1440px width, crop to the form.

.. _email_marketing/recurring-live:

From preview to live delivery
-----------------------------

A new newsletter has :guilabel:`Preview only` turned on: the issues are prepared on schedule, but no
email is sent. Check one or more issues this way, then turn :guilabel:`Preview only` off. A warning
on the form reminds you that live delivery is enabled.

An issue that was completed as a preview is not sent afterwards; live delivery starts with the next
issue. On the delivery day, once the issue is completed, :guilabel:`Refresh preview` opens that
issue; the next one can be previewed from the following day.

.. caution::
   If you turn on live delivery on a delivery day after the delivery time, and the issue of the day
   has not been completed yet, it is sent right away.

.. _email_marketing/recurring-sources:

Content sources
===============

:guilabel:`Calendar` and :guilabel:`Weekly menu` are always available. The other sources appear when
the *eCommerce*, *Events* or *Blog* app is installed with the website. The website you select for
them must belong to the company of the newsletter.

For the shop, events and blog, :guilabel:`Maximum items` limits the number of items in an issue (6 by
default, at most 50).

Calendar
--------

Select a :guilabel:`Calendar tag`. The issue lists the title and the time of the calendar events that
have this tag, start in the content period, and are organized by you, the creator of the newsletter.

Only events whose :guilabel:`Privacy` is set to :guilabel:`Public` are included; the
:guilabel:`Default` privacy is not enough. Attendees and meeting links are never included.

Weekly menu
-----------

Fill in the :guilabel:`Weekly menu` table of the newsletter, with one line per dish: the day, the
:guilabel:`Dish or menu` and, optionally, a :guilabel:`Description, allergens or price`. A day can
have several dishes; drag the lines to change their order. You can fill in several weeks ahead: each
issue contains only the dishes of its content period.

Product recommendations
-----------------------

Select the :guilabel:`Shop`, then the :guilabel:`Selection`:

- :guilabel:`Newest products`: the latest products, optionally of one :guilabel:`Shop category`;
- :guilabel:`Hand-picked products`: the :guilabel:`Products` you choose.

The issue shows the name of each product, its search engine description from the website, and a link
to its page. Only published products available in the shop are included. Prices are not shown, as
they can change; the reader sees the current price in the shop. The content period does not filter
the products: it only gives the dates of the offer. The same products can therefore appear in
several issues.

Upcoming events
---------------

Select the :guilabel:`Event website` and, to narrow the choice, an :guilabel:`Event template`. The
issue lists the published events that start in the content period, with their start time and a link.

Blog digest
-----------

Select the :guilabel:`Blog website` and the :guilabel:`Blog`. The issue lists the published posts,
newest first, with their subtitle or a short extract and a link. It covers the posts published since
the previous delivery day, up to the start of the current delivery day. For a newsletter sent every
two weeks, this is fourteen days.

Introduction
============

The :guilabel:`Standard introduction` is a text placed before the first item of each issue. It can
contain ``[week]``.

If the *AI* app is installed and configured, turn on :guilabel:`AI introduction` to have a short
introduction of one or two sentences written for each issue. It is off by default. Only the
introduction is written by the AI; the items, times and links always come from your data.

.. important::
   The AI provider receives up to twelve titles of the issue, the type of content, the period and the
   language. Do not put confidential information in the titles. Depending on your provider, each
   text can have a cost, also when you only refresh a preview.

If the AI is not available, or its answer cannot be used, the standard introduction is used instead.
If that is empty, the issue has no introduction. The :guilabel:`Introduction source` of the issue
shows what happened. Click :guilabel:`Refresh preview` to try again; the AI is also tried again at
the delivery time, unless you have already approved the issue.

The preview you refresh by hand uses the main AI model. Issues prepared on schedule use the
:guilabel:`Background AI Model`, which an administrator selects in :menuselection:`Settings --> AI`
(see :ref:`Background AI Model <ai/config/background-model>`). It must belong to an active API provider. If the
field is empty, the main model is used, provided it meets the same condition.

.. tip::
   With an AI introduction, turn on :guilabel:`Require approval` to read the text before it is sent.

How issues are prepared and sent
================================

#. **At 18:00 on the day before delivery**, in the time zone of the newsletter, the issue is
   prepared. Click :guilabel:`Refresh preview` to prepare it earlier, or to update it after a
   change.
#. **At the delivery time**, the content is collected again, so that late changes are included. The
   issue is then added to the queue of Email Marketing, which sends it to the current members of the
   mailing list. Unsubscribed and blacklisted contacts are left out as usual.

If nothing matches the period, no email is sent and the issue is skipped. A missed delivery is made
up for later on the same day only; the issues of earlier days are not sent afterwards.

The :guilabel:`Issues` of the newsletter have one of these statuses:

- :guilabel:`Prepared`: ready, and waiting for the delivery time or for your approval;
- :guilabel:`Approved`: approved by you, waiting for the delivery time;
- :guilabel:`Empty`: there is no content for the period yet;
- :guilabel:`Preview completed`: finished without sending, because of :guilabel:`Preview only`;
- :guilabel:`Queued`: handed over for sending. Open :guilabel:`Email and statistics` to follow the
  mailing;
- :guilabel:`Skipped`: not sent, because there was no content or no approval.

When an issue is skipped or cannot be prepared, the reason is displayed at the top of the newsletter
and in the list of newsletters.

.. _email_marketing/recurring-approval:

Approve each issue
------------------

With :guilabel:`Require approval`, an issue is sent only if you approve it before the delivery time:

#. Click :guilabel:`Refresh preview`, or open the prepared issue in the :guilabel:`Issues` list.
#. Read the issue and click :guilabel:`Approve this version`.

The approval is valid for this exact version. If the content, the delivery time, the mailing list or
the preview mode changes afterwards, refresh the preview and approve it again. Otherwise the issue is
skipped.

.. screenshot:: email-marketing-recurring-newsletter-issue
   :menu: Email Marketing ‣ Recurring newsletters ‣ (open a newsletter) ‣ (open an issue)
   :shows: A prepared issue with the Approve this version button, the status bar, the scheduled time, the mailing list, the number of items, the subject with the dates of the week and the preview of the email with the list of events.
   :highlight: The Approve this version button (red frame).
   :data: Newsletter "Weekly programme", three public events, "Require approval" on, "Preview only" off.
   :notes: English UI, light theme, 1440px width, crop to the form.

.. seealso::
   - :doc:`mailing_lists`
   - :doc:`unsubscriptions`
   - :doc:`analyze_metrics`
   - :doc:`../../productivity/ai/configuration`
