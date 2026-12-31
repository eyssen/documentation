===================
Hungarian invoicing
===================

With :guilabel:`Hungarian Invoicing and NAV Data Reporting` ticked in the :guilabel:`Hungarian
Invoicing` section of :menuselection:`Accounting --> Configuration --> Settings`, customer invoices
and vendor bills follow the Hungarian VAT Act. The features below apply to companies whose fiscal
country is Hungary.

.. _localizations/hungary/fulfillment-date:

Fulfillment date
================

The :guilabel:`Fulfillment Date` (*teljesítés időpontja*) is displayed below the :guilabel:`Invoice
Date` on customer invoices, vendor bills and credit notes, and the :guilabel:`Accounting Date` is
always visible.

- On customer invoices, the accounting date must be equal to the fulfillment date. If they differ,
  the red banner *The Accounting Date is not the same as the Fulfillment Date!* is displayed and the
  invoice cannot be confirmed.
- If the fulfillment date is empty when :guilabel:`Confirm` is clicked, a :guilabel:`Fulfillment
  Date` dialog asks whether today can be used: :guilabel:`Yes, use today` or :guilabel:`No, keep
  editing`.
- When a sales order with *delivered quantities* products is invoiced, the accounting and
  fulfillment dates are set to the date of the latest delivery. The dates of posted invoices are never
  recomputed.
- The fulfillment date of a final invoice cannot be earlier than the fulfillment date of a down
  payment invoice deducted on it.
- On vendor bills, the accounting date follows the fulfillment date.
- Corrective invoices and credit notes inherit the fulfillment date and the accounting date of the
  original invoice, when the original has a fulfillment date. Otherwise the dates already entered
  on the corrective invoice stay as they are.
- The exchange rate of foreign-currency invoices is the rate of the fulfillment date (today's rate
  if the fulfillment date is in the future). It is refreshed when the invoice is confirmed, unless a
  user entered another rate on the invoice. The printed invoice repeats the VAT summary in HUF and
  shows the exchange rate.

A yellow banner *The invoice is not made out to the company, but to a contact or delivery address!*
warns when the selected customer is a child contact of a company (:guilabel:`Contact Warning` setting
in the :guilabel:`Invoice Details` section).

.. _localizations/hungary/accounting-date:

.. note::
   With the :guilabel:`Accounting Date by the Entered Date` setting (:guilabel:`Hungarian Invoicing`
   section), the accounting date is worked out from the date entered on the invoice and not from the
   invoice date, and a customer invoice of a locked period is booked on the first day of the current
   month at the latest.

.. screenshot:: finance-fl-hungary-invoice-form
   :menu: Accounting ‣ Customers ‣ Invoices ‣ New
   :shows: Draft customer invoice of a Hungarian company: "Invoice Date", "Fulfillment Date", "Accounting Date", "Payment terms", "Recipient Bank" on the right; "Continuous Fulfillment", "Aggregate Invoice" and "The invoice includes an intermediated service" checkboxes under "Reference"; the tabs "Invoice Lines", "Payment Dates", "Other Info", "Related Invoices", "NAV".
   :highlight: The "Fulfillment Date" field and the three checkboxes (red frames).
   :data: Customer "Minta Kft." (with aggregate invoice agreement), one line "Consulting", 100,000 HUF + 27% VAT.
   :notes: English UI, light theme, 1440px width, crop to the form sheet.

.. _localizations/hungary/invoice-checks:

Checks at confirmation
======================

A **customer invoice** or credit note can only be confirmed if

- the customer has a country, ZIP code, city and street;
- a domestic company customer has a valid :ref:`Hungarian tax number
  <localizations/hungary/contacts>` (when the NAV data reporting is enabled), and an EU company
  customer has an EU VAT number that is valid in VIES;
- the fulfillment date is set and equals the accounting date;
- payment terms or a due date are set, and the due date is not earlier than the invoice date;
- the invoice date is **today** (the date of issue cannot be backdated or postdated);
- a :guilabel:`Recipient Bank` account is selected;
- every product line has exactly one tax whose rate matches its :ref:`tax group
  <localizations/hungary/taxes>`, and a VTSZ number if the tax requires it;
- a credit note refers to its original invoice (create it from the original invoice).

A **vendor bill** needs an invoice date, a fulfillment date and a :guilabel:`Bill Reference`; a vendor
credit note also needs its original bill (:guilabel:`Related Invoices` tab).

A sales order of a Hungarian company cannot be confirmed without :guilabel:`Payment Terms`
(:guilabel:`Require Payment Terms` in the settings of the *Sales* app, ticked by default for Hungarian
companies).

.. _localizations/hungary/continuous:

Continuous fulfillment
======================

For periodic settlements (*folyamatos teljesítés*, Section 58 of the VAT Act), tick
:guilabel:`Continuous Fulfillment` on the draft invoice. The columns :guilabel:`Start of Period` and
:guilabel:`Fulfillment Date / End of Period` appear on the invoice lines; the end of the period is
mandatory on every product line. The copy icon next to a date copies it to all lines.

The :guilabel:`Fulfillment Date` of the invoice becomes read-only and is computed from the latest
end of period, the invoice date and the due date:

.. list-table::
   :header-rows: 1
   :widths: 60 40

   * - Situation
     - Fulfillment date
   * - The due date is before the end of the period and the invoice is issued before the due date
     - Invoice date
   * - The due date is before the end of the period and the invoice is issued on or after the due
       date
     - End of the period
   * - The due date is the end of the period
     - End of the period
   * - The due date is after the end of the period, by no more than 60 days
     - Due date
   * - The due date is more than 60 days after the end of the period
     - End of the period + 60 days

The period (or the fulfillment date of the line) is printed under each invoice line, and the text
*Continuous fulfillment* is printed in the header of the invoice.

.. _localizations/hungary/subscription:

.. note::
   Invoices generated by the *Subscriptions* app are **not** marked as continuous fulfillment
   automatically, not even with the :guilabel:`Continuous Supply on Subscriptions` setting, which only
   works out the periodic settlement and its fulfillment date in fields that are not displayed. Tick
   :guilabel:`Continuous Fulfillment` and check the line periods on the draft invoice before
   confirming it.

.. _localizations/hungary/aggregate:

Aggregate invoices
==================

An aggregate invoice (*gyűjtőszámla*) lists several supplies of a period, each with its own
fulfillment date. The :guilabel:`Aggregate Invoice` checkbox is available if the customer has an
:guilabel:`Aggregate Invoice Aggreement` (:ref:`contact form <localizations/hungary/contacts>`); it
cannot be combined with :guilabel:`Continuous Fulfillment`.

- Every product line needs a :guilabel:`Fulfillment Date / End of Period`.
- All line dates must fall into the same calendar month, cannot be in the future, and the start of
  a period cannot be later than its end.
- The :guilabel:`Fulfillment Date` of the invoice is the latest line date.
- Taxes flagged :guilabel:`Aggregate invoice cannot be issued with this VAT rate` cannot be used.
- An invoice of several delivery notes that fall on different days can only be confirmed as an
  aggregate invoice.

The invoice is reported to NAV in the *aggregate* invoice category.

.. _localizations/hungary/intermediated:

Intermediated services
======================

Tick :guilabel:`The invoice includes an intermediated service` (*közvetített szolgáltatás*) to
display the :guilabel:`Intermediated Service` checkbox on the lines, then mark the relevant lines.
Lines of products with :guilabel:`Intermediated Service by Default` are marked automatically. At
least one line must be marked if the invoice-level checkbox is ticked. The text *The invoice includes
an intermediated service.* is printed on the invoice and the flag is reported to NAV line by line.

.. _localizations/hungary/corrective:

Corrective invoices and credit notes
====================================

A posted invoice cannot be modified. It can be **cancelled** with a credit note (*sztornó számla*) or
**corrected** with a corrective invoice (*helyesbítő számla*). All three documents share the number
sequence of the journal and are reported to NAV as a chain. The features of this section are the
:guilabel:`Corrective Invoices` and :guilabel:`Credit Notes Keep the Dates and Terms` settings of the
:guilabel:`Invoice Details` section, which are switched on together with the Hungarian invoicing.

Credit note
-----------

The :guilabel:`Credit Note` button is available on posted, **unpaid** invoices that have no
corrective, advance or final invoice linked to them. Click :guilabel:`Reverse` in the dialog; the
invoice cannot be replaced by a new draft in the same step. :guilabel:`Payment Term` can be changed in
the dialog. A credit note for the full amount is reported to NAV as a storno, a credit note whose
lines were reduced as a modification. The credit note
keeps the fulfillment date, the accounting date and the exchange rate of the original invoice. A
credit note or a corrective invoice cannot be credited again.

.. tip::
   Tick :guilabel:`Post Credit Notes Automatically` in the :guilabel:`Invoice Details` section of the
   Accounting settings to confirm credit notes as soon as they are created.

Corrective invoice
------------------

On a posted customer invoice, click :guilabel:`Corrective Invoice`. A draft is created with the
title *Corrective Invoice*, today as invoice date, the fulfillment and accounting dates of the
original invoice, and:

- a section *Corrected lines* containing what is left of every line of the original invoice with a
  **negative quantity**, each followed by a note with the original quantity, unit price and discount.
  Earlier corrections and credit notes of the invoice are deducted and listed in the note; of a line
  that was corrected in full, only the note is left;
- an empty section *New lines* for lines that were missing from the original invoice.

On the corrected lines only the :guilabel:`Quantity` and the :guilabel:`Label` can be edited. Enter
the quantity **by which** the original line changes: if 10 pieces were invoiced and 5 were delivered,
enter `-5`; to invoice 15 instead of 10, enter `5`. The pre-filled quantities reverse what is left of
the original invoice completely, so delete the lines that need no correction. A correction that takes
more from a line than what is left of it is refused when it is confirmed.

.. screenshot:: finance-fl-hungary-corrective-invoice
   :menu: Accounting ‣ Customers ‣ Invoices ‣ (posted invoice) ‣ Corrective Invoice
   :shows: Draft corrective invoice: title "Corrective Invoice", the red explanation box above the lines, section "Corrected lines" with a negative-quantity line and its note about the original data, section "New lines", and the lock toggle above the lines.
   :highlight: The quantity cell of the corrected line (red frame).
   :data: Original invoice "KI/2026/00012": 10 pcs "Office Chair" at 25,000 HUF; corrective quantity -5.
   :notes: English UI, light theme, 1440px width, crop to the lines area.

When the corrective invoice is confirmed and its total is negative, it is converted into a
*Corrective Credit Note* automatically. The printed titles are *Correction Invoice* and *Correction
Credit Note*.

:guilabel:`Corrective Invoice to Zero` is available on invoices that are already (partially) paid.
It creates a corrective invoice that brings the original invoice, together with its previous
corrections, to zero, while the payments stay reconciled with the original invoice. If nothing is left
to correct, a message is shown and no document is created.

The :guilabel:`Corrective Invoices` tab links the documents of a chain: :guilabel:`Original Invoice`,
:guilabel:`Correction Serial Number` and the list of the posted corrections. The :guilabel:`Related
Invoices` tab shows the invoice reversed by a credit note, the :guilabel:`Final Invoice` and the
:guilabel:`Down Payment Invoices` (see :doc:`proforma`).

.. note::
   The lock toggle above the invoice lines (:guilabel:`Lock Line Data` setting) prevents the label,
   unit price and discount of the lines from being recomputed when the product or unit changes. It is
   enabled automatically on corrective invoices and on bills imported from NAV.

Advance and final invoices
--------------------------

When the final invoice of a sales order is created with :guilabel:`Create Invoice` --> *Regular
invoice*, the option :guilabel:`Limit the down payment deduction to the amount to invoice` limits the
deducted advance to the value of the products with the same taxes being invoiced; the rest of the
advance remains on the order and is deducted from a later invoice. The option is available with the
:guilabel:`Adjust Down Payment Deductions` setting of the *Sales* app (:guilabel:`Order Details`
section), which is ticked by default for Hungarian companies.

.. _localizations/hungary/invoice-format:

Paper-based and electronic invoices
===================================

The :guilabel:`Invoice Format` field (:guilabel:`Other Info` tab) is :guilabel:`Paper-based` or
:guilabel:`Electronic`. It defaults to *Electronic* for customers with an :guilabel:`Electronic
Invoice Aggreement`, otherwise to the format of the journal. Electronic invoices are titled
*E-Invoice* (*E-Credit Note*, …), are reported to NAV as electronic, and are digitally signed when
printed; the sentence *The invoice is valid without signature and stamp!* is printed on paper-based
invoices only.

.. note::
   Electronic invoices require the :guilabel:`Electronic Signature` setting (:menuselection:`Settings
   --> General Settings --> Integrations`); without it, the message *The E-sign module is required to
   issue an electronic invoice.* is shown. Selecting :guilabel:`Electronic` on an invoice also records the electronic invoice agreement on the
   customer.

Other invoice features
======================

Several of these features are general options of the :guilabel:`Invoice Details` section of
:menuselection:`Accounting --> Configuration --> Settings` that are switched on together with the
Hungarian invoicing.

- :guilabel:`Payment Dates` tab: the installments of the invoice (due date, label, amount). They can
  be edited on the draft; on a posted invoice, accountants can move a due date with the
  :guilabel:`Change Payment Date` button.
- :guilabel:`Custom Fields` (:guilabel:`Other Info` tab): up to three name–value pairs that are
  printed in the information row of the invoice.
- :guilabel:`Last Seller`: keeps the name of the salesperson even if the user is later removed.
- :guilabel:`Address for sending an Invoice`: filled in with the *follow-up* address of the
  customer, when :guilabel:`Customer Addresses` is enabled.
- :guilabel:`Delete all lines`: removes every line of a draft invoice.
- **Vendor bills**: the link icon on a draft bill line of a goods product opens the :guilabel:`Change
  Purchase Order Line Account` dialog, where the line can be linked to a purchase order line of the
  vendor, or unlinked with :guilabel:`Clear purchase order line` (:guilabel:`Link Bill Lines to Orders`
  in the settings of the *Purchase* app).
- **Lists**: the :guilabel:`Fulfillment Date` column and, when several currencies are used, amounts in
  the document currency and in the company currency, and grouping by :guilabel:`Currency`
  (:guilabel:`Both Currencies in Lists` setting).
- **Sales orders**: :guilabel:`Delivery Deadline` (free text printed on the quotation; setting of the
  *Sales* app) and :guilabel:`Bank Account` (the company account printed on the pro-forma and the
  invoice). The sales description of a product is kept in a separate :guilabel:`Description` column of
  the order lines and printed below the product name. The
  quotation shows net, VAT and gross amounts per line, and the name of the payment terms in its
  header whenever payment terms are set.
- **Numbering**: invoice numbers of the hash-secured customer invoice journal cannot be resequenced.

The printed invoice contains the data required by the VAT Act: the tax numbers of both parties (the
group VAT number if applicable), the payment method, the invoice, fulfillment and due dates, the
VTSZ/KN/SZJ/TESZOR code of the items, net amount, VAT rate, VAT amount and gross amount per line,
totals per VAT rate (also in HUF for foreign-currency invoices), and the declaration that the
invoicing software complies with Decree 23/2014 (VI. 30.) NGM.

.. _localizations/hungary/foreign-vat:

Invoicing under a foreign VAT registration
==========================================

A company that is registered for VAT in another country (for example, because of a local warehouse)
issues those invoices under its foreign tax number. They belong to the tax jurisdiction of the other
country: they are **not reported to NAV** and must be numbered separately from the Hungarian
invoices.

#. Create a :doc:`fiscal position <../../accounting/taxes/fiscal_positions>` for the country with
   the :guilabel:`Foreign Tax ID` of the company and the taxes of that country.
#. Create a dedicated sales journal. In its :guilabel:`Journal Entries` tab, tick
   :guilabel:`Foreign VAT Journal` and select the fiscal position in :guilabel:`Allowed Foreign VAT
   Fiscal Positions`.
#. Create the invoice in this journal. Only the allowed fiscal positions can be selected (a single
   allowed position is set automatically). An invoice created with a foreign VAT fiscal position is
   placed in the matching journal automatically.

On regular journals, fiscal positions with a foreign tax ID cannot be selected; if the customer would
normally get one, a warning suggests switching to the foreign VAT journal. The foreign VAT setting of
a journal cannot be removed once the journal contains such invoices.

.. screenshot:: finance-fl-hungary-foreign-vat-journal
   :menu: Accounting ‣ Configuration ‣ Journals ‣ (sales journal) ‣ Journal Entries tab
   :shows: Sales journal form with the "Foreign VAT" section: "Foreign VAT Journal" ticked and one fiscal position tag in "Allowed Foreign VAT Fiscal Positions"; the "Invoice Format" section below.
   :highlight: The "Foreign VAT" section (red frame).
   :data: Journal "Customer Invoices SK" (code KISK); fiscal position "Slovakia (SK VAT)".
   :notes: English UI, light theme, 1440px width, crop to the tab. Normal (non-developer) mode.
