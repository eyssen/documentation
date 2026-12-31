===================================
Payment terms and installment plans
===================================

**Payment terms** specify all the conditions of a sale's payment to help ensure customers pay their
invoices correctly and on time.

Payment terms are generally defined on documents such as sales orders, customer invoices, and
vendor bills. Payment terms cover:

- The due date(s)
- Early payment discounts
- Any other conditions on the payment

An **installment plan** allows the customers to pay an invoice in parts, with the amounts and
payment dates defined beforehand by the seller.

.. example::
   Immediate Payment
     The full payment is due on the day of the invoice's issuance.
   15 Days (or Net 15)
     The full payment is due 15 days after the invoice date.
   21 MFI
     The full payment is due by the 21st of the month following the invoice date.
   30% Advance End of Following Month
     30% is due on the day of the invoice's issuance. The remaining balance is due at the end of the
     following month.
   2% 10, Net 30 EOM
     A 2% :doc:`cash discount <cash_discounts>` if the payment is received within ten days.
     Otherwise, the full payment is due at the end of the month following the invoice date.

.. note::
   - Payment terms are not to be confused with :doc:`down payment invoices
     </applications/sales/sales/invoicing/down_payment>`. If, for a specific order, you issue
     multiple invoices to your customer, that is neither a payment term nor an installment plan but
     an invoicing policy.
   - This page is about the *payment terms* feature, not :doc:`terms & conditions
     <terms_conditions>`, which can be used to declare contractual obligations regarding content
     use, return policies, and other policies surrounding the sale of goods and services.

.. seealso::
   - :doc:`cash_discounts`

.. _accounting/payment-terms/configuration:

Configuration
=============

To create new payment terms, follow these steps:

#. Go to :menuselection:`Accounting --> Configuration --> Invoicing --> Payment Terms` and click on
   :guilabel:`New`.
#. Enter a name in the :guilabel:`Payment Terms` field. This field is the name displayed both
   internally and on sales orders.
#. Tick the :guilabel:`Early Discount` checkbox and fill out the discount percentage, discount days,
   and :ref:`tax reduction <cash-discounts/tax-reductions>` fields to add a :doc:`cash discount
   <cash_discounts>`, if desired.
#. In the :guilabel:`Due Terms` section, add a set of rules (terms) to define what needs to be paid
   and by which due date(s). Defining terms automatically calculates the payments' due date(s). This
   is particularly helpful for managing **installment plans** (:dfn:`payment terms with multiple
   terms`).

   To add a term, click on :guilabel:`Add a line`, define the value and type (percentage or fixed
   amount) in the :guilabel:`Due` fields, then fill out the :guilabel:`After` fields to determine
   the due date: a number of days and the delay type (:guilabel:`Days after invoice date`,
   :guilabel:`Days after end of month`, :guilabel:`Days after end of next month`, or :guilabel:`Days
   end of month on the`).

   .. tip::
      The :guilabel:`Days end of month on the` option allows you to add a :ref:`buffer period
      <accounting/payment-terms/buffer>` so that an invoice registered at the end of the month isn't
      due at the beginning of the month that immediately follows.

#. Enter the text to be displayed on the document (sales order, invoice, etc.) in the text box of
   the :guilabel:`Preview` section.
#. Tick the :guilabel:`Show installment dates` checkbox to display a breakdown of each payment and
   its due date on the invoice report, if desired.

.. tip::
   To instead specify a number of days *before the end of the month*, use a negative value in the
   :guilabel:`After` field.

To test that your payment terms are configured correctly, enter an amount and a date in the example
of the :guilabel:`Preview` section to generate the payments that would be due and their due dates
using these payment terms.

.. important::
   Terms are computed in the order of their due dates.

.. example::
   In the following example, 30% is due on the day of issuance, and the remaining 70% is due at the
   end of the following month.

   .. screenshot:: accounting-payment-terms-configuration
      :menu: Accounting ‣ Configuration ‣ Invoicing ‣ Payment Terms ‣ New
      :shows: Payment term form "30% Advance End of Following Month": Due Terms with two lines (30% after 0 "Days after invoice date"; 70% after 0 "Days after end of next month"), and the Preview section with the text and the example installments.
      :highlight: The "Due Terms" lines (red frame).
      :data: Example amount 1,000.
      :module: account
      :notes: English UI, light theme, 1440px width.

.. _accounting/payment-terms/buffer:

End of the month buffer
-----------------------

The :guilabel:`Days end of month on the` option allows users to add a buffer period so that an
invoice registered at the end of the month isn't due at the beginning of the month that immediately
follows.

When using this option, eYssen calculates the due date by taking the invoice date, adding the
integer in the :guilabel:`After` field, going to the end of the resulting month, and then adding the
integer from the :guilabel:`Days on the next month` field.

.. example::
   For example, take two invoices, one dated 5 March and the other dated 28 March. Both use the same
   payment terms with a single :guilabel:`Due Terms` line for 100% of the due amount, due `5`
   :guilabel:`Days end of month on the` `1`.

   For the invoice dated 5 March, the due date is computed as **1 April** with the following
   calculations:

   - 5 March + 5 days = 10 March
   - 10 March + end of the month = 31 March
   - 31 March + on the 1 = 1 April

   For the invoice dated 28 March, the due date is computed as **1 May** with the following
   calculations:

   - 28 March + 5 days = 2 April
   - 2 April + end of the month = 30 April
   - 30 April + on the 1 = 1 May

.. _accounting/payment-terms/notes:

Notes on payment terms
----------------------

To print your own text for each installment, go to :menuselection:`Accounting --> Configuration -->
Settings`, enable :guilabel:`Notes on Payment Terms` in the :guilabel:`Invoice Details` section, and
:guilabel:`Save`. The option is set per company. The payment term form then has additional fields:

- The *Detailed description of payment terms* text box in the :guilabel:`Preview` section: a text
  printed on the invoices that use the payment term. `%(invoice)s` is replaced with the invoice
  number and `%(amount)s` with the total amount.
- On each line of the :guilabel:`Due Terms` section:

  - :guilabel:`Ignore in payment deadline`: the installment is not taken into account in the due
    date of the invoice, for example, for a warranty retention.
  - :guilabel:`Invoice Note`: the text printed on the invoice for the installment instead of the
    standard text. `%(count)s` is replaced with the number of the installment, `%(date)s` with its
    due date, and `%(amount)s` with its amount.
  - :guilabel:`Account Note`: the label of the journal item of the installment, if the payment term
    has several installments. `%(count)s` is replaced with the number of the installment.

.. note::
   The texts of the installments are printed if :guilabel:`Show installment dates` is ticked and the
   payment term has several installments.

.. seealso::
   With the :guilabel:`Payment Dates` option, the due dates of the installments can be changed on
   the invoice itself; see :ref:`accounting/invoice/options`.

.. _accounting/payment-terms/use:

Using payment terms
===================

Payment terms can be defined using the :guilabel:`Payment Terms` field on:

- **Contacts:** To automatically set default payment terms on a contact's new sales orders,
  invoices, and bills. This can be modified in the contact form, under the :guilabel:`Sales &
  Purchase` tab (:guilabel:`Payment Terms` fields of the :guilabel:`Sales` and
  :guilabel:`Purchase` sections).
- **Quotations/Sales Orders:** To set specific payment terms automatically on all invoices generated
  from a quotation or sales order.

Payment terms can be defined using the :guilabel:`Due Date` field, with the :guilabel:`Terms`
drop-down list on:

- **Customer invoices:** To set specific payment terms on an invoice.
- **Vendor bills:** To set specific payment terms on a bill.

.. tip::
   Setting payment terms on a vendor bill is mostly useful for managing vendor terms with multiple
   installments or cash discounts. Otherwise, manually setting the **due date** is enough. If
   payment terms are already defined, empty the field to select a date.

.. _accounting/payment-terms/journal-entries:

Journal entries
===============

Invoices with specific payment terms generate different *journal entries*, with one *journal item*
for every computed *due date*.

This makes for easier :doc:`follow-ups </applications/finance/accounting/payments/follow_up>` and
:doc:`reconciliation </applications/finance/accounting/bank/reconciliation>` since eYssen takes each
due date into account, rather than just the balance due date. It also helps to get an accurate
:ref:`aged receivable report <accounting/invoices/aging-report>`.

.. example::
   .. screenshot:: accounting-payment-terms-journal-entry
      :menu: Accounting ‣ Customers ‣ Invoices ‣ (open the posted invoice) ‣ Journal Items tab
      :shows: "Journal Items" tab with two "Account Receivable" lines (300 and 700) with different due dates, and the income line of 1,000.
      :highlight: The two receivable lines and their due dates (red frame).
      :data: Invoice of 1,000 with the "30% Advance End of Following Month" payment terms.
      :module: account
      :notes: English UI, light theme, 1440px width.

   In this example, an invoice of $1000 has been issued with the following payment terms: *30% is
   due on the day of issuance, and the remaining 70% is due at the end of the following month.*

   +----------------------+-------------+---------+---------+
   | Account              | Due date    | Debit   | Credit  |
   +======================+=============+=========+=========+
   | Account Receivable   | February 21 | 300     |         |
   +----------------------+-------------+---------+---------+
   | Account Receivable   | March 31    | 700     |         |
   +----------------------+-------------+---------+---------+
   | Product Sales        |             |         | 1000    |
   +----------------------+-------------+---------+---------+

   The $1000 debited to the account receivable is split into two distinct journal items. Both of
   them have their own due date.
