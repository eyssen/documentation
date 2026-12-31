==================================
Default terms and conditions (T&C)
==================================

Specifying terms and conditions is essential to establish important contractual points, such as
return and refunds, warranty, and after-sale services.

You can add default terms and conditions at the bottom of all customer invoices, sales orders, and
quotations, either as text or a link to a web page.

Configuration
=============

Go to :menuselection:`Accounting --> Configuration --> Settings`. Under the :guilabel:`Customer
Invoices`, enable :guilabel:`Default Terms & Conditions`. By default, the :guilabel:`Add a Note`
option is selected, and the terms and conditions are displayed at the bottom of the document. Enter
the terms and conditions in the text box below.

.. screenshot:: accounting-terms-conditions-note
   :menu: Accounting ‣ Configuration ‣ Settings
   :shows: "Customer Invoices" section: "Default Terms & Conditions" enabled, "Add a Note" selected, and the terms text box filled in.
   :highlight: The setting block (red frame).
   :data: Demo company "YourCompany HU".
   :module: account
   :notes: English UI, light theme, 1440px width. Crop to the setting.

.. tip::
   You can also add a PDF version of your terms and conditions as an attachment when sending the
   document via email. Edit the email templates if you want to include them by default.

.. note::
   If the terms text box is empty, a note written manually on an invoice can be emptied when its
   data, such as the customer, changes. To keep it, enable :guilabel:`Keep Invoice Notes` in the
   :guilabel:`Invoice Details` section of the same settings.

Alternatively, to display the terms and conditions on a web page, select the :guilabel:`Add a link
to a Web Page` option and click :guilabel:`Save`. Click :guilabel:`Update Terms`, edit the
content, and click :guilabel:`Save`. The link to that page is then added as a note in your document.

.. note::
   You can edit the layout and content of the page using the :doc:`Website
   </applications/websites/website>` app. If the Website app is activated, :guilabel:`Update Terms`
   opens the page in the website editor.

.. screenshot:: accounting-terms-conditions-webpage
   :menu: (invoice portal) ‣ Terms & Conditions page
   :shows: The public "Terms & Conditions" web page opened from the link printed on the invoice.
   :data: Demo company "YourCompany HU".
   :module: account
   :notes: English UI, light theme, 1440px width.
