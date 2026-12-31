===========================================
Year-end closing and opening (Hungary)
===========================================

eYssen generates the year-end closing entries of the Hungarian chart of accounts according to the
Accounting Act (*Act C of 2000*), one step at a time. Tick :guilabel:`Year-end Closing` in the
:guilabel:`Hungarian Invoicing` section of :menuselection:`Accounting --> Configuration -->
Settings` to switch the feature on. Switching it off also removes the :doc:`financial statements
<financial_statements>`.

Every step creates a **draft** journal entry that can be reviewed before it is posted:

#. cost types (class 5) are transferred to the expense accounts (class 8);
#. the expense and revenue accounts (classes 8 and 9) are closed to the result account (`493`);
#. the result account is transferred to the profit for the year (`419`, *adózott eredmény*);
#. optionally, a formal closing balance sheet entry (*zárómérleg*, against `492`) and opening entry
   (*nyitómérleg*, against `491`) are generated;
#. the closed fiscal year is locked.

.. note::
   - The closing works on a fiscal year defined in :menuselection:`Accounting --> Configuration -->
     Accounting --> Fiscal Year` (see :ref:`year-end/fiscal-years`). The menu is displayed when
     :guilabel:`Fiscal Years` is enabled in the settings. Create the fiscal year first.
   - Every user with accounting access can open the closings, but only **accounting
     administrators** can create them and run the steps.
   - Run the closing on the main company: its branches are included.

.. seealso::
   :doc:`../../accounting/reporting/year_end` for the checks to make before closing a year.

.. _localizations/hungary/year-closing/setup:

Create a closing
================

Go to :menuselection:`Accounting --> Accounting --> Year-end Closing` and click :guilabel:`New`. In
the :guilabel:`Configuration` section:

- :guilabel:`Fiscal Year`: the year to close. Its :guilabel:`Start Date` and :guilabel:`End Date`
  are displayed; the :guilabel:`Opening Date` is the first day after the closed year (the date of
  the opening entry).
- :guilabel:`Closing Journal`: a **miscellaneous** journal reserved for the closing entries. No
  other entry may be posted in it: the generation stops if the journal holds other entries.
- :guilabel:`Result Account (493)` and :guilabel:`Profit for the Year (419)`.
- :guilabel:`Formal Closing and Opening Entries` (enabled by default) with the :guilabel:`Closing
  Balance Sheet Account (492)`, the :guilabel:`Opening Balance Sheet Account (491)` and the optional
  :guilabel:`Earlier Years Difference Account (413)`; see :ref:`step 4
  <localizations/hungary/year-closing/step4>`.
- :guilabel:`Skip Split-date Check`: see :ref:`localizations/hungary/year-closing/split-date`.

The accounts `493`, `419`, `492`, `491` and `413` of the Hungarian chart of accounts are filled in
automatically when they exist.

.. screenshot:: finance-fl-hungary-year-closing-form
   :menu: Accounting ‣ Accounting ‣ Year-end Closing ‣ New
   :shows: Year-end closing form with the "Configuration" section (Fiscal Year, Start Date, End Date, Opening Date, Closing Journal, Result Account (493), Profit for the Year (419), Formal Closing and Opening Entries toggle and the 492/491/413 accounts) and the "Step 1 - Cost types to expenses (class 5 to 8)" section with three mapping lines and the "Detect Accounts" and "Generate Step 1" buttons.
   :highlight: The "Configuration" section (red frame).
   :data: Demo company "YourCompany HU", fiscal year 2025, journal "Évzárás" (miscellaneous); mapping lines 51 → 811, 52 → 812, 53 → 813.
   :module: l10n_hu_year_closing
   :notes: English UI, light theme, 1440px width.

.. _localizations/hungary/year-closing/step1:

Step 1: cost types to expenses
==============================

The :guilabel:`Step 1 - Cost types to expenses (class 5 to 8)` section holds the mapping table:
each line sends every class 5 account whose code starts with the :guilabel:`Class 5 prefix` to the
:guilabel:`Class 8 account` of the line. When prefixes overlap, the longest one wins.

Click :guilabel:`Detect Accounts` to add a line for each class 5 group (first three digits) that
has a posted balance in the fiscal year and is not covered yet. The class 8 account is suggested
when the chart has a matching one (e.g., `51…` → `811…`, `52…` → `812…`, `57…` → `83…`); complete
the empty ones.

Click :guilabel:`Generate Step 1`. The draft entry, dated on the last day of the fiscal year, clears
every class 5 account into its class 8 account. Click :guilabel:`Open Entry` to review and post it.
The generation stops if a class 5 account with a balance is not covered by the mapping.

.. _localizations/hungary/year-closing/step2:

Step 2: result closing
======================

Once the step 1 entry is posted, click :guilabel:`Generate Step 2`. The entry clears every class 8
and 9 account into the :guilabel:`Result Account (493)`, with one line for the expenses and one for
the revenues of the year on the result account. Post it.

.. _localizations/hungary/year-closing/step3:

Step 3: profit for the year
===========================

.. important::
   Book the corporate tax (and any other late class 8 or 9 item) **after** step 2 and **before**
   step 3.

Click :guilabel:`Generate Step 3`. The class 8 and 9 balances booked after step 2 are cleared into
the result account in the same entry, then the balance of the result account is transferred to the
:guilabel:`Profit for the Year (419)`. Post the entry.

.. _localizations/hungary/year-closing/step4:

Step 4: closing balance sheet and opening entries
=================================================

eYssen carries the balances of the balance sheet accounts into the next year by itself. To also have
the formal closing and opening entries of the Hungarian practice, keep :guilabel:`Formal Closing and
Opening Entries` enabled and click :guilabel:`Generate Step 4` once step 3 is posted. Two draft
entries are created:

- the **closing balance sheet entry**, on the last day of the fiscal year, clears every class 1-4
  balance (per account, partner and currency) against the :guilabel:`Closing Balance Sheet Account
  (492)`;
- the **opening entry**, on the :guilabel:`Opening Date`, opens the same balances again against the
  :guilabel:`Opening Balance Sheet Account (491)`.

The two entries cancel each other on every class 1-4 account, so the balances carried forward stay
unchanged. Click :guilabel:`Post Both Entries` to post them together: posting only one of them would
clear or double the balances. :guilabel:`Open Closing Entry` and :guilabel:`Open Opening Entry`
display them.

If the class 1-4 balances do not net to zero because earlier years were never closed, the
difference is booked against the :guilabel:`Earlier Years Difference Account (413)` in both entries,
so the `491` and `492` accounts end at zero. If that account is empty, the difference stays on
`491` and `492`. In both cases, the entries carry a note explaining the difference; foreign-currency
accounts are listed in the note as well.

.. _localizations/hungary/year-closing/lock:

Step 5: lock the fiscal year
============================

Click :guilabel:`Lock the Fiscal Year` and confirm. The :guilabel:`Lock Date for All Users` and the
:guilabel:`Tax Return Lock Date` of the company are set to the last day of the fiscal year (an
existing later tax lock date is kept; the hard lock date is not changed). The closing is marked
with a :guilabel:`Locked` ribbon, and no entry can be posted into the closed year afterwards.

.. tip::
   The list of closings shows the status of each step (:guilabel:`5 to 8`, :guilabel:`8+9 to 493`,
   :guilabel:`493 to 419`, :guilabel:`Opening`) and whether the year is locked
   (:guilabel:`Year Locked`).

.. _localizations/hungary/year-closing/rules:

Rules and safeguards
====================

- Each step requires the entry of the previous step to be **posted on its own date** (the last day
  of the fiscal year, or the opening date). If eYssen moved an entry to a later date on posting
  because of a lock date, reset it to draft, correct the date and post it again.
- A step can be generated again while its entry is in draft; the draft entries of the later steps
  are then deleted, because they were computed from the old entry. A step cannot be regenerated
  once a later step is posted.
- The generation stops if the closing date is locked: remove the lock date first.
- Steps 2 to 4 stop if a class 5 account still has a balance (generate step 1 again); step 4 also
  stops if a class 8 or 9 account still has a balance.
- A closing with posted entries cannot be deleted. Deleting a closing deletes its draft entries.

.. _localizations/hungary/year-closing/split-date:

Split-dated journal items
-------------------------

Journal items whose date differs from the date of their journal entry across the fiscal year
boundary (imported data can contain such items) are left out by the closing.
Steps 1 and 2 stop and list these items. Enable :guilabel:`Skip Split-date Check` to continue
anyway: the warning is then written into the generated entry.

.. _localizations/hungary/year-closing/reports:

Closing entries in the reports
==============================

The :doc:`Hungarian financial statements <financial_statements>` leave out the closing entries of
the fiscal year by default (filter :guilabel:`With Closing Entries`), so the balance sheet and the
profit and loss account show the same figures before and after the closing. In other reports, leave
the closing journal out of the reports of the closed year.

.. seealso::
   - :doc:`financial_statements`
   - :ref:`year-end/lock-dates`
