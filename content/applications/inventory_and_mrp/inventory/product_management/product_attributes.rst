=============================
Product attribute extensions
=============================

Product attributes exist to generate variants. The extensions on this page reuse the
same attributes as **structured product data**: an attribute can become a field of its own on the
product form, several attributes can be combined into one displayed value, the selectable values of
one attribute can be narrowed by another, and a reusable collection of attributes can be applied to
a product in one step.

.. seealso::
   :doc:`Product variants <../../manufacturing/advanced_configuration/product_variants>`

Attribute options
=================

Every attribute (:menuselection:`Products --> Configuration --> Attributes`) has the following
options. They need no extra installation:

- :guilabel:`Direct Field` — the attribute also becomes a **field of its own** on the product form,
  holding the values assigned to that product. This makes the attribute available as a column, a
  filter and a group-by, and keeps a product's attribute data readable without opening the variant
  matrix. Ticking or unticking the option creates or removes that field and the view extensions
  that show it.
- :guilabel:`Mixed Field` and its :guilabel:`Mixed Fields` lines — the attribute's displayed value
  is **assembled from other attributes**. Each line names a :guilabel:`Sub Attribute` and,
  optionally, a :guilabel:`Prefix` and a :guilabel:`Suffix`, and the lines are concatenated in
  their :guilabel:`Sequence` order. A typical use is a single *Size* attribute built from a width
  and a length attribute, displayed as `40/32`.
- :guilabel:`Can be only one variant` — the attribute may have at most one value on a product,
  so it cannot multiply the number of variants.
- :guilabel:`Show One Value Variant` — the attribute is shown on a product even when it has only a
  single value, which would otherwise be hidden.

.. note::
   When an attribute is chosen on a line of the :guilabel:`Attributes & Variants` tab of a product, no
   values are filled in automatically: pick the values that apply to the product. This keeps an
   attribute with many values (for example cable lengths) from putting every value on the product.
   A line still needs at least one value to be saved.

.. screenshot:: inventory-product-attributes-options
   :menu: Products ‣ Configuration ‣ Attributes ‣ (an attribute)
   :shows: An attribute form with the eYssen options "Direct Field", "Mixed Field", "Can be only one
      variant" and "Show One Value Variant", and the "Mixed Fields" lines below with their Prefix, Sub
      Attribute and Suffix.
   :highlight: The four option checkboxes (red frame).
   :data: Attribute "Size" as a mixed field built from "Width" and "Length" with a "/" separator.
   :module: product
   :notes: English UI, light theme, 1440px width, full form.

Value filters
=============

A **value filter** makes one attribute value depend on another attribute of the same product, so
that a product cannot be saved with values that do not belong together.

A filter is added to a value, in the :guilabel:`Value Filters` column of the :guilabel:`Attribute
Values` tab of the attribute, and names:

- the :guilabel:`Attribute Values` it applies to;
- the :guilabel:`Filter Attribute` that the product must also have; and
- the :guilabel:`Filter Values` of that attribute, at least one of which the product must have.

The filters are checked when the attributes of a product are edited. If the other attribute or a
matching value is missing from the product, an error message names what is required.

.. screenshot:: inventory-product-attributes-value-filter
   :menu: Products ‣ Configuration ‣ Attributes ‣ (an attribute) ‣ (a value filter)
   :shows: A value filter form naming the Attribute Values it restricts, the Filter Attribute and the Filter
      Values, with its computed display name at the top.
   :highlight: The "Filter Attribute" and "Filter Values" fields (red frame).
   :data: The sizes 44-48 of the "Size" attribute restricted to the "Material: Leather" value.
   :module: product
   :notes: English UI, light theme, 1440px width, full form.

Attribute collections
=====================

Attribute collections are reusable sets of attributes, so a new product of a known kind gets all of
its attributes in one step instead of line by line.

To use them, enable :guilabel:`Variants` in the :guilabel:`Settings` of the Sales, Website, Purchase or
Inventory application and tick :guilabel:`Attribute Collection` below it (the option only appears
once :guilabel:`Variants` is enabled), then save. This installs the attribute collection feature.

A collection (:menuselection:`Sales --> Configuration --> Products --> Attribute Collections`) has an
:guilabel:`Attribute Collection Name`, a :guilabel:`Company`, the list of
:guilabel:`Attributes` it contains and a free-text :guilabel:`Comment`.

On a product form, the :guilabel:`Attribute Collection` button in the header opens a wizard that asks
for the :guilabel:`Attribute Collection` and then lists its attributes with a :guilabel:`Values`
field each. Attributes that the product already has are left out. Fill in the values and click
:guilabel:`Create Attributes`: an attribute line is added to the product for every attribute whose
values were picked, all at once.

.. screenshot:: inventory-product-attributes-collection-wizard
   :menu: Inventory ‣ Products ‣ Products ‣ (a product) ‣ (attribute collection wizard)
   :shows: The attribute-collection wizard with the "Attribute Collection" field selected and one line per
      attribute of that collection, each with its "Values" field filled in.
   :highlight: The "Attribute Collection" field (red frame).
   :data: Collection "Footwear" with the attributes Size, Colour and Width.
   :module: product_attribute_collection
   :notes: English UI, light theme, 1440px width, crop to the wizard.

Webshop behaviour of attributes
===============================

An attribute has the following webshop-specific options, built into the standard Website application:

- :guilabel:`Show variants as separate products on website` — each variant of this attribute is
  listed as its own product in the shop, instead of one product with a variant selector.
- :guilabel:`Show One Value Variant on Webshop` — the attribute is shown in the shop even when it
  has only one value.
- :guilabel:`Product Page Visibility` — :guilabel:`Visible` or :guilabel:`Hidden`; a hidden
  attribute is not displayed on the product detail page of the website. A warning is shown when an
  attribute that creates variants is hidden: customers cannot choose its value, so the default value
  is used automatically.
- :guilabel:`Shop range filter` — turns numeric value names such as `1.5m` into a **from-to slider**
  in the shop filters, instead of one checkbox per value. :guilabel:`Range unit` limits the
  recognised names to one unit (for example `m`; leave it empty to accept any unit suffix) and
  :guilabel:`Range step` is the step of the slider (0.1 by default, it must be positive). The value
  list of the attribute then shows the number read from each name in a :guilabel:`Numeric value`
  column. Names that cannot be read as a number (for example `2 x 100`) stay normal checkboxes, below
  the slider. The option is off for every attribute until it is ticked.
- :guilabel:`Filter shop by variant stock` — a value selected in the shop filters only finds the
  products that have a variant with that value **in stock**. The option is displayed when the
  :guilabel:`Stock Rules of the Shop` setting of the website is enabled, and is off for every
  attribute until it is ticked. See :ref:`inventory/warehouses_storage/shop-filter-variant-stock`.

.. screenshot:: inventory-product-attributes-website-options
   :menu: Products ‣ Configuration ‣ Attributes ‣ (an attribute)
   :shows: The website options of an attribute: "Show variants as separate products on website", "Show One
      Value Variant on Webshop" and the "Product Page Visibility" selection.
   :highlight: The three options (red frame).
   :data: Attribute "Colour" with variants shown as separate products and visibility "Visible".
   :module: website_sale
   :notes: English UI, light theme, 1440px width, crop to the options.

.. note::
   The webshop-side presentation of these options is documented with the **Website** application.
   This page only covers where they are configured on the attribute.

On the product page of the website, the values of an attribute that creates variants are only offered
when at least one active variant uses them, so sizes that exist only on archived variants are not
shown. Adding a product to the cart from the shop list never opens the configurator dialog: the
default variant is added.

Supplier colour codes
=====================

Enable :guilabel:`Supplier Color Code` in the :guilabel:`Products` section of
:menuselection:`Purchase --> Configuration --> Settings` to record, per attribute value and per
supplier, the code that supplier uses for that value, so a purchase order carries the vendor's own
colour code. The codes belong to the attributes whose :guilabel:`Display Type` is
:guilabel:`Color`. The icon next to the :guilabel:`Supplier Color Codes` of a value opens a list
with one line per :guilabel:`Supplier` and its :guilabel:`Color Code`. The matching code is printed
below the product on the request for quotation and on the purchase order of that vendor.

.. screenshot:: inventory-product-attributes-supplier-color-code
   :menu: Products ‣ Configuration ‣ Attributes ‣ (an attribute) ‣ (a value) ‣ Supplier Color Codes
   :shows: The supplier colour code list of an attribute value, with one line per supplier and the code that
      supplier uses for the value.
   :highlight: The colour-code lines (red frame).
   :data: The colour "Black" with the codes "099" for one supplier and "BK" for another.
   :module: supplier_color_code
   :notes: English UI, light theme, 1440px width, crop to the list.

Automatic website categories
============================

Enable :guilabel:`Automatic Shop Categories` in the :guilabel:`Shop - Products` section of
:menuselection:`Website --> Configuration --> Settings` to assign products to webshop categories
automatically, from rules instead of by hand. A rule (:menuselection:`Website --> eCommerce -->
Category Rules`) has a :guilabel:`Name`, an :guilabel:`Active` flag, a :guilabel:`Sequence`, the
:guilabel:`Target Categories` it assigns, and the conditions that select the products:
:guilabel:`Attribute Values`, :doc:`Pricelist Tags <pricing_extensions>` and :guilabel:`Product
Tags`. A product must meet every kind of condition that is filled in. For the attribute values, it
needs one of the values given for each attribute; for the tags, one of the tags is enough. The
categories are updated when a product is saved, and the :guilabel:`Apply now` button applies the
rules to the existing products.

.. note::
   The webshop-side effect of these categories is documented with the **Website** application.
