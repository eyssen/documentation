=======================================
Pro-forma invoices and advance invoices
=======================================

A pro-forma invoice (*díjbekérő*) is a request for payment. It is not an accounting document: it has
no journal entry, it is not reported to NAV and no VAT becomes due on it. When the customer pays, an
**advance invoice** (*előlegszámla*) is issued for the received amount; the advance is then deducted
on the final invoice of the sales order.

eYssen provides a separate document for pro-forma invoices with its own numbering
(`D/<year>/00001`, restarting every year) and creates the advance invoice and the payment in one step.
Tick :guilabel:`Pro Forma Invoices` in the :guilabel:`Customer Invoices` section of
:menuselection:`Accounting --> Configuration --> Settings` to switch the feature on.

.. note::
   For Hungarian companies, this document replaces the :guilabel:`Pro-Forma Invoice` option of the
   Sales app, which is hidden from the settings.

Configuration
=============

Payment terms
-------------

Pro-forma invoices can be created from sales orders whose payment terms allow it. Open
:menuselection:`Accounting --> Configuration --> Payment Terms`, select a payment term and tick
:guilabel:`Enable Pro Forma`. When the feature is switched on together with the Hungarian invoicing, the
option is enabled on all payment terms whose :ref:`NAV payment method
<localizations/hungary/payment-terms>` is a bank transfer.

Settings
--------

In :menuselection:`Accounting --> Configuration --> Settings`, section :guilabel:`Pro Forma
Invoices`:

- :guilabel:`Pro Formas from Orders` (enabled by default): pro-forma invoices can be created from
  confirmed sales orders. Disable it to create them only manually.
- :guilabel:`Pro Formas from Quotations` (disabled by default): pro-forma invoices can also be created
  :ref:`before the order is confirmed <localizations/hungary/proforma-quotation>`.
- :guilabel:`Prefill down payment invoice email` (enabled by default): the payment dialog is
  opened with the invoice e-mail template pre-selected, so the paid advance invoice is e-mailed to
  the customer automatically. Disable it to decide case by case.
- :guilabel:`Copy quotation note`: copy the terms and conditions of the sales order to
  the pro-forma invoice.
- :guilabel:`List order lines on the pro forma`: default value of the :guilabel:`Add Lines` option
  when a pro-forma invoice is created.

.. note::
   The :guilabel:`Proforma prefix` setting has no effect; the prefix of the numbers is always `D`.

.. _localizations/hungary/proforma-account:

Account of the advance
----------------------

The lines of the advance have no product, so their account is taken from the products of the sales
order. To book advances on a separate account, open the product category in
:menuselection:`Accounting --> Configuration --> Product Categories` and set the
:guilabel:`Downpayment Account`. A category without this account uses the account of its parent
category.

- Only the goods and services of the order are taken into account. A delivery line does not change
  the account.
- Each line of the advance uses the account of the products that have the same taxes. If these have no
  account, all products of the order are taken into account.
- If the products lead to different down payment accounts, the account with the largest untaxed
  amount is used.
- If no category has a :guilabel:`Downpayment Account`, the income account of the products is used.
- The account mapping of the fiscal position of the order is applied to the selected account.

Create a pro-forma invoice
==========================

From a sales order
------------------

The :guilabel:`Create Proforma` button is displayed on a confirmed sales order, or also on a quotation
if :guilabel:`Pro Formas from Quotations` is enabled, when
:guilabel:`Pro Formas from Orders` is enabled, the payment terms have :guilabel:`Enable Pro Forma` ticked
and the order still has quantities to invoice. Only users with invoicing rights see it. Click it and
fill in the dialog:

- :guilabel:`Amount Type`: :guilabel:`Percentage` (of the order total) or :guilabel:`Amount` (fixed
  amount, the default);
- :guilabel:`Value`: defaults to the part of the gross order total not yet covered by other
  pro-forma invoices of the order (as an amount, or as a percentage of the order total); the
  pro-forma invoices of the order together cannot exceed the order total. Online payments and
  other invoices of the order are taken off;
- :guilabel:`Due Date (days)` (2 by default): the due date is today plus this number of days;
- :guilabel:`Add Lines`: lists the products of the order as notes under the
  advance line; the notes are copied to the advance invoice as well.

Click :guilabel:`Create`. A draft pro-forma invoice opens with the customer, currency, payment
terms, customer reference and bank account of the order. The requested gross amount is divided among
*Down payment* lines (translated to the language of the customer), one for each combination of taxes
on the order, so an order with 27% and 5% VAT gets two lines. Fixed taxes, which are charged by
quantity, are not added to an advance. :ref:`Cash rounding <localizations/hungary/payment-terms>` is applied automatically if
:guilabel:`Automatic Cash Rounding` is enabled in the settings.

The :guilabel:`Delivery Address` of the pro-forma invoice is the customer's
default delivery address. The printed pro-forma invoice shows the customer
address only.

.. screenshot:: finance-fl-hungary-proforma-wizard
   :menu: Sales ‣ Orders ‣ Orders ‣ (sales order) ‣ Create Proforma
   :shows: The "Create Pro Forma" dialog with "Amount Type" set to "Percentage", "Value" 50, "Due Date (days)" 2, the "Add Lines" checkbox, and the "Create" and "Cancel" buttons.
   :highlight: The amount type and value fields (red frame).
   :data: Sales order "S00042" for "Minta Kft.", total 254,000 HUF, payment terms "Advance payment".
   :module: account_proforma
   :notes: English UI, light theme, 1440px width, crop to the dialog.

An order can have several pro-forma invoices, but together they cannot exceed the gross total of the
order, rounded with the :ref:`cash rounding <localizations/hungary/cash-rounded-collection>` of its
payment term. Every pro-forma invoice that is not cancelled counts with its original gross amount, also
after it has been paid; a cancelled pro-forma invoice frees its amount. When the order total is
already reached, :guilabel:`Create Proforma` is refused with the message *Proformas on ... already
reach the order total (...)*: increase the order or revoke a pro-forma invoice first. A pro-forma
invoice of the order that would exceed the order total (also when its lines are changed later) is
refused with the remaining amount. The check is made only when a change can alter the amount (lines,
currency, cash rounding, date, order or status), and the pro-forma invoices of a cancelled sales
order are not checked. The :guilabel:`Pro Formas` smart button of the sales order opens
the related pro-forma invoices.

If the order total later becomes smaller than its pro-forma invoices, a warning on the order and in
the payment dialog asks you to revoke the unpaid pro-forma invoice and to create a new one.

.. _localizations/hungary/proforma-quotation:

From a quotation
----------------

If customers pay before they get an order confirmation, enable :guilabel:`Pro Formas from Quotations`
in the settings. :guilabel:`Create Proforma` is then displayed on quotations too. The cart of a web
shop customer is an exception: send the quotation first.

Paying the pro-forma invoice creates the advance invoice, but **does not confirm the order**. Confirm
it yourself, or let the customer sign the quotation in the portal: the order is confirmed when it is
signed and the required amount has arrived, whether online or by bank transfer.

Until then the money received is protected:

- the customer, the company and the currency of the quotation cannot be changed while it has a
  pro-forma invoice that is not revoked, or an advance invoice that is not credited;
- a quotation with a pro-forma invoice cannot be deleted until that is revoked;
- another :ref:`version <sales/order-versions>` of the quotation cannot be confirmed while one of them
  has an advance invoice.

When an order is cancelled, its unpaid pro-forma invoices are revoked. If it has an advance invoice,
the salesperson gets an activity to credit it and to return the money.

Manually
--------

Go to :menuselection:`Accounting --> Customers --> Pro Forma Invoices` and click :guilabel:`New` to
create a pro-forma invoice that is not linked to a sales order. Fill in the customer, the payment
terms or due date, the :guilabel:`Bank Account` (of the company, mandatory) and the :guilabel:`Pro
Forma Lines`.

Confirm and send
================

#. Click :guilabel:`Confirm`. The pro-forma invoice gets its number and the status *Posted*; no
   journal entry is created.
#. Click :guilabel:`Send & Print` to e-mail the PDF to the customer with the *Send Pro Forma*
   template, or to download it. :guilabel:`Preview` shows the document as the customer sees it in
   the portal.

:guilabel:`Send & Print` stays available after the first sending, for example to e-mail the
pro-forma invoice again or to another recipient. The PDF created at the first sending is reused.

The list opens with the :guilabel:`Not Paid` filter. The :guilabel:`Payment Status` of a pro-forma
invoice is :guilabel:`Not Paid`, :guilabel:`Partially Paid`, :guilabel:`In Payment`,
:guilabel:`Paid` or :guilabel:`Reversed`. It follows the payments and the credit notes of its advance
invoices.

A draft or confirmed pro-forma invoice without advance invoice, or whose advance invoices were all
credited in full, can be withdrawn with :guilabel:`Cancel`; it is then marked with a red :guilabel:`Revoked` ribbon. It cannot be reset to
draft.

.. screenshot:: finance-fl-hungary-proforma-form
   :menu: Accounting ‣ Customers ‣ Pro Forma Invoices ‣ (posted pro-forma invoice)
   :shows: Posted pro-forma invoice "D/2026/00003" with the buttons "Send & Print", "Register Payment", "Preview" and "Cancel", the sales order smart button, the "Pro Forma Lines" tab with the "Down payment" line and the list of ordered items as notes, and the totals.
   :highlight: The "Register Payment" button (red frame).
   :data: Customer "Minta Kft.", amount 127,000 HUF, due in 2 days, origin "S00042".
   :module: account_proforma
   :notes: English UI, light theme, 1440px width, crop to the form sheet.

Register the payment and issue the advance invoice
==================================================

When the money arrives, open the pro-forma invoice and click :guilabel:`Register Payment`. In the
dialog:

- enter the :guilabel:`Amount Received`. It is pre-filled with the amount that is still open. If the
  customer paid only a part of it, enter that part: the pro-forma invoice stays open for the rest and
  can be paid in several installments;
- check how the amount is divided among the lines. You can change the :guilabel:`Gross Amount` of a
  line; :guilabel:`Amount Received` then follows the sum of the lines;
- select the :guilabel:`Bank Journal` (bank or cash journal of the payment) and the
  :guilabel:`Invoice Journal` (sales journal of the advance invoice);
- set the :guilabel:`Fulfillment Date`: the day the payment was received;
- check the :guilabel:`Payment Terms` of the advance invoice and the :guilabel:`Payment Method` of
  the payment;
- choose the :guilabel:`Email Template`, and leave :guilabel:`Send Invoice` on to send the advance
  invoice to the customer.

Click :guilabel:`Register Payment`. In a single step, eYssen

#. creates the advance invoice with today's invoice date and the given fulfillment and accounting
   date, with lines named after the pro-forma lines and the pro-forma number. Its total is exactly
   the received amount. The
   :guilabel:`Customer Reference` of the pro-forma invoice (taken from the sales order) becomes the
   reference printed on the advance invoice; if it is empty, the :guilabel:`Reference` of the
   pro-forma invoice is used;
#. links the advance to the sales order, so that it is deducted on the final invoice;
#. confirms the invoice, which is :doc:`reported to NAV <nav_online_invoice>`;
#. registers the payment and reconciles it with the invoice;
#. e-mails the paid advance invoice to the customer, if :guilabel:`Send Invoice` was on.

A payment cannot be registered when the sales order is cancelled.

When the pro-forma invoice comes from a sales order, the advance invoice takes
the :guilabel:`Delivery Address` selected on that order. A delivery address
changed later on the pro-forma invoice stays on the pro-forma invoice. The
fiscal position of the advance invoice remains the fiscal position of the
pro-forma invoice. A pro-forma invoice created without a sales order uses the
customer's default delivery address on the advance invoice as well.

The advance invoices are listed in the :guilabel:`Down Payment Invoices` tab of the pro-forma
invoice, and the pro-forma invoice is shown in the :guilabel:`Pro Forma` field of the
:guilabel:`Related Invoices` tab of the advance invoice.

.. screenshot:: finance-fl-hungary-proforma-payment
   :menu: Accounting ‣ Customers ‣ Pro Forma Invoices ‣ (posted pro-forma invoice) ‣ Register Payment
   :shows: The payment dialog with the amount received, the pro-forma line with its taxes and its editable gross amount, the bank journal, the invoice journal, the fulfillment date, the payment terms, the payment method, the e-mail template and the "Register Payment" button.
   :highlight: The amount received and the fulfillment date (red frames).
   :data: Pro-forma invoice "D/2026/00003", 127,000 HUF; bank journal "Bank"; invoice journal "Customer Invoices".
   :module: account_proforma
   :notes: English UI, light theme, 1440px width, crop to the dialog.

.. _localizations/hungary/proforma-bank:

Pay a pro-forma invoice from the bank transaction
-------------------------------------------------

If the bank transactions are imported or synchronized, the payment does not have to be registered
separately. In the :ref:`bank reconciliation view <accounting/reconciliation/access>`, select the
incoming transaction. When its text contains the number of a pro-forma invoice or of its sales order,
the pro-forma invoice is listed above the resulting entry with its open amount. If it cannot be paid,
the reason is displayed next to it.

#. Click :guilabel:`Pay Pro Forma`. The pro-forma invoices found are already in the list. Add others
   by number, customer or amount: one transfer can pay several of them.
#. Check the :guilabel:`Amount` of each pro-forma invoice. It can be less than the open amount.
#. If more money arrived, choose under :guilabel:`Remaining Money`:

   - :guilabel:`Keep it as an open credit of the customer`: the rest stays on the customer's account
     and can be used for a later invoice;
   - :guilabel:`Match the rest by hand`: the transaction stays open. Add what the rest pays, then click
     :guilabel:`Validate`. In this case the invoices are not e-mailed.

#. Click :guilabel:`Create Invoice and Book`.

eYssen creates and confirms an advance invoice for the amount received, dated on the day of the bank
credit, and matches it with the transaction. No separate payment is created. If an
:guilabel:`Email Template` is selected and :guilabel:`Send Invoice` is on, the customer receives the
paid invoice.

.. screenshot:: finance-fl-hungary-proforma-bank
   :menu: Accounting ‣ Dashboard ‣ (bank journal) ‣ (an incoming transaction) ‣ Pay Pro Forma
   :shows: The "Pay Pro Forma" window with the bank line, its date and the amount received, the invoice journal and the e-mail template, the list with the recognized pro-forma invoice, its customer, order, total, open amount and amount, and the "Create Invoice and Book" button.
   :highlight: The line of the pro-forma invoice and the "Create Invoice and Book" button (red frames).
   :data: Incoming transfer with the number of the pro-forma invoice in its text, for exactly its amount.
   :module: account_proforma
   :notes: English UI, light theme, 1440px width, crop to the dialog.

.. note::
   - If a part of the order was already invoiced in another way, at most the amount that is left to
     invoice can be paid. The list names the invoices that limit it. :guilabel:`Register Payment` on
     the pro-forma invoice does not have this limit.
   - A pro-forma invoice in another currency than the transaction has to be paid with
     :guilabel:`Register Payment`.
   - The button needs the access rights of an accountant.

Final invoice
=============

Invoice the sales order as usual with :guilabel:`Create Invoice` once the goods are delivered or the
service is performed. The advance invoices are deducted automatically, with the same lines and taxes
that were invoiced in advance; see :ref:`advance and final
invoices <localizations/hungary/corrective>` for the option limiting the deduction.

The final invoice takes the :guilabel:`Delivery Address` of the sales order. When the payment term
has a :ref:`cash rounding <localizations/hungary/cash-rounded-collection>`, the rounding line of the
final invoice is set so that an order paid in full in advance closes at zero.

Reports and customer portal
===========================

Two PDF reports are available in the :guilabel:`Print` menu: :guilabel:`Proformas` and
:guilabel:`Proformas without Payment`. The document is titled *Pro Forma Invoice* (*Draft* or
*Cancelled Pro Forma Invoice*) and shows the Hungarian tax number, the group tax number, the EU VAT
number and the company registry number of the customer, the dates, the payment method, the bank
account and payment reference, the lines with net, VAT and gross amounts, and the exchange rate for
foreign-currency documents.

Customers receive a secure link to the pro-forma invoice in the e-mail and can view it, print it and
download it as a PDF in the portal. Online payment of pro-forma invoices is not available.
