======================
Hungarian fixed assets
======================

eYssen extends the :doc:`asset management <../../accounting/vendor_bills/assets>` of the Accounting app
with the Hungarian practice:

- rate-based linear depreciation according to the Accounting Act (*Szt.*), prorated by days from the
  activation date, a :guilabel:`Lump Sum Depreciation` method and a :guilabel:`Performance
  Proportional` method (*teljesítményarányos értékcsökkenés*);
- an informative depreciation board according to the Corporate Tax Act (*Tao.*), kept in parallel
  and never posted;
- an activation (commissioning) date with a draft activation journal entry;
- a :guilabel:`Dispose Asset` wizard for scrapping, sale and other withdrawals;
- inventory number, responsible employees, warehouse and other record-keeping fields;
- commissioning, increase, decrease and scrapping protocols.

Tick :guilabel:`Hungarian Fixed Assets` in the :guilabel:`Hungarian Invoicing` section of
:menuselection:`Accounting --> Configuration --> Settings` to switch the feature on. The Hungarian
invoicing is not required. The rules apply to the companies whose fiscal country is Hungary.

These :ref:`general asset options <assets/settings>` are switched on together with it:
:guilabel:`Fixed Assets Menu`, :guilabel:`Inventory Number and QR Code`, :guilabel:`One-off and
Performance Proportional Depreciation`, :guilabel:`Opening Depreciated Amount` and :guilabel:`Confirm
Assets in Bulk`. Activation and disposal entries are always made for Hungarian companies.
:guilabel:`Responsible Persons and Warehouse` is a separate option in the :guilabel:`Fixed Assets`
section; it also installs the *Employees* and *Inventory* apps.

.. warning::
   Switching :guilabel:`Hungarian Fixed Assets` off deletes the corporate tax boards, the yearly rates of
   the categories and the development reserve. Running assets are then planned by the general method when
   they are changed.

.. note::
   The Hungarian calculation applies to purchase-type assets whose :guilabel:`Computation Method` is
   :guilabel:`Lump Sum Depreciation` or :guilabel:`Performance Proportional`, or :guilabel:`Linear` with :guilabel:`Time Method Based On` set
   to :guilabel:`Number of Entries`, a depreciation rate greater than zero and a period length of 1,
   3, 6 or 12 months. Every other asset (degressive, ending-date based, or linear with a zero rate)
   keeps the standard behavior described in :doc:`../../accounting/vendor_bills/assets`.

Asset categories
================

Open :menuselection:`Accounting --> Fixed Assets --> Asset Categories`. In addition to the standard
fields:

- :guilabel:`Depreciation Rate (Accounting Act)`: the yearly depreciation rate, copied to the assets
  of the category. Enter it as a fraction (`0.2` means 20%, `0.145` means 14.5%);
- :guilabel:`Depreciation Rate (Corporate Tax Act)`: the yearly rate of the tax depreciation board
  (20% is used if it is empty);
- :guilabel:`Computation Method` gains the :guilabel:`Lump Sum Depreciation` option: the whole value
  is written off in one entry on the activation date (for example, for low-value assets), and the
  :guilabel:`Performance Proportional` option (purchase-type categories only, see
  :ref:`localizations/hungary/assets/performance`);
- :guilabel:`Acquisition Account`: the construction-in-progress account (*beruházások*, e.g., `161`)
  credited by the activation entry. It is required to confirm an asset. Post the vendor bill of the asset
  to this account: a bill that debits the asset account itself would count the gross value twice;
- :guilabel:`Disposal Expense Account`: the expense account (e.g., `86…`) that receives the net book
  value when an asset is disposed of. It is required to dispose of an asset;
- :guilabel:`Disposal Income Account`: informative; the sales revenue itself is booked by the
  customer invoice.

A new category proposes the accounts `161`, `8692` and `961` of the Hungarian chart of accounts for these
three fields.

.. screenshot:: finance-fl-hungary-asset-category
   :menu: Accounting ‣ Fixed Assets ‣ Asset Categories ‣ (category)
   :shows: Asset category form with the "Depreciation Method" section ("Computation Method" = Linear, "Depreciation Rate (Accounting Act)" 0.20, "Depreciation Rate (Corporate Tax Act)" 0.20, period length 12 months) and the "Journal Entries" section with the "Acquisition Account", "Disposal Expense Account" and "Disposal Income Account" fields.
   :highlight: The two depreciation rate fields and the three Hungarian accounts (red frames).
   :data: Category "Office equipment", asset account 143, depreciation account 149, expense account 571, acquisition account 161.
   :module: l10n_hu_asset
   :notes: English UI, light theme, 1440px width, crop to the form sheet.

Assets
======

On the asset form (:menuselection:`Accounting --> Fixed Assets --> Assets`):

- :guilabel:`Activation Date`: the day the asset was put into service. The activation entry and the
  depreciation board start from this date; it is mandatory to confirm the asset. On a
  running asset without this date, it can be filled in later.
- In the :guilabel:`Depreciation Information` tab, the field labelled :guilabel:`Degressive Factor`
  holds the yearly **accounting depreciation rate** of linear assets (copied from the category), and
  :guilabel:`Depreciation Rate (Corporate Tax Act)` holds the tax rate. The :guilabel:`Number of
  Depreciations` is computed from the rate and the period length and is read-only.
- The :guilabel:`Special` tab contains the :guilabel:`Inventory Number` (also shown in the name of the
  asset and searchable), a :guilabel:`QR Code` text, an informative :guilabel:`Analytic Plan` and :guilabel:`Analytic Account`, the
  :guilabel:`Consumed Development Reserve` (*fejlesztési tartalék*, informative), and the
  :guilabel:`Opening Depreciated Amount` for assets taken over from another system with depreciation
  already booked. With :guilabel:`Responsible Persons and Warehouse`, it also contains the
  :guilabel:`Inventory Responsible` and the :guilabel:`Asset Responsibles` (employees) and the
  :guilabel:`Inventory Warehouse`.
- The :guilabel:`TAO Board` tab shows the yearly corporate tax depreciation: :guilabel:`Year`,
  :guilabel:`Depreciation Date`, :guilabel:`Current Depreciation`, :guilabel:`Cumulative
  Depreciation` and :guilabel:`Remaining Value`.

How the boards are computed
---------------------------

- **Accounting board**: the depreciation lines are dated at the **end** of each period (month,
  quarter, half-year or year) of the fiscal year. The amount of a full period is (gross value −
  salvage value) × rate × period length / 12. The first line is prorated by the actual calendar days
  from the activation date to the end of the period; the last line takes the remainder, so the board
  always ends at zero.

  .. example::
     Gross value 1,200,000 HUF, salvage value 200,000 HUF, rate 0.20, yearly periods, activated on
     15 April 2026: 143,014 HUF in 2026 (261 of 365 days), 200,000 HUF in each of the next four
     years, and the remaining 56,986 HUF in 2031.

- **TAO board**: yearly lines at the end of the fiscal year. The first year is prorated on a 360-day
  (12 × 30) basis from the activation date. The board is recomputed together with the accounting
  board and is never posted.
- The :guilabel:`Opening Depreciated Amount` reduces the residual value on both boards; lines that
  are fully covered by it are not generated.

.. _localizations/hungary/assets/performance:

Performance-proportional depreciation
-------------------------------------

With the :guilabel:`Performance Proportional` computation method, the depreciation of a period
follows the output of the asset (machine hours, kilometers, pieces, etc.) instead of the time. The
method is available for purchase-type assets.

On the asset, in the :guilabel:`Depreciation Information` tab:

- :guilabel:`Expected Total Performance`: the total output the asset is expected to deliver over
  its useful life (required, greater than zero);
- :guilabel:`Performance Unit`: the unit of measure of the expected total and of the performance
  entered on the depreciation lines;
- :guilabel:`Number of Depreciations` and :guilabel:`Number of Months in a Period`: the planned
  number and length of the periods. The depreciation rate, the time method and the prorata option
  are hidden: the periods are counted by number of entries.

The expected total performance and its unit can only be changed while the asset is in draft.

The depreciation board has a :guilabel:`Performance` column, editable on the lines that are not
linked to a journal entry yet:

- The amount of a line is (gross value − salvage value) × performance of the period / expected
  total performance, rounded to whole currency units.
- Until the performance of a period is entered, the line is an **estimate** (displayed in gray):
  whatever the entered lines leave of the residual value is spread evenly over the estimated lines,
  and the last one takes the rounding difference, so the board always ends at zero. If the
  residual value is not used up when no estimated period is left, a period is added.
- Entering the performance of a period recomputes the remaining unposted lines. The entered values
  are kept by every recomputation (the optional :guilabel:`Performance Entered` column shows them).
- The performance of a line linked to a journal entry cannot be changed, and a performance cannot
  be negative.

.. example::
   A machine of 10,000,000 HUF without salvage value is expected to work 20,000 hours, with yearly
   periods and 5 planned periods. If it works 3,000 hours in the first year, the first line is
   10,000,000 × 3,000 / 20,000 = 1,500,000 HUF, and the 8,500,000 HUF left are spread as an
   estimate of 2,125,000 HUF over each of the four remaining years until their performance is
   entered.

When such an asset is disposed of, the catch-up line depreciates the performance **entered** on
the unposted lines up to the period that contains the disposal date; estimated lines and later
periods are dropped.

.. screenshot:: finance-fl-hungary-asset-performance
   :menu: Accounting ‣ Fixed Assets ‣ Assets ‣ (asset with the Performance Proportional method)
   :shows: Asset form with "Computation Method" = Performance Proportional, "Expected Total Performance" 20,000 and "Performance Unit" Hours, and the depreciation board with the "Performance" column: the first line entered (3,000), the following lines estimated (in gray).
   :highlight: The "Performance" column of the depreciation board (red frame).
   :data: Asset "CNC machine", gross value 10,000,000 HUF, yearly periods, 5 depreciations, activated on 1 January 2026.
   :module: l10n_hu_asset
   :notes: English UI, light theme, 1440px width.

Confirm and depreciate
----------------------

Click :guilabel:`Confirm`. For Hungarian assets, a **draft** journal entry *<asset name>:
Activation* is created on the journal of the category at the activation date, debiting the asset
account and crediting the :guilabel:`Acquisition Account` with the gross value. Review and post it
from the :guilabel:`Activation Journal Entry` link. Confirming does not post any depreciation: the
due lines are posted by the monthly scheduled action of the asset management or with
:menuselection:`Accounting --> Fixed Assets --> Post Depreciation`.

Several draft assets can be confirmed at once from the list view with :menuselection:`Actions -->
Confirm Assets`.

.. warning::
   Do not enable :guilabel:`Auto-Confirm Assets` on categories that use the Hungarian calculation:
   assets created from vendor bills have no activation date, so the bill could not be posted.

To change the period length of a running asset, use :guilabel:`Modify Depreciation`; the number of
depreciations stays computed. The rate itself can only be changed while the asset is in draft.

Dispose of an asset
-------------------

The standard :guilabel:`Sell or Dispose` button is hidden on Hungarian assets. Click
:guilabel:`Dispose Asset` (available on running and on fully depreciated assets) and fill in the
:guilabel:`Disposal Date`, the :guilabel:`Disposal Type` (:guilabel:`Scrapping`, :guilabel:`Sale` or
:guilabel:`Other Withdrawal`) and the :guilabel:`Disposal Reason`. The wizard

#. removes the unposted depreciation lines and adds a catch-up line up to the disposal date, with a
   draft depreciation entry;
#. creates the draft entry *<asset name>: Disposal*: accumulated depreciation and
   :guilabel:`Disposal Expense Account` (net book value) on the debit side, the asset account (gross
   value) on the credit side;
#. closes the asset, fills in the :guilabel:`Disposal` section of the form and shortens the TAO
   board to the year of the disposal.

Both entries remain in draft for review. In case of a sale, the revenue is invoiced separately with
a customer invoice. A disposed asset cannot be reset to draft or confirmed again. The disposal date
cannot precede the activation date or the last posted depreciation, and cannot fall into a locked
period.

.. screenshot:: finance-fl-hungary-asset-dispose
   :menu: Accounting ‣ Fixed Assets ‣ Assets ‣ (running asset) ‣ Dispose Asset
   :shows: The "Dispose Asset" dialog with the read-only asset, "Disposal Date", "Disposal Type" set to "Sale" with the blue information box about invoicing the revenue separately, "Disposal Reason", and the "Dispose Asset" and "Cancel" buttons.
   :highlight: The "Disposal Type" field and the information box (red frame).
   :data: Asset "Laptop - LT-0012", disposal date today, reason "Sold to employee".
   :module: l10n_hu_asset
   :notes: English UI, light theme, 1440px width, crop to the dialog.

Protocols
=========

The :guilabel:`Print` menu of the asset form and list contains four PDF protocols:
:guilabel:`Commissioning Protocol` (*üzembe helyezési jegyzőkönyv*), :guilabel:`Asset Increase
Protocol` (*állománynövekedési jegyzőkönyv*), :guilabel:`Asset Decrease Protocol`
(*állománycsökkenési jegyzőkönyv*) and :guilabel:`Scrapping Protocol` (*selejtezési jegyzőkönyv*).
The scrapping protocol shows the net value according to both the Accounting Act and the Corporate
Tax Act.
