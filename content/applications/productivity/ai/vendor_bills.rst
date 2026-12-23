============================
Reading vendor bills with AI
============================

The AI reads a supplier invoice (a PDF, a scan, a photo or an e-invoice file) and
fills a draft vendor bill with it. eYssen, not the AI, then checks the result and
decides what happens to the bill. Nothing is posted unless you ask for it, and a
bill with a problem is left in review for a person.

.. note::
   The feature needs the *AI* application, the *Accounting* application and the
   e-invoice import (UBL and CII). On a Hungarian database it can also use the NAV
   invoices (see :ref:`ai/vendor-bills/nav`).

Read a bill
===========

Attach the document of the invoice to a draft vendor bill, or let it arrive by
e-mail (see below), then:

- on a bill, click :guilabel:`Read with AI` in the header;
- in the list of vendor bills, select several draft bills and choose
  :menuselection:`Action --> Read with AI`.

The model reads the document once, into a fixed structure: the supplier, the buyer,
the number, the dates, the currency, the lines, the VAT summary, the discounts and
the totals. With *eYssen AI Gate* (see :ref:`ai/providers/gate`), the Gate reads the
original document itself, including a scan. A document that carries an e-invoice
(UBL or CII) is booked by the built-in import, without any AI call. You can also ask the
assistant in the chat to read the invoices you attach to the conversation.

eYssen checks the reading itself: the totals against the lines and the taxes, the VAT
identification numbers, the IBAN (the international checksum) and whether it is a
known bank account of the supplier. It also detects:

- a **duplicate**: an invoice that is already booked is never booked twice;
- a bill that refers to a **purchase order**: it is noted, not linked;
- a document that is **not an invoice**;
- a receipt: a document that shows what was bought and the amount charged is read as
  an invoice, and a total without any VAT is taken as net;
- the **due date**: when the document prints none and the bill has no payment term, the
  bill is due on its invoice date.

When the document shows a VAT rate for which the company has no purchase tax (for
example a foreign VAT), the note names the cause, with the rate, the tax amount and
both totals, and the bill ends in review, with the VAT offered as one more line without
tax (see the review below).

The state of the reading is shown by the :guilabel:`AI Reading` badge on the bill and
in the list: :guilabel:`Waiting for AI`, :guilabel:`Read by AI`, :guilabel:`To review`,
:guilabel:`Duplicate`, :guilabel:`Not an invoice` or :guilabel:`AI reading failed`.
The filters :guilabel:`AI: To Review` and :guilabel:`AI: Waiting` select the bills that
need attention.

Review a bill
=============

A bill that failed a check is left as a draft, with a note in its chatter, and, when a
*Vendor Bill Reviewer* is set, an activity for that person. Click :guilabel:`Review` in
the header of the bill. The dialog lists what to check: each failed check, a supplier
eYssen does not know (offered as a new contact, prefilled from the document), a bank
account to add, and the differences from the bill of an authoritative source. For every
item that proposes a change:

- tick or untick :guilabel:`Apply`, and open the item to edit its values (for a new
  contact: name, street, city, zip, country, e-mail and VAT number);
- click :guilabel:`Approve`: the ticked changes are applied as you, with your access
  rights, and checked once more against the AI policy; the bill becomes :guilabel:`Read
  by AI`;
- click :guilabel:`Ask AI` to open your AI chat about the bill, or :guilabel:`Later` to
  close the dialog.

The assistant can add its own proposals to a bill in review, in the same format, for a
person to approve; it never applies them itself. Posting a bill ends its review.

Bills received by e-mail
========================

Bills that arrive through the e-mail alias of the purchase journal can be read in the
background: a scheduled action (*AI: Read vendor bills received by e-mail*, every 10
minutes) reads the bills that are :guilabel:`Waiting for AI`. It needs a user to run as
(see the settings below); without one, the bills are not read automatically.

Settings
========

In :menuselection:`Accounting --> Configuration --> Settings`, the block :guilabel:`Reading
Bills with AI` (after the vendor bills settings) holds, per company:

:guilabel:`AI Models`
   :guilabel:`Reading`: the chat model that reads the invoices (empty: the main AI model).
   :guilabel:`Second reading`: a model that reads the invoice again when the first
   reading fails a check; the reading with fewer problems is kept (empty: no second
   reading).

:guilabel:`Bills by E-mail Are Read As`
   The user whose AI rights and limits are used for the background reading. Empty: bills
   received by e-mail are not read automatically.

:guilabel:`Vendor Bill Reviewer`
   Gets an activity when a bill ends in review, and the questions of the AI about bills.
   Empty: only the note in the chatter and the :guilabel:`AI: To Review` filter.

:guilabel:`Post Bills Read Without Problems`
   A bill whose reading passed every check is posted at once. Off: every bill read by the
   AI stays a draft for a person to post.

The invoices are read by the AI with the same rules as everything else in the AI
application: the capability and the access policy apply (see :doc:`access_policy`),
every change is recorded in the change log (see :doc:`monitoring`), and the AI never
deletes an emptied draft bill: it keeps it as a duplicate, for a person to delete.

Invoices that are already in eYssen
===================================

When the invoice is already in eYssen from an *authoritative* source (a Peppol invoice,
or, in Hungary, an invoice downloaded from the NAV), the document is **attached to that
bill**, its lines are never changed, and its header (total, number, date, supplier VAT
number, currency) is compared with the reading: a difference sends the bill to review.
On such a bill, the AI may change only the account and the analytic distribution of the
lines.

A **Vendor Bill Assistant** agent ships inactive: it looks after the bills in review
every 6 hours, one run per bill, resolves what the evidence settles and asks the reviewer
about the rest. To use it, a Settings user links a narrow user (billing rights, no
administration rights) and a supervisor to the agent, enables the *Write* capability and
unarchives the agent and its task :guilabel:`Vendor bills to review` (see :doc:`agents`).
It never posts a bill.

.. _ai/vendor-bills/nav:

Hungarian invoices and the NAV
==============================

On a database with the NAV connection enabled, an invoice imported from the NAV is
authoritative. A Hungarian invoice (Hungarian seller tax number, your company as the
buyer) whose NAV copy is not in eYssen yet is not booked: it gets the state
:guilabel:`Waiting for NAV`, and is checked again after every NAV import, from the kept
reading and without a new AI call. The filter :guilabel:`AI: Waiting for NAV` lists
those bills. After :guilabel:`Days to Wait for NAV` (default 2, set next to the other
settings above; ``0`` books the reading at once) the bill goes to review: reporting the
invoice to the NAV is the duty of the issuer. The waiting needs the NAV import to be
running and a user that reads the bills by e-mail. The assistant also has a skill on
Hungarian vendor bills and the NAV.
