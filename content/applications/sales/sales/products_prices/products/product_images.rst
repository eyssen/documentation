=================================
Product images with Google Images
=================================

Having appropriate product images in eYssen is useful for a number of reasons. However, if a lot of
products need images, assigning them can become incredibly time-consuming.

Fortunately, by configuring the *Google Custom Search* API within an eYssen database, finding
product images for products (based on their barcode) is extremely efficient.

.. _product_images/configuration:

Configuration
=============

In order to utilize *Google Custom Search* within an eYssen database, both the database and the
Google API must be properly configured.

.. note::
   Free Google accounts allow users to select up to 100 free images per day. If a higher amount is
   needed, a billing upgrade is required.

.. _product_images/google-api-dashboard:

Google API dashboard
--------------------

#. Go to the `Google Cloud Platform API & Services <https://console.developers.google.com/>`_ page
   to generate Google Custom Search API credentials. Then, log in with a Google account. Next, agree
   to their :guilabel:`Terms of Service` by checking the box, and clicking :guilabel:`Agree and
   Continue`.
#. From here, select (or create) an API project to store the credentials. Start by giving it a
   memorable :guilabel:`Project Name`, select a :guilabel:`Location` (if any), then click
   :guilabel:`Create`.
#. With the :guilabel:`Credentials` option selected in the left sidebar, click :guilabel:`Create
   Credentials`, and select :guilabel:`API key` from the drop-down menu.

#. Doing so reveals an :guilabel:`API key created` pop-up window, containing a custom :guilabel:`API
   key`. Copy and save :guilabel:`Your API key` in the pop-up window -- it will be used later. Once
   the key is copied (and saved for later use), click :guilabel:`Close` to remove the pop-up window.

#. On this page, search for `Custom Search API`, and select it.

#. From the :guilabel:`Custom Search API` page, enable the API by clicking :guilabel:`Enable`.

.. _product_images/google-pse-dashboard:

Google Programmable Search dashboard
------------------------------------

#. Next, go to `Google Programmable Search Engine <https://programmablesearchengine.google.com/>`_,
   and click either of the :guilabel:`Get started` buttons. Log in with a Google account, if not
   already logged in.

#. On the :guilabel:`Create a new search engine` form, fill out the name of the search engine, along
   with what the engine should search, and be sure to enable :guilabel:`Image Search` and
   :guilabel:`SafeSearch`.

#. Validate the form by clicking :guilabel:`Create`.
#. Doing so reveals a new page with the heading: :guilabel:`Your new search engine has been
   created`.

#. From this page, click :guilabel:`Customize` to open the :menuselection:`Overview --> Basic` page.
   Then, copy the ID in the :guilabel:`Search engine ID` field. This ID is needed for the eYssen
   configuration.

.. _product_images/setup-in-odoo:

eYssen
------

#. In the eYssen database, go to the :menuselection:`Settings app` and scroll to the
   :guilabel:`Integrations` section. From here, check the box beside :guilabel:`Google Images`.
   Then, click :guilabel:`Save`.

   .. screenshot:: sales-product-images-odoo-setting
      :menu: Settings ‣ General Settings
      :shows: The Integrations section of the general settings with the "Google Images" checkbox enabled and the API Key and Search Engine ID fields beneath it.
      :highlight: The API Key and Search Engine ID fields (red frame).
      :data: Throw-away credentials; mask both values.
      :module: product_images
      :notes: English UI, light theme, 1440px width, crop to the setting block. Use throw-away secrets and mask them.

#. Next, return to the :menuselection:`Settings app`, and scroll to the :guilabel:`Integrations`
   section. Then, enter the :guilabel:`API Key` and :guilabel:`Search Engine ID` in the fields
   beneath the :guilabel:`Google Images` feature.
#. Click :guilabel:`Save`.

.. _product_images/get-product-images:

Product images in eYssen with Google Custom Search API
======================================================

Adding images to products in eYssen can be done on any product or product variant. This process can
be completed in any eYssen application that provides access to product pages (e.g. *Sales* app,
*Inventory* app, etc.).

Below is a step-by-step guide detailing how to utilize the *Google Custom Search API* to assign
images to products in eYssen using the eYssen *Sales* application:

#. Navigate to the :guilabel:`Products` page in the *Sales* app (:menuselection:`Sales app -->
   Products --> Products`). Or, navigate to the :guilabel:`Product Variants` page in the *Sales* app
   (:menuselection:`Sales app --> Products --> Product Variants`).
#. Select the desired product that needs an image.

   .. note::
      Only products (or product variants) that have a barcode, but **not** an image, are processed.

      If a product with one or more variants is selected, each variant that matches the
      aforementioned criteria is processed.

#. Click the :guilabel:`Action ⚙️ (gear)` icon on the product page, and select :guilabel:`Get
   Pictures from Google Images` from the menu that pops up.

   .. screenshot:: sales-product-images-action-menu
      :menu: Sales ‣ Products ‣ Product Variants
      :shows: The product-variants list with several records selected and the gear (Actions) menu open on "Get Pictures from Google Images".
      :highlight: The "Get Pictures from Google Images" item (red frame).
      :data: Three product variants selected.
      :module: product_images
      :notes: English UI, light theme, 1440px width, crop to the open menu.

#. On the pop-up window that appears, click :guilabel:`Get Pictures`.

   .. screenshot:: sales-product-images-confirm-popup
      :menu: Sales ‣ Products ‣ Product Variants ‣ Get Pictures from Google Images
      :shows: The confirmation pop-up with the "Get Pictures" button.
      :highlight: The "Get Pictures" button (red frame).
      :data: Three variants selected.
      :module: product_images
      :notes: English UI, light theme, 1440px width, crop to the pop-up.

#. Once clicked, the image(s) will appear incrementally.

   .. note::
      Only the first 10 images are fetched immediately. If you selected more than 10, the rest are
      fetched as a background job.

      The background job processes about 100 images in a minute. If the quota authorized by Google
      (either with a free or a paid plan) is reached, the background job puts itself on hold for 24
      hours. Then, it will continue where it stopped the day before.

.. seealso::
   `Create, modify, or close your Google Cloud Billing account
   <https://cloud.google.com/billing/docs/how-to/manage-billing-account>`_
