============================
Accounting tools for Hungary
============================

Besides the :doc:`tax returns <vat_return>`, accountants can use the following tools. Except for the
accounting date, they are available to the companies of every country.

Change the account of a posted invoice line
===========================================

With the :guilabel:`Change Accounts on Posted Entries` setting (:guilabel:`Audit Trail` section of
:menuselection:`Accounting --> Configuration --> Settings`), the income or expense account of a
**posted** invoice or bill line can be corrected without resetting the document to draft. Click the
signpost icon (:guilabel:`Change Account`) at the end of the invoice line, or on the journal item in
:menuselection:`Accounting --> Accounting --> Journal Items`. In the :guilabel:`Change Posted
Account` dialog, select the :guilabel:`New Account` (and, if needed, the tax grids and the analytic
distribution) and click :guilabel:`Change`. The old and the new values are noted in the chatter of the
document.

.. screenshot:: finance-fl-hungary-change-posted-account
   :menu: Accounting ‣ Customers ‣ Invoices ‣ (posted invoice) ‣ signpost icon on a line
   :shows: The "Change Posted Account" dialog with "Current Account", "New Account", "Tax Grids", the analytic distribution, and the read-only item line, debit and credit; buttons "Change" and "Cancel".
   :highlight: The "New Account" field (red frame).
   :data: Posted invoice line "Consulting" on account 911; new account 913.
   :module: account
   :notes: English UI, light theme, 1440px width, crop to the dialog.

.. note::
   - The dialog is available to users with the :guilabel:`Advisor` accounting access right.
   - If the entry is secured with a hash, a warning is shown: the hash is kept, so the data integrity
     report shows the entry as changed.

Accounting date
===============

With the :ref:`Accounting Date by the Entered Date <localizations/hungary/accounting-date>` setting
(Hungarian companies only), the accounting date of a document is based on the date entered on it. When
a lock date is set, the accounting date of customer invoices falling into the locked period is moved
to the first day of the current month at the latest.

Inventory revaluation
=====================

The value of a single inventory valuation layer can be corrected, for example when the purchase price
on the receipt was wrong. Tick :guilabel:`Change Valuation Layers` in the :guilabel:`Valuation`
section of :menuselection:`Inventory --> Configuration --> Settings`. Accounting administrators then
have a pencil icon (:guilabel:`Change Valuation`) on the rows of :menuselection:`Inventory -->
Reporting --> Valuation`: click it and set the :guilabel:`New Unit Value`.

- If the layer has a journal entry, the entry is reset to draft, its amounts are replaced and it is
  posted again.
- Otherwise, select the :guilabel:`Journal` and the :guilabel:`Counterpart Account`; if the valuation
  of the product is automated, a *Revaluation of …* journal entry is created for the difference.
- If a part of a receipt was delivered already, its share of the change is shown as :guilabel:`Booked
  as Cost` and is booked on the :guilabel:`Cost Account`.

Every change is kept with the old and new values and the user; the :guilabel:`Change History` icon
opens it.

The change is refused, with the reason, when it would leave a wrong value in the stock or in the
costs, among others:

- for products with the *Standard Price* costing method;
- for layers that only correct other layers (landed costs, price differences, revaluations): change
  the layer of the receipt or the delivery instead;
- when the value was booked by an invoice, or belongs to a locked period;
- when goods of the receipt or the delivery came back from the customer, or when a part of the receipt
  was returned to the vendor, used in production or scrapped;
- when an average cost product was in stock together with receipts at another price and was delivered
  since.

In :ref:`developer mode <developer-mode>`, the refresh icon next to the :guilabel:`Cost` of a product
with average cost recomputes the cost from the valuation layers.

Dashboard balance
=================

With the :guilabel:`Account Balance on the Dashboard` setting (:guilabel:`Audit Trail` section), the
bank and cash journal cards of the :guilabel:`Accounting Dashboard` display the general ledger balance
of the journal's default account (*<account code> <account name> balance*).
