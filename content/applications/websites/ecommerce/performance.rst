======================
Performance management
======================

eYssen integrates a variety of tools to analyze and improve the performance of your eCommerce
website.

Data monitoring
===============

**Website** allows monitoring and analysis of the sales performance of your eCommerce. To access the
**reporting view**, go to :menuselection:`Website --> Reporting --> Online Sales`. This dashboard
helps you monitor everything related to sales, such as sales performance per product, category, day,
etc.

.. screenshot:: ecommerce-performance-reporting
   :menu: Website ‣ Reporting ‣ Online Sales
   :shows: The eCommerce reporting page in graph view with the Measures drop-down menu and the period comparison.
   :highlight: The Measures drop-down menu (red frame).
   :data: Sales of the last three months.
   :module: website_sale
   :notes: English UI, light theme, 1440px width.

By clicking :guilabel:`Measures`, you can select the type of measurement used, such as:

- :guilabel:`Margin`;
- :guilabel:`Qty Invoiced`;
- :guilabel:`Untaxed Total`;
- :guilabel:`Volume`;
- ...

Other options include **multiple views (Pivot, etc.)**, **comparison** by periods or years, and the
export of the report to a file.

Analytics
=========

It is possible to link your eYssen website with :ref:`analytics/plausible` and
:ref:`analytics/google-analytics`.

.. _ecommerce/performance/visitors:

Visitor tracking on busy websites
=================================

Every page view updates the visitor record of the person browsing, which can create database
contention on a website with a lot of traffic. To reduce it, go to :menuselection:`Website -->
Configuration --> Settings` and scroll to the :guilabel:`Performance` section. The options are
set per website, and all of them are off by default, so the standard behavior is kept until you
enable them:

- :guilabel:`Throttle Visitor Updates`: a visitor who was already active within the configured
  :guilabel:`Delay` (in minutes, 5 by default; it cannot be negative) is not updated again.
  A new visitor is still created, and a changed timezone is still saved.
- :guilabel:`Ignore Bots`: page views of crawlers and pages that answer with a 404 error do not
  create or update visitors.
- :guilabel:`Read-only Visitor on AJAX Calls`: AJAX calls only read the visitor. A missing visitor
  is still created when it is needed, but an existing one is not updated.

.. screenshot:: ecommerce-performance-visitor-settings
   :menu: Website ‣ Configuration ‣ Settings
   :shows: The Performance section of the website settings with the Throttle Visitor Updates option enabled and its Delay field, and the Ignore Bots and Read-only Visitor on AJAX Calls options.
   :highlight: The three options of the Performance section (red frame).
   :data: Demo website with Throttle Visitor Updates enabled, delay 5 minutes.
   :notes: English UI, light theme, 1440px width, crop to the Performance block.

.. note::
   With the website's newsletter subscription block, an anonymous visitor who has not entered an
   email address or a mobile number yet is known not to be a subscriber, so the page no longer
   asks the server about it.

With the **Theme Prime** theme, install the *Theme Prime Extra* app to speed up the shop. The next
page of products is loaded in the background, and the product counts of the filters are loaded after
the products are displayed. The app has no settings.

.. _ecommerce/performance/email_queue:

Email queue optimization
========================

For websites handling flash sales (e.g., event ticket sales) or experiencing high traffic spikes,
order confirmation emails can become a performance bottleneck, potentially slowing down the checkout
process for other customers.

To improve performance, these emails can be queued and processed separately from the order
confirmation flow. This is managed by the :guilabel:`Sales: Send pending emails` scheduled action,
which sends queued emails as soon as possible.

To enable asynchronous email sending:

#. Enable the :doc:`developer mode </applications/general/developer_mode>`.
#. Go to :menuselection:`Apps`, remove the :guilabel:`Apps` filter, and install the :guilabel:`Sales
   - Async Emails` module.
#. Go to :menuselection:`Settings --> Technical --> System Parameters` and set the
   :guilabel:`sale.async_emails` system parameter to `True`.
#. Go to :menuselection:`Settings --> Technical --> Scheduled Actions` and ensure that the
   :guilabel:`Sales: Send pending emails` scheduled action is enabled.

.. caution::
   Enabling this feature may delay order confirmation and invoice emails by a few minutes. It is
   recommended only for high-traffic websites, as it can introduce unnecessary delays for e-commerce
   websites with moderate traffic.
