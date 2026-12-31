==================
Non-deductible VAT
==================

Some purchases give no right, or only a limited right, to deduct the VAT: passenger cars (deduction
limited to 50% by article 298 of the Fiscal Code), or goods and services that are not used for
taxable operations (article 297). eYssen adds the purchase taxes and the fiscal position needed to
record them, and makes sure that the non-deductible part is reported correctly in the :doc:`VAT
return (D300) <d300>`.

Go to :menuselection:`Accounting --> Configuration --> Settings`, tick :guilabel:`Non-deductible
VAT` in the :guilabel:`Romanian Accounting` section, and :guilabel:`Save`. The taxes are created at
once for the companies that use the Romanian chart of accounts, and for the others when they load
it.

.. _localizations/romania/nd-taxes:

Taxes
=====

The Romanian chart of accounts already contains the *VAT 21% Non-deductible 50%* and
*VAT 11% Non-deductible 50%* taxes (labels `21% ND 50%` and `11% ND 50%`), where the deductible
half goes to the deductible VAT account and the non-deductible half is posted to account `6352`.
The feature adds the variants that the chart does not have. All of them are purchase taxes of the
*Non-deductible VAT* tax group, with a 21% or an 11% rate.

.. list-table::
   :header-rows: 1
   :widths: 30 30 40

   * - Tax
     - Deductible part
     - Non-deductible part
   * - `21% Ded. 50% (cost)`, `11% Ded. 50% (cost)`
     - 50%, to the deductible VAT account (`4426`).
     - 50%, added to the cost: posted to the account of the invoice line (an expense or a fixed
       asset account), as OMFP 1802/2014 requires.
   * - `21% Non-deductible (cost)`, `11% Non-deductible (cost)`
     - None.
     - 100%, added to the cost: posted to the account of the invoice line.
   * - `21% Non-deductible (6352)`, `11% Non-deductible (6352)`
     - None.
     - 100%, posted to the account `6352`.
   * - `21% ND 50%`, `11% ND 50%` (chart of accounts)
     - 50%, to the deductible VAT account.
     - 50%, posted to the account `6352`.

Use the tax that matches the accounting policy of the company: *(cost)* when the VAT of a vehicle
or of an asset has to increase the value of the item, *(6352)* when it is booked as an expense.

.. _localizations/romania/nd-fiscal-position:

Fiscal position
===============

The :guilabel:`Limited VAT deduction 50% (art. 298)` fiscal position replaces the standard
deductible 21% and 11% purchase taxes with the `Ded. 50% (cost)` taxes. It is **not** applied
automatically. To record a purchase of a vehicle, select it in the :guilabel:`Fiscal Position`
field of the vendor bill (or of the purchase order) before you add the lines.

Reporting in the D300
=====================

The VAT return reports the full amount of a purchase, deductible or not:

- the full base and the full VAT are reported in the purchase rows `24` (21%) and `25` (11%);
- the non-deductible part of the VAT also carries the `ND - VAT` tax grid. It is shown in the
  memo line :guilabel:`ND - VAT - Non-deductible VAT included in rows 20-28 (art. 297-298
  limitation, memo)` of the Romanian tax report, and it is
  subtracted from the row `31` (sub-total of the deducted VAT) and from the
  row `35` (total of the deducted VAT);
- on credit notes, the signs of all the grids are reversed.

The tax lines of the non-deductible part are excluded from the tax closing entry, since they are
posted to an expense or an asset account and not to a VAT account.

.. seealso::
   :doc:`d300`

.. _localizations/romania/core-tax-fixes:

Tax grids and account types
===========================

- The *VAT on collection* taxes (21%, 11% and 9%, article 3) are reported like the other sales
  taxes: positive on invoices and negative on credit notes.
- On `21% ND 50%` and `11% ND 50%`, the non-deductible half carries both the grid of the row and the
  `ND - VAT` grid, as described above.
- In the Romanian chart of accounts, the depreciation accounts (`28x`) and the impairment accounts
  (`29x`) are non-current or fixed assets, and the deferred investment subsidies (`475x`) and the
  deferred income from transferred assets (`478x`) are current or non-current liabilities. Accounts
  that you customized keep the type that you set.

.. note::
   The reports are computed from the account types at the time you run them. If one of these
   accounts has another type in your company, set it in :menuselection:`Accounting --> Configuration
   --> Chart of Accounts`. The Romanian :doc:`financial statements <financial_statements>` and the
   :doc:`SAF-T D406 <saft_d406>` work from the account numbers and are not affected by the types.
