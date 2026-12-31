=========================
Customer and company data
=========================

Every contact form carries a customer / supplier choice, a VAT re-check against the EU VIES service
and a company background tab. A hierarchical grouping of the contacts can be enabled as a reporting
dimension.

Customer and supplier flags
===========================

The contact form has two explicit checkboxes below the name: :guilabel:`Customer` and
:guilabel:`Supplier`. They make the role of a contact a deliberate choice rather than something
inferred from its documents, and they drive the :guilabel:`Customers` and :guilabel:`Suppliers`
filters on the contact list. The flags only filter the contacts and show or hide form groups; they
do not block sales, purchases, invoices or the webshop.

The :guilabel:`Sales` and :guilabel:`Purchase` groups of the contact form are shown only while the
matching checkbox is ticked. While it is off, the form says that *this client is not marked as a
Customer* (or *Supplier*), so the values cannot be managed. A contact that a visitor creates during
checkout of the webshop with an anonymous cart is marked as a :guilabel:`Customer` automatically.

The :guilabel:`Reference` of a contact can be shown as an optional column of the contact
list and is shown in square brackets on the contact cards.

VIES re-check
=============

Next to the VAT number the :guilabel:`Intra-Community Valid` checkbox shows whether the number is
valid in the EU VIES service. It is read-only: it cannot be ticked by hand, only the VIES answer sets
it. The :icon:`fa-repeat` button next to it asks VIES again on demand, and a read-only :guilabel:`Last
VIES Check` field records when that last happened. A message tells the result: the number is valid,
the number is **not** valid, there is no EU VAT number to check, or the VIES service is currently
unavailable. When the service is unreachable, the previous value stays unchanged.

To protect the service, a contact can be checked again only after 30 seconds; before that a warning
asks you to wait a moment.

.. note::
   The checkbox and the button only appear when VIES validation is enabled for the company, in
   :menuselection:`Settings --> Accounting --> Verify VAT Numbers`, and the VAT number is not of
   the company's own country. With the Hungarian localization the same button is shown by it, so
   there is always only one button.

.. screenshot:: sales-crm-contact-vies
   :menu: Contacts ‣ (a company contact)
   :shows: The top of a company contact form with the VAT field, the "Intra-Community Valid" checkbox
      (read-only) with the repeat button next to it, the "Last VIES Check" timestamp, and the Customer /
      Supplier checkboxes.
   :highlight: The repeat button and the Customer/Supplier checkboxes (red frames).
   :data: Company "Deco Addict" with a valid EU VAT number.
   :notes: English UI, light theme, 1440px width, crop to the contact header.

Business Info tab
=================

A :guilabel:`Business Info` tab collects the company background that sales uses to qualify an
account:

- :guilabel:`Company Profile`: :guilabel:`Year of Foundation`, :guilabel:`Number of Employees` and
  the :guilabel:`Risk Rating`, which has four levels — :guilabel:`Minimal risk`, :guilabel:`Below
  average risk`, :guilabel:`Above average risk` and :guilabel:`High risk`.
- :guilabel:`Financials`: the :guilabel:`Yearly Revenue` and the :guilabel:`Registered Capital`.

.. screenshot:: sales-crm-contact-business-info
   :menu: Contacts ‣ (a company contact) ‣ Business Info
   :shows: The Business Info tab with the Company Profile group (year of foundation, number of employees, risk rating) and the Financials group (yearly revenue, registered capital).
   :highlight: The Risk Rating field (red frame).
   :data: Company "Deco Addict"; founded 2005, 45 employees, risk rating "Below average risk".
   :notes: English UI, light theme, 1440px width, crop to the notebook.

Partner group categories
========================

A **group category** puts contacts into a tree — for example by segment, by chain or by industry —
and carries that grouping onto the documents they generate.

To use group categories, go to :menuselection:`Sales app --> Configuration --> Settings`, enable
:guilabel:`Partner Groups` in the :guilabel:`Order Details` section, and :guilabel:`Save`.

Maintain the tree in :menuselection:`Contacts app --> Configuration --> Partner Group Categories`.
Each category has a :guilabel:`Name` and an optional :guilabel:`Parent Category`; the computed
:guilabel:`Complete Name` shows the full path.

Set the :guilabel:`Group Category` field on the contact. It is then copied onto every sales order
and customer invoice of that contact, where it can be used as a filter and a grouping — and, most
usefully, as a dimension in the **Sales Analysis** and **Invoice Analysis** reports.

.. example::
   With the categories `Retail / Furniture chains` and `Retail / Independent shops`, the Sales
   Analysis report grouped by :guilabel:`Group Category` shows the revenue of each segment, and
   collapsing to the parent gives the whole `Retail` segment.

.. screenshot:: sales-crm-group-category-report
   :menu: Sales ‣ Reporting ‣ Sales
   :shows: The Sales Analysis report grouped by "Group Category", showing the parent categories with their child categories underneath.
   :highlight: The "Group Category" grouping facet (red frame).
   :data: Two parent categories with two children each.
   :module: partner_group_category
   :notes: English UI, light theme, 1440px width, crop to the search bar and the table.
