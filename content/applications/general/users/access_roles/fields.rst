======
Fields
======

The :guilabel:`Fields` tab of a role hides fields from its members, makes them read-only, or
narrows what they may select in them. The tab says: *Hidden and read-only are enforced for data
coming from and going to the client (web client and external API).*

Add one line per field: click :guilabel:`Add a line`, choose the :guilabel:`Model`, then the
:guilabel:`Field` of that model, and the :guilabel:`Mode`. A role has one line per field. The
:guilabel:`ID` and :guilabel:`Display Name` fields cannot be restricted: restrict the fields the
name is built from instead.

.. screenshot:: general-access-roles-field-lines
   :menu: Settings ‣ Users & Companies ‣ Roles ‣ (a role) ‣ Fields tab
   :shows: The Fields tab with its three notes on top, and lines with the columns Model, Field,
      Mode, Condition, Selectable Records, No Create from the Field and Overrides parent; one line
      shows the warning icon.
   :highlight: The Mode column and the warning icon (red frames).
   :data: Role "Salesperson": Product Variant / Cost (Hidden), Product / Cost (Hidden), Sales Order
      Line / Cost (Hidden), Sales Order Line / Margin (Hidden), Journal Entry / Partner (Read-only,
      condition Status = Posted), Sales Order / Payment Terms (No Restriction, Selectable Records).
   :notes: English UI, light theme, 1440px width, crop to the tab.

Modes
=====

- :guilabel:`Hidden`: the field leaves the views of the members and its value reaches them empty,
  also through the external API. Searching, sorting or grouping by it is refused (*You cannot
  search, sort or group by the field … it is hidden by the role(s): …*).
- :guilabel:`Read-only`: the members see the field but cannot change it (*You cannot change the
  field … of …*). With a :guilabel:`Condition`, the field is read-only only on some records (see
  :ref:`access-roles/field-condition`).
- :guilabel:`No Restriction`: the field is not restricted. Use it to lift the line of a parent role
  on the same field, or with :guilabel:`Selectable Records` or :guilabel:`No Create from the Field`
  alone.

The fields that show the same value follow the restricted field: the related fields that read it
on another model, and the fields a model takes from the model it is built on. The line lists them
in a warning: *Also applies to: …*

An import by a member leaves out the columns of fields they cannot change, with the warning
*These columns were not imported, as your role(s) … do not allow you to write them: …*

.. important::
   What the field lines do **not** cover, as the tab states: *PDF reports, portal and website
   pages, e-mail notifications, the record name if it is built from a hidden field, and server
   methods that return data in their own format.* A printed quotation that shows a hidden field
   still shows it; restrict the report itself with an action line if needed (see
   :doc:`menus_buttons_actions`).

.. _access-roles/field-condition:

Read-only on some records
=========================

A line in :guilabel:`Read-only` mode can have a :guilabel:`Condition`:

  *Read-only lines only: the field is read-only only on the records matching this domain, checked
  on the record as it is before the change. Fields of the record itself only, compared with a value
  or with user.id. Empty: read-only on every record.*

The condition can compare yes/no, selection, many2one and number fields of the record. Allowed
operators: `=` and `!=` on every field, `in` and `not in` except on yes/no fields, and `<`, `>`,
`<=`, `>=` on number fields. A many2one field to the users can be compared with the current user
(`user.id`, typed in the :guilabel:`# Code editor` of the condition in :ref:`developer mode
<developer-mode>`).

The line then warns:

- *Read-only only on the records matching the condition, as they are before the change. Creating a
  record is not restricted, and the fields that mirror this one (related fields) are not
  restricted.*
- *The form locks the field as soon as the values being edited match the condition; the server
  checks the record as it is saved, before the change.*
- When the condition reads a field the members can change: *a member can unlock the field in two
  saves, changing them first. Make them read-only to prevent it.*
- When the condition reads a field the role hides, the field is read-only on every record.

.. example::
   Accountants may correct the customer of a draft invoice, but not of a posted one: add a line on
   `Journal Entry` (the model of the invoices), field :guilabel:`Partner`, mode
   :guilabel:`Read-only`, condition "Status = Posted". The line warns when the members can change
   :guilabel:`Status` themselves and so unlock the field in two saves; decide whether this is
   acceptable for the role.

.. _access-roles/selectable-records:

Narrow the choices of a field
=============================

On a many2one or many2many field in :guilabel:`No Restriction` mode, :guilabel:`Selectable
Records` limits the records the members can pick:

  *Many2one and many2many fields with No Restriction only: the records members can newly select in
  the field, a domain on the related model evaluated like a record filter (user, company_ids,
  company_id and time are available). A value set before stays.*

The field is narrowed in the views where it appears, and checked when saving. Picking another
record is refused (*You cannot select this record in the field … of …: it is not selectable for
your role.*), and so is creating a record from the field (*A new record is not selectable in the
field … of …: pick an existing record your role lets you select.*). When several roles of a user
narrow the same field, a record must match all of them.

.. example::
   Salespeople may only give the payment terms `Immediate Payment` or `30 Days`: add a line on
   `Sales Order`, field :guilabel:`Payment Terms`, mode :guilabel:`No Restriction`, and set
   :guilabel:`Selectable Records` to the two terms.

.. _access-roles/no-create:

No creation from the field
--------------------------

:guilabel:`No Create from the Field` works on many2one and many2many fields, in any mode:

  *Create, Create and Edit and the quick create are left out of the dropdown of the field in the
  views. Hiding, not forbidding: records of the related model can still be created elsewhere, also
  from the same field delegated to another model; to forbid it, deny Create on a model line of the
  related model.*

.. note::
   *A user whose role only hides things is still a member of the role: the rules for every member
   (its sign-in rules, the client calls limited for all members) still apply.*

Warnings of a field line
========================

The :icon:`fa-exclamation-triangle` icon of a line means that the line does less, or more, than
the field itself. Open the line to read the text. The warnings include:

- *The record name is built from this field and stays visible.*
- *Members cannot create records: the field is required and has no default.*
- *Also applies to: …* (the fields that follow this one).
- *Every field delegated through this link is hidden too.*
- *No effect: this field follows …* (a stricter line on another field already restricts it).
- *Archived records can still be told apart by searching.*
- *Technical field used by the web client: hiding it can break views.*
- *The quick search no longer matches this field for members.*
- *E-mail notifications sent to followers still show changes of this field.*
- *Computed from this field and still visible: …* (hide these fields too if they reveal the
  value).
- *Searchable helper fields may still match this field: …*
- *These views fail for members: …* (for example a calendar view that needs the field).
- *Used by actions: …* and *Used by saved filters: …*

.. _access-roles/example-purchase-prices:

Example: salespeople do not see purchase prices
===============================================

The salespeople must sell without seeing what the products cost or the margin of their orders.

#. Open the `Salesperson` role (or create it with the group `Sales / User: Own Documents Only`).
#. In the :guilabel:`Fields` tab, add these lines in :guilabel:`Hidden` mode:

   - `Product Variant`, :guilabel:`Cost`;
   - `Product`, :guilabel:`Cost`: the cost of the product follows the cost of its variants, but
     only as read-only, so it needs its own line;
   - `Sales Order Line`, :guilabel:`Cost`, :guilabel:`Margin` and :guilabel:`Margin (%)`;
   - `Sales Order`, :guilabel:`Margin` and :guilabel:`Margin (%)`;
   - `Sales Analysis Report`, :guilabel:`Margin`.

#. Read the warnings of each line, in particular *Computed from this field and still visible*,
   and add a line for each field listed that shows the cost.
#. If the role also gives access to purchases, hide :guilabel:`Price` on `Supplier Pricelist` too,
   or deny reading `Purchase Order`.
#. Save, then check with a test user, and with :doc:`why_cant_they_see_it` on the model `Product`.

The cost and the margins then leave the forms, lists and reports of the salespeople, and they
cannot search or group by them. A sales manager whose role is a child of `Salesperson` gets the
cost back with lines of mode :guilabel:`No Restriction` on the same fields.

.. note::
   The PDF documents and the e-mails are not covered: check that the printed quotation does not
   show the cost or the margin.

.. seealso::
   - :doc:`models_and_records`
   - :ref:`access-roles/combine`
