================================================================
Electronic invoicing (:abbr:`EDI (electronic data interchange)`)
================================================================

EDI, or electronic data interchange, is the inter-company communication of business documents, such
as purchase orders and invoices, in a standard format. Sending documents according to an EDI
standard ensures that the system receiving the message can interpret the information correctly.
Various EDI file formats are available depending on your company's country.

The EDI feature allows companies to automate administrative processes. It may also be required by
some governments for fiscal control or to support administrative procedures. Electronic sending of
documents such as customer invoices, credit notes, or vendor bills is one application of EDI.

eYssen supports e-invoicing in many countries. Refer to the :ref:`country's page
<accounting/e-invoicing/peppol-country-specific>` for more details.

.. seealso::
   :doc:`Fiscal localizations documentation <../../fiscal_localizations>`

.. _accounting/e-invoicing/configuration:

Configuration
=============

By default, the format available in the :ref:`send window <accounting/e-invoicing/generation>`
depends on the customer's country.

To define a specific e-invoicing format for a customer, go to :menuselection:`Accounting -->
Customers --> Customers`, access the customer form, go to the :guilabel:`Accounting` tab, and select
the appropriate :guilabel:`Format` in the :guilabel:`Customer invoices` section.

.. _accounting/e-invoicing/generation:

E-invoice generation
====================

From a confirmed invoice, click :guilabel:`Send`. In the :guilabel:`Print & Send` window, enable the
relevant e-invoicing format option (e.g., :guilabel:`by Peppol`), then click :guilabel:`Send` to
generate and attach the corresponding e-invoicing XML file.

.. _accounting/e-invoicing/peppol:

Peppol
======

The `Peppol <https://peppol.org/about/>`_ network ensures the exchange of documents and information
between companies and governmental authorities. It is primarily used for electronic invoicing, and
its access points (connectors to the Peppol network) allow companies to send electronic documents
such as customer invoices and credit notes and receive documents like vendor bills and refunds.

In this case, Odoo S.A. acts as both an **access point** and an :abbr:`SMP (Service Metadata
Publisher)` and enables electronic invoicing transactions without the need to send invoices or bills
by email or post.

.. note::
   - Peppol registration is **free**. The Peppol connection uses the access point service of Odoo
     S.A. (through the *Odoo Proxy* connection of the `account_peppol` module).
   - Supported formats for sending documents include **BIS Billing 3.0, XRechnung CIUS, and
     NLCIUS**.
   - | The following **countries** are eligible for **Peppol registration in eYssen**:
     | Andorra, Albania, Austria, Bosnia and Herzegovina, Belgium, Bulgaria, Switzerland, Cyprus,
       Czech Republic, Germany, Denmark, Estonia, Spain, Finland, France, United Kingdom, Greece,
       Croatia, Hungary, Ireland, Iceland, Italy, Liechtenstein, Lithuania, Luxembourg, Latvia,
       Monaco, Montenegro, North Macedonia, Malta, Netherlands, Norway, Poland, Portugal, Romania,
       Serbia, Sweden, Slovenia, Slovakia, San Marino, Turkey, Holy See (Vatican City State).

.. _accounting/e-invoicing/peppol-registration:

Registration
------------

To register on Peppol, go to :menuselection:`Accounting --> Configuration --> Settings` and scroll
to the :guilabel:`PEPPOL Electronic Invoicing` section. Then, follow these steps:

#. Click :guilabel:`Activate Electronic Invoicing` in the :guilabel:`PEPPOL Electronic Invoicing`
   section and fill in the following fields:

   - Using the :icon:`fa-caret-down` :guilabel:`(down arrow)` icon, make sure the relevant
     country-specific Peppol endpoint identifier is selected in the dropdown list, then enter your
     Peppol endpoint (usually a Company Registry or VAT number).
   - :guilabel:`Email`

#. Read the conditions displayed in the window. By continuing, you confirm that you are authorized
   to register the company as a legal representative, and you authorize Odoo S.A. to send and
   receive e-invoices on its behalf.
#. Click :guilabel:`Activate Peppol`. For some identifiers, a web page opens to verify your
   identity; follow its instructions to return to eYssen and complete the registration. The
   registration is then pending activation.

   .. seealso::
      `Peppol endpoint - OpenPeppol eDEC Code Lists <https://docs.peppol.eu/edelivery/codelists/>`_
      (open the "Participant Identifier Schemes" as HTML page)

#. Select another purchase journal in the :guilabel:`Incoming Invoices Journal` field if necessary,
   and :guilabel:`Save`.
#. The registration should be automatically activated within a day.

All invoices and vendor bills can then be sent directly using Peppol.

.. note::
   - To update the :guilabel:`Primary contact email`, modify it and click :guilabel:`Update`.
   - If you are using an access point from a previous provider, make sure to deregister from it
     first, then register with your new access point, unless it's Hermes (BOSA). If using Hermes
     (BOSA), no action is needed; the migration is handled automatically.

.. tip::
   - To manually trigger the scheduled action used to check the Peppol registration status, enable
     :ref:`developer mode <developer-mode>`, open the Settings app, go to :menuselection:`Settings
     --> Technical --> Scheduled actions`, and search for :guilabel:`Peppol: update participant
     status`. Open the scheduled action, then click :guilabel:`Run Manually`.
   - To try Peppol without sending real data, enable demo mode by selecting :guilabel:`Odoo Demo
     ID` as the Peppol endpoint identifier. To switch back to production mode, change the
     :guilabel:`account_peppol.edi.mode` system parameter to `prod` mode before activating Peppol in
     production.
   - For advanced testing on Peppol's dedicated test network, use the test mode by setting the
     :guilabel:`account_peppol.edi.mode` system parameter to `test`. This option is intended for
     experienced users only.

.. _accounting/e-invoicing/contact-verification:

Contact verification
--------------------

Before sending an invoice to a contact using Peppol, make sure the contact is registered as a Peppol
participant. To do so, follow these steps:

#. Go to :menuselection:`Accounting --> Customers --> Customers` and access the customer's form.
#. In the :guilabel:`Accounting tab`, check the following information in the :guilabel:`Customer
   invoices` section:

   - :guilabel:`eInvoice format`: Select the relevant format.
   - Using the :icon:`fa-caret-down` :guilabel:`(down arrow)` icon, make sure the relevant
     country-specific Peppol endpoint identifier is selected in the dropdown list, then enter the
     customer's endpoint identifier, usually a Company Registry or VAT number.

#. To verify the contact, enable :ref:`developer mode <developer-mode>` and click
   :guilabel:`Verify`. Its :guilabel:`Peppol status` is marked as :guilabel:`Valid` if the contact is
   found on the Peppol network.

.. screenshot:: accounting-e-invoicing-peppol-contact
   :menu: Accounting ‣ Customers ‣ Customers ‣ (open a customer) ‣ Accounting tab
   :shows: "Customer Invoices" section with the "eInvoice format" (BIS Billing 3.0), the Peppol endpoint scheme and identifier, the "Verify" button and the "Peppol status" = Valid.
   :highlight: The Peppol endpoint fields and the "Peppol status" (red frame).
   :data: Belgian demo customer registered on Peppol; developer mode enabled.
   :module: account_peppol
   :notes: English UI, light theme, 1440px width. Use demo mode (Odoo Demo ID).

.. important::
   While eYssen prefills the endpoint number based on the information available for a contact,
   verifying these details with the contact is recommended.

.. _accounting/e-invoicing/send-invoices:

Send invoices
-------------

Posted invoices to be sent via Peppol are marked as :guilabel:`Ready to send` in the invoice's
:guilabel:`Peppol status` field.

.. note::
   All invoices that are ready to be sent via Peppol can be viewed in the following ways:

   - In the :guilabel:`Invoices` list view, use the :icon:`oi-settings-adjust` (optional columns)
     button to add the :guilabel:`Peppol status` column or apply the :guilabel:`Peppol
     Ready` filter in the search bar.
   - In the Accounting dashboard, click :guilabel:`Peppol ready invoices` on the relevant sales
     journal.

To send the invoice to the customer via Peppol, click :guilabel:`Send` on the confirmed invoice
form. In the :guilabel:`Print & Send` window, enable the :guilabel:`by Peppol` option and click
:guilabel:`Send`.

.. tip::
   - :ref:`Multiple invoices <accounting/invoice/sending-multiple-invoices>` can also be sent in
     batches via Peppol.
   - Set the preferred :ref:`Invoice sending <accounting/invoice/sending>` method for a customer to
     :guilabel:`by Peppol` in the :guilabel:`Customer Invoices` section of the customer form's
     :guilabel:`Accounting` tab.

The status is updated to :guilabel:`Done` once the invoices have been successfully delivered to the
contact's access point.

.. tip::
   To manually trigger the scheduled action used to check the invoices' status, go to the
   Accounting dashboard and click :guilabel:`Fetch Peppol invoice status` on the corresponding sales
   journal.

   .. screenshot:: accounting-e-invoicing-peppol-fetch-status
      :menu: Accounting ‣ Dashboard
      :shows: Sales journal card with the "Peppol ready invoices" link and the dropdown menu containing "Fetch Peppol invoice status".
      :highlight: "Fetch Peppol invoice status" (red frame).
      :data: Belgian demo company registered on Peppol (demo mode).
      :module: account_peppol
      :notes: English UI, light theme, crop to the journal card.

.. _accounting/e-invoicing/receive-vendor-bills:

Receive vendor bills
--------------------

New documents received via Peppol are checked multiple times a day. Received documents are
automatically imported into the purchase journal set in the :guilabel:`PEPPOL Electronic Invoicing`
section, and corresponding vendor bills are created as drafts and appear in the vendor bills list
view.

.. tip::
   To manually trigger the scheduled action to retrieve incoming Peppol documents, go to the
   Accounting dashboard and click :guilabel:`Fetch from Peppol` on the main Peppol purchase journal.

   .. screenshot:: accounting-e-invoicing-peppol-fetch-bills
      :menu: Accounting ‣ Dashboard
      :shows: Purchase journal card with the "Fetch from Peppol" link.
      :highlight: "Fetch from Peppol" (red frame).
      :data: Belgian demo company registered on Peppol (demo mode).
      :module: account_peppol
      :notes: English UI, light theme, crop to the journal card.

.. _accounting/e-invoicing/peppol-deregister:

Peppol deregistration from eYssen
---------------------------------

Only one Peppol receiver registration can be active for each Peppol endpoint identifier at a time.
To stop using Odoo S.A. as the Peppol access point, e.g., to switch to another provider or
reconfigure the registration for a new database, you must first deregister from Peppol. To do so, go
to :menuselection:`Accounting --> Configuration --> Settings`, scroll down to the :guilabel:`PEPPOL
Electronic Invoicing` section, click :guilabel:`Remove from Peppol`, and confirm.

Once removed, the Peppol registration is deleted from the database, and documents can no longer be
sent or received via Peppol in eYssen.

.. _accounting/e-invoicing/peppol-country-specific:

Country-specific e-invoicing details
====================================

Refer to the following pages for detailed, country-specific information:

- :doc:`Austria <electronic_invoicing/austria>`
- :doc:`Belgium <electronic_invoicing/belgium>`
- :doc:`Croatia <electronic_invoicing/croatia>`
- :doc:`Estonia <electronic_invoicing/estonia>`
- :doc:`Finland <electronic_invoicing/finland>`
- :doc:`Hungary <electronic_invoicing/hungary>`
- :doc:`Ireland <electronic_invoicing/ireland>`
- :doc:`Italy <electronic_invoicing/italy>`
- :doc:`Latvia <electronic_invoicing/latvia>`
- :doc:`Lithuania <electronic_invoicing/lithuania>`
- :doc:`Luxembourg <electronic_invoicing/luxembourg>`
- :doc:`Netherlands <electronic_invoicing/netherlands>`
- :doc:`Norway <electronic_invoicing/norway>`
- :doc:`Romania <electronic_invoicing/romania>`
- :doc:`Spain <electronic_invoicing/spain>`
- :doc:`Spain - Basque Country <electronic_invoicing/basque_country>`
- :ref:`United Arab Emirates <uae/e-invoicing>`

.. _accounting/e-invoicing/greece:

Greece
------

Invoices are sent to myDATA with the credentials entered in the :guilabel:`Electronic Invoicing -
myDATA` section of :menuselection:`Accounting --> Configuration --> Settings`. Sending customer
invoices also requires the :guilabel:`YPAHES Provider API Token`, entered in the same section. If
the field is missing, install the :guilabel:`Greece - myDATA E-invoicing through e-invoo (direct
API)` module.

.. _accounting/e-invoicing/poland:

Poland
------

Invoices are exchanged with the national system, KSeF. To connect the company, go to
:menuselection:`Accounting --> Configuration --> Settings`, enable :guilabel:`Allow KSeF
integration`, and select the :guilabel:`KSeF Certificate`. Invoices are then sent with the
:guilabel:`by KSeF (e-Faktura)` option of the :guilabel:`Send` window.

**Vendor bills** are downloaded from KSeF in batches. After the first download, older bills are
retrieved automatically, week by week, back to January 31, 2026. The :guilabel:`KSeF batch download`
setting shows how far back the bills have been requested; you normally do not need to change it.
KSeF prepares each batch in the background, so the bills do not appear immediately, and a new manual
request is possible only after 15 minutes.

**When KSeF is unavailable**, the invoices that you send are issued automatically in the *Offline24*
mode, if a :guilabel:`KSeF Offline Certificate` is selected in the settings. It is a separate
certificate, which is only used to sign the offline invoices. Then:

- The invoice is issued with two QR codes on its PDF, and its status is :guilabel:`Offline
  (Pending)`. It is sent automatically once KSeF is available again.
- The :guilabel:`Offline24 Submission Deadline` in the :guilabel:`PL Extra` tab shows by when KSeF
  must receive the invoice. If the status is :guilabel:`Offline (Failed)`, eYssen tries again
  automatically, usually after one hour. Check the error and correct its cause before the deadline.
- The invoice can no longer be reset to draft or cancelled. To correct it, create a credit note,
  which can be sent once KSeF has accepted the original invoice.

.. _accounting/e-invoicing/slovakia:

Slovakia
--------

Slovak companies need the :guilabel:`Slovak - E-Invoicing (Peppol)` module, which is installed
automatically with the Slovak accounting package, to register on Peppol. The company is identified
by its :guilabel:`DIČ`, and the :ref:`registration <accounting/e-invoicing/peppol-registration>` has
additional steps, listed in the registration window:

#. On the `Slovak government portal <https://vpds.financnasprava.sk>`_, register the company and
   designate Odoo S.A. as its service provider.
#. The portal sends a verification token by email. Enter it in the registration window.
#. Click :guilabel:`Activate Peppol`.

For invoices exchanged through Peppol with another Slovak company, the :guilabel:`Tax Data Document`
is attached to the invoice automatically, usually within a day.
