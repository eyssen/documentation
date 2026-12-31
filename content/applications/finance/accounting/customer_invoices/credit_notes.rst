========================
Credit notes and refunds
========================

A credit/debit note, or credit/debit memo, is a document sent to a customer to inform them that they
have been *credited/debited* a certain amount.

Several use cases can lead to a credit note, such as:

 - a mistake in the invoice
 - a return of the goods, or a rejection of the services
 - the goods delivered are damaged

Debit notes are less common but are most frequently used to track debts owed by customers or to
vendors because of modifications to confirmed customer invoices or vendor bills.

.. note::
   Issuing a credit/debit note is the only legal method for canceling, refunding, or modifying a
   validated invoice. Make sure to **register the payment** afterward if money is being refunded to
   the customer and/or validate the
   :doc:`return </applications/sales/sales/products_prices/returns>` if a storable product is being
   returned.

.. _accounting/credit_notes/issue-credit-note:

Issue a customer credit note
============================

In most cases, credit notes are created directly from the corresponding invoices. To do so,
go to :menuselection:`Accounting --> Customers --> Invoices`, open the relevant :guilabel:`Invoice`,
and click :guilabel:`Credit Note`.

In the :guilabel:`Credit Note` window, fill in the :guilabel:`Reason displayed on Credit Note` and
update the :guilabel:`Journal` and :guilabel:`Reversal date` if needed.
There are two options:

- Click :guilabel:`Reverse` to open a draft credit note prefilled with the exact details from the
  original invoice. Update the :guilabel:`Product` and :guilabel:`Quantity` and click
  :guilabel:`Confirm`. This option allows for a partial refund or modifications to the credit note.
- Click :guilabel:`Reverse and Create Invoice` to create a credit note, validate it automatically,
  reconcile it with the related invoice, and open a new draft invoice prefilled with the exact
  details from the original invoice.

To create a credit note from scratch, go to :menuselection:`Accounting --> Customers --> Credit
Notes`, and click :guilabel:`New`. Filling out a credit note follows the same process as completing
an :ref:`invoice <accounting/invoice/creation>`.

.. note::
   A credit note sequence starts with `R` and is followed by the related document number (e.g.,
   RINV/2025/0004 is associated with the invoice INV/2025/0004).

.. _accounting/credit_notes/options:

Credit note options
-------------------

The following options are available under :menuselection:`Accounting --> Configuration -->
Settings`:

- :guilabel:`Credit Notes Keep the Dates and Terms`, in the :guilabel:`Invoice Details` section: the
  credit note gets the accounting date, delivery date, and payment terms of the invoice. The
  :guilabel:`Payment Term` can be changed in the :guilabel:`Credit Note` window. With this option,
  the :guilabel:`Reverse and Create Invoice` button is not available for invoices and bills.
- :guilabel:`Post Credit Notes Automatically`, in the :guilabel:`Invoice Details` section: a
  customer credit note created from an invoice is posted immediately.
- :guilabel:`Credit Notes Linked to Invoices`, in the :guilabel:`Customer Invoices` section:
  invoices and bills have a :guilabel:`Refunds` tab that lists their credit notes, and credit notes
  show the original invoice in the :guilabel:`Invoice reference` field.

.. _accounting/credit_notes/corrective-invoices:

Corrective invoices
===================

A corrective invoice corrects single lines or the whole amount of a posted customer invoice with a
new document for the difference. To use corrective invoices, go to :menuselection:`Accounting -->
Configuration --> Settings`, enable :guilabel:`Corrective Invoices` in the :guilabel:`Invoice
Details` section, and :guilabel:`Save`. The option is set per company.

To correct an invoice:

#. Open the posted invoice and click :guilabel:`Corrective Invoice`. A draft opens that lists every
   line of the original invoice with a **negative** quantity in the :guilabel:`Corrected lines`
   section, each followed by a note with the original data of the line.
#. On each corrected line, enter the quantity by which the original line changes. For example, if
   the original line is 10 pieces, `5` means that 15 pieces were sold, and `-5` means that 5 pieces
   were sold. Only the quantity counts: the product, unit of measure, unit price, discount, and
   taxes of these lines are read-only.
#. Delete the lines that are not corrected.
#. To change the price or another detail of a line, leave its full negative quantity, and add the
   correct line in the :guilabel:`New lines` section.
#. Click :guilabel:`Confirm`. If the total is negative, the document becomes a :guilabel:`Corrective
   Credit Note`.

To correct an invoice that is at least partly paid to zero, click :guilabel:`Corrective Invoice to
Zero`. The draft contains what is left of every line. Unlike a credit note created with
:guilabel:`Reverse and Create Invoice`, it does not touch the payments of the original invoice or
their reconciliation.

The :guilabel:`Corrective Invoices` tab of the original invoice lists its corrections. On the
correction, the tab shows the :guilabel:`Original Invoice` and the :guilabel:`Correction Serial
Number`, which counts the corrections and credit notes of the invoice in the order they are posted.
The number of the original invoice is printed on the correction.

.. note::
   - A second correction starts from what is left after the earlier corrections and credit notes.
     Lines with nothing left are not listed.
   - A correction that takes more from a line than what is left of it cannot be posted. Delete the
     draft and create it again.
   - When corrective invoices are enabled, a corrected or a corrective invoice cannot be reversed
     with the :guilabel:`Credit Note` button, and credit notes cannot be reversed.
   - Corrective invoices can only be created from customer invoices, not from vendor bills.

.. screenshot:: accounting-corrective-invoice-draft
   :menu: Accounting ‣ Customers ‣ Invoices ‣ (open a posted invoice) ‣ Corrective Invoice
   :shows: Draft corrective invoice: the title "Corrective Invoice", the red box that explains the quantities above the lines, the "Corrected lines" section with a line of negative quantity and the note with the original data, and the "New lines" section with one added line.
   :highlight: The quantity of the corrected line and the "New lines" section (red frames).
   :data: Posted invoice with one product line of 10 units; the "Corrective Invoices" option is enabled.
   :module: account
   :notes: English UI, light theme, 1440px width.

.. seealso::
   :doc:`../../fiscal_localizations/hungary/invoicing`

.. _accounting/credit_notes/issue-debit-note:

Issue a customer debit note
===========================

To create a debit note, go to :menuselection:`Accounting --> Customers --> Invoices` and follow
these steps:

#. Select the desired invoice(s), click :icon:`fa-cog` :guilabel:`Actions` and select
   :guilabel:`Create Debit Note`.
#. In the :guilabel:`Create Debit Note` window, fill in the :guilabel:`Reason` and update the
   :guilabel:`Use Specific Journal` and :guilabel:`Debit Note Date` fields if needed.
#. Enable the :guilabel:`Copy Lines` option to copy the invoice lines and click :guilabel:`Create
   Debit Note`.
#. In the debit note, update the :guilabel:`Product` and :guilabel:`Quantity` and click
   :guilabel:`Confirm`.

.. note::
   Debit notes require the *Debit Notes* module.

.. tip::
   To create a debit note from the invoice form view, click the :icon:`fa-cog` :guilabel:`(gear)`
   icon and select :guilabel:`Debit Note`.

.. _accounting/credit_notes/record-vendor-refund:

Record a vendor refund
======================

Vendor refunds or vendor credit notes are recorded the same way as :ref:`credit notes
<accounting/credit_notes/issue-credit-note>`:

To record a vendor refund or a vendor credit note directly from the corresponding vendor bill, go to
:menuselection:`Accounting --> Vendors --> Bills`, open the relevant vendor bill, and click
:guilabel:`Credit Note`.

To record it from scratch, go to :menuselection:`Accounting --> Vendors --> Refunds`, and click on
:guilabel:`New`.

.. _accounting/credit_notes/record-debit-note:

Record a vendor debit note
==========================

Debit notes from vendors are recorded the same way :ref:`debit notes are issued to customers
<accounting/credit_notes/issue-debit-note>`.

To record a debit note, go to :menuselection:`Accounting --> Vendors --> Bills` and select the
desired bill(s). Click :icon:`fa-cog` :guilabel:`Actions` and select :guilabel:`Create Debit Note`.

.. tip::
   To create a debit note from the vendor bill form view, click the :icon:`fa-cog`
   :guilabel:`(gear)` icon and select :guilabel:`Debit Note`.

.. _accounting/credit_notes/credit-notes-journal-entries:

Journal entries
===============

Creating a credit/debit note from an invoice/bill generates a **reverse entry** that cancels out the
journal items from the original invoice.

If :guilabel:`Storno accounting` is enabled in the :guilabel:`Storno Accounting` section of
:menuselection:`Accounting --> Configuration --> Settings`, the entry of a credit note is not
reversed: the amounts stay on the side of the original entry with a negative sign.

.. example::
   The journal entry of an invoice:

   .. screenshot:: accounting-credit-notes-invoice-entry
      :menu: Accounting ‣ Customers ‣ Invoices ‣ (open the invoice) ‣ Journal Items tab
      :shows: Journal items of the original invoice: receivable debit, income and tax credits.
      :highlight: The debit and credit columns (red frame).
      :data: Invoice of 1,000 + 27%.
      :module: account
      :notes: English UI, light theme, 1440px width.

   The credit note's journal entry generated to reverse the original invoice above:

   .. screenshot:: accounting-credit-notes-credit-note-entry
      :menu: Accounting ‣ Customers ‣ Credit Notes ‣ (open the credit note) ‣ Journal Items tab
      :shows: Journal items of the credit note reversing the invoice: receivable credit, income and tax debits.
      :highlight: The debit and credit columns (red frame).
      :data: Credit note of the invoice above.
      :module: account
      :notes: English UI, light theme, 1440px width.

.. _accounting/credit_notes/signed-amounts:

Signed amounts in exports
=========================

To add signed amount fields to the invoice lines, go to :menuselection:`Accounting --> Configuration
--> Settings`, enable :guilabel:`Signed Amounts` in the :guilabel:`Document Line Tools` section, and
:guilabel:`Save`. The fields are also filled in for existing invoices. They are negative for credit
notes and refunds: :guilabel:`Quantity (signed)`, :guilabel:`Subtotal
(signed)`, :guilabel:`VAT total (signed)`, and :guilabel:`Total (signed)`. Use these fields when
exporting invoice lines (e.g., from :menuselection:`Accounting --> Accounting --> Journal Items`) to
distinguish credit note lines from invoice lines and to get correct totals in mixed exports.
