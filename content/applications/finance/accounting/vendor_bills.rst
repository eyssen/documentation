:show-content:

============
Vendor bills
============

Vendor bills can be registered either **manually** or **automatically** in eYssen. The
:ref:`Aged Payable report <accounting/vendor_bills/age-payable-report>` provides an overview of all
outstanding bills to help ensure timely payment of the correct amounts.

.. seealso::
   - :doc:`/applications/inventory_and_mrp/purchase/manage_deals/manage`
   - :doc:`../accounting/customer_invoices/credit_notes`

.. _accounting/vendor_bills/creation:

Bill creation
=============

.. _accounting/vendor_bills/creation-manual:

Manually
--------

To create a vendor bill manually, go to :menuselection:`Accounting --> Vendors --> Bills` and
click :guilabel:`New`.

.. tip::
   Alternatively, it is possible to create a vendor bill from the Accounting dashboard:

   - either click :guilabel:`New` on the :guilabel:`Vendor Bills` journal;
   - or click the :icon:`fa-ellipsis-v` :guilabel:`(vertical ellipsis)` icon of the
     :guilabel:`Vendor Bills` journal, then :guilabel:`Bill` under the :guilabel:`New` section.

.. _accounting/vendor_bills/automatic:

Automatically
-------------

Vendor bills can be automatically created by sending an email to the :guilabel:`Email Alias` of
the purchase journal, or by clicking :guilabel:`Upload` in the list of bills and selecting the
document.

.. note::
   - Once the bill is uploaded, the PDF document appears on the right side of the screen, making it
     easy to fill in the bill information.
   - If the uploaded file is a structured electronic invoice (e.g., UBL, Factur-X, or a PDF with an
     embedded XML), the bill is completed automatically from its content. Bills received via
     :ref:`Peppol <accounting/e-invoicing/receive-vendor-bills>` are also created automatically.
   - A bill can also be :ref:`created from a file in the Documents app <documents/vendor-bill>`,
     where bills that arrive by e-mail or from a scanner can wait in an :ref:`inbox
     <documents/inbox>`.

To automatically post bills from selected vendors, go to :menuselection:`Accounting --> Vendors -->
Vendors` and select the relevant vendor. In the :guilabel:`Accounting` tab, under the
:guilabel:`Automation` section, update the :guilabel:`Auto-post bills` field  with one of the
following options:

- :guilabel:`Always`
- :guilabel:`Ask after 3 validations without edits`
- :guilabel:`Never`

The option only works if :guilabel:`Auto-validate bills` is enabled in the :guilabel:`Vendor Bills`
section of :menuselection:`Accounting --> Configuration --> Settings`, which is the default.

.. seealso::
   :doc:`/applications/productivity/ai/vendor_bills`

To record purchases that are documented with a receipt instead of an invoice, enable
:guilabel:`Purchase Receipt` in the same section. This adds the :menuselection:`Accounting -->
Vendors --> Receipts` menu.

.. _accounting/vendor_bills/bill-completion:

Bill completion
===============

Whether the bill is created manually or automatically, make sure the following fields are
appropriately completed:

- :guilabel:`Vendor`: eYssen automatically fills in some information based on the information on the
  vendor's contact record as well as previous purchase orders and bills.
- :guilabel:`Bill Reference`: Add the invoice number of the vendor, or the sales order reference
  provided by the vendor. This field is used to :ref:`match <accounting/payments/payments-matching>`
  the products when they are received.
- :guilabel:`Auto-Complete`: Select a past bill/purchase order to complete the document
  automatically. The :guilabel:`Vendor` field should be completed before completing this field. See
  the :ref:`note below <accounting/vendor_bills/auto-complete-references>` for its effect on the
  references.
- :guilabel:`Bill Date`: Select the document's issuance date.
- :guilabel:`Accounting Date`: Update the document's accounting registration date if needed.
- :guilabel:`Payment Reference`: The :guilabel:`Memo` field automatically includes the payment
  reference once the payment is registered.
- :guilabel:`Recipient Bank`: Indicates the vendor's account number to which the payment will be
  made. The account must be :doc:`trusted <payments/trusted_accounts>` to be used for outgoing
  payments.
- :guilabel:`Due Date` or :guilabel:`Payment Terms` must be specified for the bill payment.
- :guilabel:`Journal`: Select which journal should record the bill and in which :doc:`currency
  <get_started/multi_currency>`.

.. screenshot:: accounting-vendor-bills-form
   :menu: Accounting ‣ Vendors ‣ Bills ‣ Upload
   :shows: Draft vendor bill created from an uploaded PDF: the bill fields on the left (Vendor, Bill Reference, Auto-Complete, Bill Date, Accounting Date, Payment Reference, Recipient Bank, Due Date, Journal) and the PDF preview on the right.
   :highlight: The PDF preview (red frame).
   :data: Demo company "YourCompany HU"; demo vendor bill PDF.
   :module: account, purchase
   :notes: English UI, light theme, 1920px width to show the side-by-side preview.

.. _accounting/vendor_bills/auto-complete-references:

.. note::
   When a purchase order is selected in :guilabel:`Auto-Complete`:

   - a :guilabel:`Bill Reference` that is already filled in, such as the vendor's invoice number, is
     kept as it is;
   - an empty :guilabel:`Bill Reference` takes the :guilabel:`Vendor Reference` of the purchase
     order. If more purchase orders are added, their vendor references are appended, as long as the
     field contains nothing else;
   - an empty :guilabel:`Payment Reference` takes the :guilabel:`Bill Reference`. A filled one is
     kept.

In the :guilabel:`Invoice Lines` tab:

- :guilabel:`Product`: Click :guilabel:`Add a line`, then search for and select the product.
- :guilabel:`Quantity`
- :guilabel:`Price`
- :doc:`Taxes <taxes>` (if applicable)

.. tip::
   If the bill line does not correspond to an existing product in the database, click the
   :icon:`oi-view-list` :guilabel:`(bars)` icon to enter a description for the bill line without
   linking it to a product.

To access the product catalog and view all items in an organized display, click :doc:`Catalog
</applications/inventory_and_mrp/inventory/warehouses_storage/inventory_management/product_catalog>`.
When the products and quantities are selected, click :guilabel:`Back to Bill` to return to the
vendor bill; the selected catalog items will appear in the vendor bill lines.

The :ref:`invoice line tools <accounting/invoice/line-tools>` (e.g., adding products from receipts,
bulk adding products, copying line values) are also available on vendor bills. To record the purchase
of a fixed asset or a prepaid expense, select an :guilabel:`Asset Category` on the bill line (see
:doc:`vendor_bills/assets` and :doc:`vendor_bills/deferred_expenses`).

.. note::
   Multiple bills for the same purchase order may be issued if the vendor is on back-order and sends
   invoices as products are shipped or if the vendor sends partial bills or requests a deposit. In
   this case, multiple bills may have the same :guilabel:`Bill Reference`.

.. _accounting/vendor_bills/bill-confirmation:

Bill confirmation
=================

Click :guilabel:`Confirm` when the document is completed. The status changes to :guilabel:`Posted`,
and a journal entry is generated based on the vendor bill information. On confirmation, eYssen
assigns each vendor bill a unique number from a defined :doc:`sequence <vendor_bills/sequence>`.

.. note::
   - Once confirmed, a vendor bill can no longer be updated. Click :guilabel:`Reset to draft` if
     changes are required.
   - If an :doc:`approval rule <customer_invoices/invoice_approval>` applies to the bill, it must be
     approved before it can be confirmed.

.. _accounting/vendor_bills/bill-payment:

Payment and reconciliation
==========================

To register a payment, click on :guilabel:`Pay`. In the :guilabel:`Pay` window, select the
:guilabel:`Journal`, the :guilabel:`Payment Method`, the :guilabel:`Amount`, and the
:guilabel:`Currency`.

When the :guilabel:`Amount` paid is less than the total remaining amount on the vendor bill, the
payment is :ref:`partial <accounting/payments/partial-payment>`, and the :guilabel:`Payment
Difference` field displays the outstanding balance.

The :guilabel:`Memo` field is filled automatically if the :guilabel:`Payment Reference` has been set
correctly on the vendor bill. If the field is empty, select the vendor invoice number as a
reference.

Then click :guilabel:`Create payment`. An :guilabel:`In Payment`/:guilabel:`Partial` banner appears
on the bill until it is :doc:`reconciled <bank/reconciliation>` and its status updates to
:guilabel:`Paid`.

.. seealso::
   - :doc:`payments`
   - :doc:`bank/reconciliation`

.. _accounting/vendor_bills/age-payable-report:

Aged payable report
===================

To get an overview of the open vendor bills and their due dates, go to :menuselection:`Accounting
--> Reporting --> Dynamic Reports --> Aged Payable`. The report lists the vendors with their
outstanding amounts by due period; expand a vendor to view the details of their outstanding bills.

.. tip::
   A printable version is available in :menuselection:`Accounting --> Reporting --> Partner Reports
   --> Aged Partner Balance` (select the :guilabel:`Payable Accounts`).

.. toctree::
   :titlesonly:

   vendor_bills/assets
   vendor_bills/deferred_expenses
   vendor_bills/sequence
