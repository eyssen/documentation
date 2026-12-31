=========================
Invoice and bill approval
=========================

With **approval rules**, customer invoices, vendor bills, credit notes, refunds, and receipts can
only be confirmed after an approval, depending on the document's amount. The rules also define who
can approve.

To use the feature, go to :menuselection:`Accounting --> Configuration --> Settings`, enable
:guilabel:`Approval` in the :guilabel:`Customer Invoices` section, and :guilabel:`Save`.

.. note::
   As long as there is no enabled rule, documents are confirmed as usual.

.. _accounting/invoice-approval/rules:

Approval rules
==============

To create an approval rule, go to :menuselection:`Accounting --> Configuration --> Approval -->
Rules` and click :guilabel:`New`. Only users with the :guilabel:`Advisor` accounting access right
can create and change rules. Fill in the following fields:

- :guilabel:`Rule Name` and :guilabel:`Description`.
- :guilabel:`Enabled`: only enabled rules are applied.
- :guilabel:`Company`: the company the rule applies to. The rules of a parent company also apply to
  its branches.
- :guilabel:`Direction`: the documents the rule applies to: :guilabel:`Inbound` (vendor bills,
  refunds, and purchase receipts), :guilabel:`Outbound` (customer invoices, credit notes, and sales
  receipts), or :guilabel:`Both`.
- :guilabel:`Currency` and :guilabel:`Min Amount`: the rule applies to documents whose amount
  reaches the minimum amount (converted into the document's currency). The amount of a credit note
  is compared without its sign.
- :guilabel:`Based On`: whether the :guilabel:`Untaxed Amount` or the :guilabel:`Taxed Amount` of
  the document is compared with the amounts of the rule.

In the :guilabel:`Lines` tab, add one line per approval level:

- :guilabel:`User` and/or :guilabel:`Group`: the users who can approve the document (the users of
  the selected groups are also approvers).
- :guilabel:`Max Amount`: the maximum document amount the line's approvers can approve, up to and
  including this amount. `0` means unlimited.
- :guilabel:`Enabled`: only enabled lines are taken into account.

.. important::
   - Each line must have at least one user or group.
   - At least one enabled line must have a :guilabel:`Max Amount` of `0` (unlimited).

If several rules apply to a document, only the rules with the **highest** minimum amount decide who
can approve it. For example, with one rule from 0 and another from 1,000,000, a document of
1,500,000 can only be approved by the approvers of the second rule.

.. screenshot:: accounting-invoice-approval-rule
   :menu: Accounting ‣ Configuration ‣ Approval ‣ Rules ‣ New
   :shows: Approval rule form: Rule Name "Vendor bills over 500,000 HUF", Enabled, Company, Direction "Inbound", Currency HUF, Min Amount 500,000, Based On "Untaxed Amount"; "Lines" tab with two lines: a user with Max Amount 2,000,000 and the "Accounting / Advisor" group with Max Amount 0.
   :highlight: The "Lines" tab (red frame).
   :data: Demo company "YourCompany HU"; demo users "Marc Demo" and "Mitchell Admin".
   :module: account_approval
   :notes: English UI, light theme, 1440px width.

.. _accounting/invoice-approval/request:

Requesting an approval
======================

When a user who is not an approver of the document clicks :guilabel:`Confirm` on a draft invoice
or bill, the :guilabel:`Request for Approval` window opens instead of confirming the document.
Select the :guilabel:`Approving User` among the possible approvers, then click :guilabel:`Send
Request`. A *To-Do* activity is scheduled for the approver.

.. note::
   - Users who are approvers of the document can confirm it directly.
   - Only one approval request can be pending on a document at a time.
   - If nobody can approve the document, an error message names the approval rule to which a user
     must be added.

.. screenshot:: accounting-invoice-approval-request
   :menu: Accounting ‣ Vendors ‣ Bills ‣ (open a draft bill) ‣ Confirm
   :shows: "Request for Approval" dialog with the "Approving User" field and the "Send Request" and "Cancel" buttons.
   :highlight: The "Approving User" field (red frame).
   :data: Draft vendor bill of 800,000 HUF created by a user who is not an approver.
   :module: account_approval
   :notes: English UI, light theme, crop to the dialog.

.. _accounting/invoice-approval/held-back:

Documents that wait for an approval
-----------------------------------

The approval is required however the document is confirmed. A document that waits for an approval
stays in the :guilabel:`Draft` status, and the reason is logged in its chatter.

- **Several documents confirmed from the list view**: the documents that need no approval, or that
  are already approved, are confirmed. The others stay in draft, and the message *Waiting for
  approval* lists them.
- **Documents posted automatically on their date**: the document keeps its schedule, and an
  :guilabel:`Invoice Approval Needed` activity is created for a user who can request or give the
  approval. The document is posted automatically once it has been approved. If an approver confirms
  a document that is to be posted on a later date, this counts as the approval.
- **Reverse and Create Invoice**: if the credit note needs an approval, it stays in draft, and the
  original invoice keeps its payments until the credit note is posted.
- **Online payments**: a payment received while the invoice waits is reconciled with it when the
  invoice is posted.

.. _accounting/invoice-approval/answer:

Approving or rejecting
======================

The status of the last request is displayed above the draft document. Answer it with the buttons on
the line of the request in the :guilabel:`Approvals` tab:

- :icon:`fa-thumbs-o-up` (approve): the request is approved, and a *To-Do* activity asks the
  requesting user to confirm the document. The document can then be confirmed. This button is also
  available next to the status above the document.
- :icon:`fa-thumbs-o-down` (reject): enter the :guilabel:`Reason for Rejection` and click
  :guilabel:`Send Reject`. The requesting user is notified with an activity.
- :icon:`fa-trash-o` (withdraw): enter the :guilabel:`Reason for Withdrawal` and click
  :guilabel:`Send Withdraw`. The requesting user and the approvers can withdraw a request.

Only the approvers of the document can approve or reject a request. The :guilabel:`Approvals` tab
also keeps the history of the requests (:guilabel:`Requesting User`, :guilabel:`Approving User`,
:guilabel:`User of Answer`, :guilabel:`Date of Answer`, :guilabel:`Message of Answer`, and
:guilabel:`State`). The status and the tab are only visible to users with invoicing or read-only
accounting access rights.

.. screenshot:: accounting-invoice-approval-banner
   :menu: Accounting ‣ Vendors ‣ Bills ‣ (open a draft bill with a pending request)
   :shows: Draft vendor bill with the approval status banner above the form ("… requested approval of the invoice from …") and the approve icon button; the "Approvals" tab is open with the request and its approve, reject and withdraw icon buttons.
   :highlight: The status banner and the buttons on the line of the request (red frames).
   :data: Draft vendor bill of 800,000 HUF with a pending request.
   :module: account_approval
   :notes: English UI, light theme, 1440px width.

.. _accounting/invoice-approval/changes:

Changes after the request or the approval
=========================================

An approval only counts for what was approved: the company, the type of the document, the partner,
the bank account and its number, the due dates and amounts to pay, the payment terms, the currency
and a manually entered exchange rate, the totals, and the lines (product, quantity, unit of measure,
amount, and taxes). References, notes, the invoice date, and the accounts and analytic distribution
of the lines can be changed without a new approval.

- If the document was changed **after the request**, the window :guilabel:`The Invoice Was Changed`
  opens when the approver clicks the approve button. It compares the data of the document when the
  approval was requested with its current data. Click :guilabel:`Approve the Current Data` to
  approve the document as it is now, or :guilabel:`Ask for a New Request` to withdraw the request.
- If the document was changed **after the approval**, a message above the document lists the
  changes, and a new approval must be requested to confirm it.
- Once the document is **posted**, only a user who can approve it can still change this data,
  including the number of the bank account as long as the document is not paid. Other users have to
  reset the document to draft, change it, and request the approval again.

.. screenshot:: accounting-invoice-approval-changed
   :menu: Accounting ‣ Vendors ‣ Bills ‣ (open a draft bill with a pending request that was changed after the request) ‣ Approvals tab ‣ approve button
   :shows: "The Invoice Was Changed" dialog with the warning that lists the changes, the table comparing "When requested" and "Now", and the "Approve the Current Data", "Ask for a New Request" and "Cancel" buttons.
   :highlight: The changed rows of the table (red frame).
   :data: Draft vendor bill with a pending request; the quantity of one line was raised after the request; the logged-in user is an approver.
   :module: account_approval
   :notes: English UI, light theme, crop to the dialog.
