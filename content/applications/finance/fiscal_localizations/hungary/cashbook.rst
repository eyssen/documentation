====================
Cashbook integration
====================

`Cashbook <https://cashbook.hu>`_ is an external Hungarian online service that collects the invoices
of a business for bookkeeping and cash-flow follow-up. eYssen transfers the invoices, credit notes and
:doc:`pro-forma invoices <proforma>` of the company to Cashbook automatically, as structured data
together with the PDF, and re-sends an invoice with its payment data whenever a payment is reconciled
with it.

.. note::
   This integration is not related to the :doc:`cash register <../../accounting/bank/cash_register>`
   (*házipénztár*) feature.

Configuration
=============

In :menuselection:`Accounting --> Configuration --> Settings`, section :guilabel:`Hungarian
Invoicing`, tick :guilabel:`CashBook`. The option is displayed when the Hungarian invoicing is on, and
it also installs the pro forma invoices. Switching it off later deletes the submission statuses of the
documents, and what still waits is not sent.

Request an API key from Cashbook, then fill in the :guilabel:`Cashbook reporting` section of the same
page. Nothing is sent until the reporting is enabled and the key is entered.

- :guilabel:`Cashbook reporting`: enables the transfer for the company;
- :guilabel:`Mode`: :guilabel:`Test mode` (test system, the default) or :guilabel:`Live reporting`
  (production);
- :guilabel:`Do not send invoices to Cashbook. FOR TESTING ONLY!`: suspends the transfer, for testing;
- :guilabel:`Cashbook key`: the API key.

The same fields are available on the company form: the :guilabel:`Cashbook reporting` toggle and, when it
is on, the :guilabel:`CashBook reporting` tab.

.. screenshot:: finance-fl-hungary-cashbook-settings
   :menu: Accounting ‣ Configuration ‣ Settings
   :shows: Settings page scrolled to the "Cashbook reporting" section with "Cashbook reporting" ticked, "Mode", the testing switch and the "Login Details" block with the "Cashbook key" field.
   :highlight: The "Cashbook reporting" section (red frame).
   :data: Demo company "YourCompany HU"; mode "Test mode".
   :module: l10n_hu_cashbook
   :notes: English UI, light theme, 1440px width, crop to the section. Use a throw-away secret; the key must not be readable.

In a copied (neutralized) database the reporting is switched off and the mode is set to test.

If Cashbook refuses the key, a warning is displayed in :guilabel:`Login Details`. The documents stay in
the queue and are sent as soon as Cashbook accepts them.

To exclude a whole journal (for example, a journal of invoices issued in another system), open it in
:ref:`developer mode <developer-mode>` and tick :guilabel:`Do not send to Cashbook` in the
:guilabel:`Hungarian Invoicing` section.

Transfer and follow-up
======================

Posted customer invoices, vendor bills and credit notes, as well as confirmed pro-forma invoices,
are queued when they are confirmed, and a background job sends them about a minute later. An invoice is
queued again when a payment is reconciled with it. The PDF sent is the main attachment of the document,
or the printed invoice. A problem with the transfer never blocks the posting or the payment.

The :guilabel:`CashBook` tab of the invoice and of the pro-forma invoice shows the :guilabel:`Cashbook
Status`, which is also available as a column in the invoice, credit note, vendor bill and pro-forma
lists:

- :guilabel:`Submission in progress`: the document waits in the queue;
- :guilabel:`Submitted`: it was sent; the result is checked every 30 minutes;
- :guilabel:`Successfully processed`;
- :guilabel:`Could not be sent`: the document could not be prepared, or Cashbook could not be reached.
  After a connection failure the document is tried again after 5 and 15 minutes, then after 1, 4, 12 and
  24 hours, and gets this status when every attempt failed;
- :guilabel:`Sent, but there is no usable answer`: Cashbook may have received the document;
- an error reported by Cashbook, for example unreadable data, missing PDF, unknown tax number, or
  missing permission for vendor bills.

If a document is not sent, the reason is displayed in :guilabel:`Not sent to Cashbook because`.

The tab contains the following buttons:

- :guilabel:`Send to CashBook`: queues a document that was not sent yet;
- :guilabel:`Send to CashBook again`: sends the document once more, after a confirmation;
- :guilabel:`Check status`: asks Cashbook for the result.

In :ref:`developer mode <developer-mode>`, :guilabel:`Send to CashBook now` sends the document without
the queue.

.. important::
   A document without a usable answer is not sent again by itself, because it could be recorded twice.
   Look for it in Cashbook first, and click :guilabel:`Send to CashBook again` only if it is not there.

If a document was changed after it was sent, or a payment or a later version could not be sent, the
warning *CashBook has other data* is displayed above the document. Send the document again, or correct the
data in Cashbook and click :guilabel:`It Is Settled`.

Use the :guilabel:`CashBook: Needs Attention` filter of the invoice and pro-forma lists to find the
documents with an error or with such a warning.
