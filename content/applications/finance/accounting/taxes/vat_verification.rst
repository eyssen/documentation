===============================
VAT numbers verification (VIES)
===============================

`VAT Information Exchange System <https://ec.europa.eu/taxation_customs/vies/#/vat-validation>`_, or
**VIES**, is a tool provided by the European Commission that allows you to check the validity of VAT
numbers for companies registered in the European Union.

eYssen's VAT Validation feature uses the VIES to verify your contacts' VAT numbers directly from
eYssen's interface.

.. note::
   Regardless of whether or not the Verify VAT Numbers feature is enabled, eYssen checks the format
   of a contact's VAT against the `expected format of VAT numbers
   <https://en.wikipedia.org/wiki/VAT_identification_number>`_ from that country.

VIES VAT number verification
============================

To activate this feature, go to :menuselection:`Accounting --> Configuration --> Settings`. In the
:guilabel:`Taxes` section, enable the :guilabel:`Verify VAT Numbers` feature, and click on
:guilabel:`Save`.

Once the :guilabel:`Verify VAT Numbers` feature is enabled, if the contact's :guilabel:`Tax ID`
field is populated *and* its country is different from your company's country, eYssen displays an
:guilabel:`Intra-Community Valid` checkbox. eYssen tests the VAT number through the VIES and
automatically checks or unchecks the :guilabel:`Intra-Community Valid` checkbox depending on the
validity of the VAT number.

.. screenshot:: accounting-taxes-vies-intra-community-valid
   :menu: Contacts ‣ (open a company contact from another EU country)
   :shows: Contact form with the "Tax ID" field filled in and the "Intra-Community Valid" checkbox checked next to it.
   :highlight: The "Intra-Community Valid" checkbox (red frame).
   :data: Demo company contact from Belgium with a valid VAT number; "Verify VAT Numbers" enabled.
   :module: base_vat
   :notes: English UI, light theme, 1440px width, crop to the upper part of the form.

The :guilabel:`Intra-Community Valid` checkbox is read-only: a VAT number can only be marked as valid
by the VIES. To repeat the check (for example, if the company was recently created and its VAT
number was not yet in the VIES), click the refresh icon (:guilabel:`Check`) next to the checkbox.
eYssen queries the VIES, stores the result and shows it in a notification (*VAT number ... is valid
in the VIES system.* or *... is NOT valid in the VIES system.*); the date of the last check is shown
as :guilabel:`Last VIES Check` (except in databases with the Hungarian localization, which draws its
own refresh icon). If the VIES service cannot be reached, the message *The VIES service is currently
unavailable. Please try again later.* is displayed and the previous result is kept. The same contact
can be checked again after 30 seconds. Every change of the checkbox is logged in the chatter.

.. note::
   eYssen can :ref:`automatically apply fiscal positions <fiscal_positions/automatic>`. If the
   Verify VAT Numbers feature is enabled, any fiscal positions with VAT required enabled will
   require Intra-Community valid VAT numbers to apply automatically.
