=======
Catalog
=======

The eCommerce catalog displays products for customers to browse. It is organized using product
categories, available options, sorting, and navigation paths. Essentially, the eCommerce catalog
is the shop page of your website.

The product catalog includes a :ref:`top bar <ecommerce/catalog/top-bar>`, a :ref:`side panel
<ecommerce/catalog/side-panel>`, and a :ref:`product listing area
<ecommerce/catalog/product-listing>`. With eYssen, you can :ref:`customize the layout
<ecommerce/catalog/customize-layout>`, filter by :ref:`categories and attributes
<ecommerce/catalog/categories>`, and use :ref:`additional features
<ecommerce/catalog/additional-features>` according to your needs.

You can customize the shop page using the website editor. To access it, go to the shop page,
click :guilabel:`Edit` in the upper-right corner, and navigate to the :guilabel:`Customize` tab.

.. _ecommerce/catalog/top-bar:

Top bar
=======

The top bar can include a search bar, a currency selector,
:ref:`sort-by and display options <ecommerce/catalog/sort-by-and-display-option>`, and
:ref:`category quick access <ecommerce/catalog/categories>`.

.. _ecommerce/catalog/sort-by-and-display-option:

Sort-by search and display options
----------------------------------

You can toggle the :guilabel:`Search Bar`, display :ref:`categories <ecommerce/catalog/categories>`
and/or :ref:`attributes <ecommerce/catalog/attributes>`, and enable or disable the
:guilabel:`Sort-By` as well as the :ref:`Layout <ecommerce/catalog/layout>` buttons in
the :guilabel:`Top Bar`.

The :guilabel:`Sort-by` button is toggled by default, and customers can choose between the
following :guilabel:`Default Sort` options:

- :guilabel:`None`
- :guilabel:`Featured`
- :guilabel:`Newest Arrivals`
- :guilabel:`Name (A-Z)`
- :guilabel:`Price - Low to High`
- :guilabel:`Price - High to Low`

The default sort applies to *all* :ref:`categories <ecommerce/catalog/categories>`.

:ref:`Shop sort rules <ecommerce/catalog/shop-sort>` fill the numbers behind :guilabel:`Featured`.

.. tip::
   If you don't want to display a top bar or :ref:`side panel <ecommerce/catalog/side-panel>`,
   you can disable all related options in the website editor.

.. _ecommerce/catalog/shop-sort:

Shop sort rules
===============

The :guilabel:`Featured` order is each product's website sequence. A list of sort rules can fill in
that sequence. The other
:guilabel:`Sort-by` choices, :guilabel:`Newest Arrivals`, :guilabel:`Name (A-Z)`,
:guilabel:`Price - Low to High`, and :guilabel:`Price - High to Low`, still sort by their own
field and leave the sequence as it is.

Go to :menuselection:`Website --> Configuration --> Settings`, enable :guilabel:`Order of the Products in
the Shop` in the :guilabel:`Shop - Products` section, and :guilabel:`Save`. Website designers then open
:menuselection:`Website --> eCommerce --> Products --> Shop Sort`, the :guilabel:`Shop Sort` page
on the website form (:menuselection:`Website --> Configuration --> Websites`, in developer mode),
or the :guilabel:`Shop Sort` section on an eCommerce category
(:menuselection:`Website --> eCommerce --> Products --> eCommerce Categories`).

A rule line belongs to one website or to one category. Give it a :guilabel:`Sort Key` and a
:guilabel:`Direction` (:guilabel:`Ascending` or :guilabel:`Descending`). Lines run from top to
bottom. Drag the handle to reorder them.

- :guilabel:`Attribute value sequence` follows the order of the values of the attribute you
  choose. Set that order on the attribute. A product with several values of the attribute uses
  the lowest sequence. A product without the attribute is placed last, whether the direction is
  ascending or descending.
- :guilabel:`Discount bucket`, ascending, lists products with no pricelist tag first, then
  products that have at least one. It is not the discount amount and not a pricelist price.
- :guilabel:`Pricelist tag sequence` follows the order in which you dragged the pricelist tags
  (see below). Ascending starts with the products that have no tag, then continues from the first
  tag to the last. Descending reverses the tags and puts the products with no tag last. A product
  with several tags uses the tag that is highest in the list.
- :guilabel:`Website sequence` keeps the current sequence. Use it as the last line when products
  that are otherwise equal should stay in their previous order.
- :guilabel:`Creation date`, :guilabel:`Name`, and :guilabel:`Catalog price` use those product
  fields. Catalog price is the sales price on the product, not a pricelist price.

To set the tag order, open :menuselection:`Website --> eCommerce --> Products --> Shop Sort Tag
Order` and drag the :guilabel:`Pricelist Tag` lines into the order you want. A new pricelist tag is
added at the end of the list. Changing the order renumbers the shop, like a change of a rule.

Each product has one website sequence, so the shop has one order. A category does not store a
second order for the same products. It only chooses which rules write the number.

If the product's category, or a parent of that category, has its own lines, those lines replace
the website list. The deepest category on the chain that has lines wins. A category with no lines
uses its parent, then the website list. Products that match no list keep their order relative to
each other.

Click :guilabel:`Apply now` to renumber every active product. The same renumber runs once a day,
and again when a rule changes, when a watched product value changes (its category, pricelist tags,
name, or catalog price, for example), or when the sequence of an attribute value changes. On a
large catalog this can take a while. Dragging a product on the product list changes its place
until the next renumber, which overwrites the drag.

.. note::
   Archived products are left as they are. Removing the last rule stops future renumbers and does
   not put back the numbers from before the rules. A bulk import should skip the renumber (the
   technical context is ``skip_shop_sort``) and rely on :guilabel:`Apply now` or the daily action.
   Otherwise every saved product renumbers the whole catalog.

.. screenshot:: ecommerce-catalog-shop-sort-rules
   :menu: Website --> eCommerce --> Products --> Shop Sort
   :shows: The shop sort list with two lines, attribute value sequence ascending on a season attribute, then discount bucket ascending.
   :highlight: The Sort Key and Direction columns, and the Apply now button.
   :data: One website, a no-variant attribute with two values ordered by sequence, and products with and without a pricelist tag.
   :module: website_sale_category_sort
   :notes: English UI, light theme, 1440px width. The menu is visible to website designers.

.. screenshot:: ecommerce-catalog-shop-sort-tag-order
   :menu: Website ‣ eCommerce ‣ Products ‣ Shop Sort Tag Order
   :shows: The Shop Sort Tag Order list with the pricelist tags and a drag handle on each line.
   :highlight: The drag handles (red frame).
   :data: Three pricelist tags "Sale", "Outlet", "Clearance".
   :notes: English UI, light theme, 1440px width.

.. _ecommerce/catalog/side-panel:

Side panel
==========

The side panel provides advanced filtering tools to organize your product categories.
To further :ref:`categorize <ecommerce/catalog/categories>` the shop page, you can activate
various filters, such as the :ref:`attribute <ecommerce/catalog/attributes>` filter.


It is also possible to toggle the :guilabel:`Collapsible sidebar` switch to make the side panel
manually collapsible.

.. tip::
   To use a price range or tags filter, you have to enable :ref:`attributes
   <ecommerce/catalog/attributes>` first.

.. _ecommerce/catalog/categories:

Product categorization in catalog
=================================

eCommerce categories are used to organize products into groups, making it easier for customers
to browse the online store.

To create eCommerce categories, go to :menuselection:`Website --> eCommerce -->
eCommerce Categories`, and click :guilabel:`New`. On the category form, add a
:guilabel:`Name`, optionally enter a :guilabel:`Parent Category`, and write a :guilabel:`Category
Description`, if needed.

To use eCommerce categories, go to :menuselection:`Website --> eCommerce --> Products`, select
the product you wish to modify, go to the :guilabel:`Sales` tab, navigate to the
:guilabel:`Ecommerce shop` section, and select the :guilabel:`Categories` it belongs to.

.. note::
   A single product can belong to multiple eCommerce categories.

Once the categories are configured and assigned to the relevant products, go to the main shop page
and open the website editor. In the :guilabel:`Categories` option, you can either enable
a menu on the :guilabel:`Left`, i.e., in the :ref:`side panel <ecommerce/catalog/side-panel>`,
or on the :guilabel:`Top`, i.e., in the :ref:`top bar <ecommerce/catalog/top-bar>`, or both.
If you select the :guilabel:`Left` category, the option :guilabel:`Collapse Category Recursive`
appears, allowing you to collapse the category in the side panel.

.. screenshot:: ecommerce-catalog-catalog-panel-categories
   :menu: Website ‣ eCommerce ‣ Products ‣ (shop page) ‣ Edit
   :shows: The website editor's side panel of the shop page with the category options (Categories, Collapse Categories, Filters).
   :highlight: The category options (red frame).
   :data: Three eCommerce categories.
   :module: website_sale
   :notes: English UI, light theme, 1440px width.

.. seealso::
   :doc:`../products`

.. _ecommerce/catalog/category-rules:

Automatic categories
--------------------

Products can get their eCommerce categories from rules. Go to :menuselection:`Website --> Configuration
--> Settings`, enable :guilabel:`Automatic Shop Categories` in the :guilabel:`Shop - Products` section, and
:guilabel:`Save`. This also enables the price list tags.

Then go to :menuselection:`Website --> eCommerce --> Category Rules` and create a rule with at least one
condition and one category:

- :guilabel:`Attribute Values`: for every attribute listed, the product must have at least one of the
  values.
- :guilabel:`Pricelist Tags`: the product has at least one of the tags.
- :guilabel:`Product Tags`: the product has at least one of the tags.
- :guilabel:`Target Categories`: the categories the matching products are added to.

If a rule has several types of conditions, a product must meet all of them.

The rules are applied when the attributes or the tags of a product change, and to all products once a
day. To apply a rule at once, click :guilabel:`Apply now`. When a product no longer matches, it leaves the
categories that a rule had added. Categories selected by hand are kept.

.. _ecommerce/catalog/attributes:

Attributes
----------

Attributes refer to characteristics of a product, such as the color or material, whereas
variants are the different combinations of attributes. To configure attributes and variants, go to
:menuselection:`Website --> eCommerce --> Products`, select a product, and click the
:guilabel:`Attributes & Variants` tab. Add as many attributes as desired.

.. seealso::
   :doc:`../../../sales/sales/products_prices/products/variants`

.. screenshot:: ecommerce-catalog-catalog-attributes
   :menu: Website ‣ eCommerce ‣ Products ‣ (product) ‣ Attributes & Variants tab
   :shows: A product form's Attributes & Variants tab with two attributes and their values, and the eCommerce filter visibility option.
   :highlight: The attribute lines (red frame).
   :data: Attributes 'Color' and 'Size'.
   :module: website_sale
   :notes: English UI, light theme, 1440px width.

To enable attribute filtering, go to your main shop page, then open the website editor, and set
the :guilabel:`Attributes` field to :guilabel:`Left` (:ref:`side panel
<ecommerce/catalog/side-panel>`) and/or :guilabel:`Top` (:ref:`top bar
<ecommerce/catalog/top-bar>`).

.. tip::
   When attribute filtering is enabled in the top bar, customers must click the :icon:`fa-sliders`
   (:guilabel:`dropdown toggle`) button to access it.

When enabling :guilabel:`Attributes`, more options become available:

  - :guilabel:`Price Filter`: Toggle the switch to display a :guilabel:`Price Range` bar, which
    allows customers to filter products according to a specific price range by dragging adjustable
    handles.
  - :guilabel:`Product Tags Filter`: Toggle the switch to display the :guilabel:`Product Tags` on
    the shop page, and allow customers to filter products using those tags by going to the
    :guilabel:`Tags` section in the :ref:`side panel <ecommerce/catalog/side-panel>`.

.. tip::
   - If you want to use tags on your e-commerce, go to :menuselection:`eCommerce --> Product Tags`
     and click :guilabel:`New`. In the :guilabel:`Product Templates` tab of the product tags form,
     add the products to link to the given tag. You can also add product variants in the
     :guilabel:`Product Variants` tab and view a summary of all selected products in
     the :guilabel:`All Products` tab.
   - Price filtering works independently from attributes and, therefore, can be enabled on its own,
     if desired.

.. _ecommerce/catalog/attribute-options:

Attribute options for the shop
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Some options are set on the attribute itself, which you find in the list of attributes of the Sales
or Inventory configuration:

- :guilabel:`Shop range filter`: when the names of the values are numbers with an optional unit
  (for example `1.5m`), the filter shows one from-to slider instead of a checkbox per value. Use
  :guilabel:`Range unit` to accept only one unit and :guilabel:`Range step` for the step of the
  slider. Values whose name cannot be read as a number stay as checkboxes below the slider. When a
  slider is moved away from its ends, its attribute is displayed open and the :guilabel:`Clear
  Filters` link is enabled. The option is off for every attribute until you enable it.
- :guilabel:`Show variants as separate products on website`: every variant is shown as its own
  card in the shop, with the image and the price (including the extra price of the attribute
  value) of that variant. The card opens the product page with that variant selected, and the
  :guilabel:`Add to Cart` button adds that variant.
- :guilabel:`Filter shop by variant stock`: a selected value only finds the products that have a
  variant with that value in stock. Requires :guilabel:`Stock Rules of the Shop`; see
  :ref:`inventory/warehouses_storage/shop-filter-variant-stock`.
- :guilabel:`Show One Value Variant on Webshop` and :guilabel:`Product Page Visibility`: display a
  value of an attribute with a single value on the product page, or hide the attribute on the
  product page (the default value is then used).

See :doc:`the attribute documentation
</applications/inventory_and_mrp/inventory/product_management/product_attributes>` for all the
options.

.. _ecommerce/catalog/product-listing:

Product listing area
====================

You can customize the layout of the entire shop page, as well as that of :ref:`individual category
pages <ecommerce/catalog/customize-layout>`.

.. tip::
   It is also possible to customize individual :ref:`product pages <ecommerce/products/product-form>`.

.. _ecommerce/catalog/layout:

In the website editor, choose the :ref:`layout <ecommerce/catalog/sort-by-and-display-option>`, and
set the default layout to either :guilabel:`Grid` or :guilabel:`List` view.

Use the following options to further adjust the layout:

   - :guilabel:`Size`: Set the number of products displayed per page and line.
   - :guilabel:`Gap`: Define the gap between the products.
   - :guilabel:`Style`: Select :guilabel:`Default`, :guilabel:`Cards`, :guilabel:`Thumbnails`, or
     :guilabel:`Grid`.
   - :guilabel:`Image Size`: Choose the aspect ratio for the product images:
     :guilabel:`Landscape (4/3)`, :guilabel:`Default (1/1)`, :guilabel:`Portrait (4/5)`, or
     :guilabel:`Vertical (2/3)`. You can also adjust the display by changing the :guilabel:`Fill`
     options to fit your design preferences best.

Toggle the :guilabel:`Prod. Desc.` switch to display the product description below the product's
name.

.. tip::
   You can choose the size of the grid, but be aware that displaying too many products may affect
   performance and page loading speed.

In addition, you can manually change a product’s position on the shop page. To do so, go to the
main shop page, click the product, and open the website editor. In the :guilabel:`Product` section,
you can reorder the products by using the arrows. The `<<` `>>` buttons allow to move the product to
the extreme left or right, and `<` `>` allow to move it one row to the left or right.

.. tip::
   It is also possible to change the products' positions on the shop page by going to
   :menuselection:`Website --> eCommerce --> Products`, switching to the list view, and
   dragging and dropping the products within the list.

Product highlight
-----------------

You can highlight products to make them more visible on the shop page. To do so, go
to the website editor and click the product to highlight. In the :guilabel:`Product` section, you
can choose the size of the product image by clicking the grid, and you can also add a
:guilabel:`Ribbon`. This displays a banner across the product's image, such as :guilabel:`Sale`,
:guilabel:`Sold out`, :guilabel:`Out of stock` or :guilabel:`New!`.

.. screenshot:: ecommerce-catalog-catalog-product-highlighting
   :menu: (website) ‣ Shop
   :shows: The shop page with a ribbon displayed on a product card.
   :highlight: The ribbon (red frame).
   :data: Ribbon 'Sale' on one product.
   :module: website_sale
   :notes: English UI, light theme, 1440px width.

To create a new ribbon, click the green :icon:`fa-plus` (:guilabel:`Create`) icon next to the
:guilabel:`Ribbon` field. Then add a :guilabel:`Ribbon name`, define its :guilabel:`Position`,
and choose a :guilabel:`Background` and a :guilabel:`Text` label. To edit the ribbon, click the
:icon:`fa-pencil-square-o` (:guilabel:`Edit`) icon next to the :guilabel:`Ribbon` label.

.. screenshot:: ecommerce-catalog-catalog-ribbons
   :menu: Website ‣ eCommerce ‣ Product Ribbons ‣ New
   :shows: A product ribbon form with the Name, Position, Text Color and Background Color fields.
   :highlight: The Position and colour fields (red frame).
   :data: Ribbon 'Sale' in red.
   :module: website_sale
   :notes: English UI, light theme, 1440px width.

The ribbon is now available for all the eCommerce products.

Ribbons can also follow the price list tags of the products. Go to :menuselection:`Website -->
Configuration --> Settings`, enable :guilabel:`Ribbons by Price List Tags` in the :guilabel:`Shop -
Products` section, and :guilabel:`Save`. Then set a :guilabel:`Ribbon` on each price list tag. When the tags
of a product are changed on its form, the product gets the ribbon of its first tag. In the settings,
:guilabel:`Update All` does this for all products, and :guilabel:`Clean All` removes the ribbon from all
products.

.. tip::
   - There are other ways to create a new ribbon:

     - Go to :menuselection:`Website --> eCommerce --> Product Ribbons` and click :guilabel:`New`.
     - Activate the :doc:`developer mode <../../../general/developer_mode>`, access the product
       form, and under the :guilabel:`Sales` tab, change or create the ribbon in the
       :guilabel:`Ribbon` field.

   - It is also possible to add ribbons for specific :ref:`product variants
     <ecommerce/products/product-variants>`. To do so, go to :menuselection:`Website -->
     eCommerce --> Products` and select a product. Click the :guilabel:`Variants` smart button,
     choose a variant, and add a ribbon in the :guilabel:`Variant Ribbon` field of the
     :guilabel:`Sales` section.

.. _ecommerce/catalog/customize-layout:

Shop and category page design
-----------------------------

Use :doc:`building blocks <../../website/web_design/building_blocks>` to add content on the shop
and/or category page.

You can customize the top and/or bottom section of the catalog, either for the entire shop page or
for a specific category. In the latter case, the block appears *only* when filtering by that
category. To do so, move the block to the far top or bottom section to display it on the general
shop page or to the area below the category's name at the top or beneath the product list to
display it only when filtering by that specific category.

 .. screenshot:: ecommerce-catalog-catalog-header-footer
    :menu: Website ‣ eCommerce ‣ Products ‣ (shop page) ‣ Edit
    :shows: The shop page in the editor with a building block being dropped into the area above the product grid.
    :highlight: The drop target above the product grid (red frame).
    :data: Demo website 'My Website' with the eCommerce demo products.
    :module: website_sale
    :notes: English UI, light theme, 1440px width.

.. tip::
   - Adding content to an eCommerce category page helps improve the :doc:`SEO
     <../../website/structure/seo>` strategy. Using keywords linked to the products or the
     eCommerce categories can also increase organic traffic. Additionally, each category has its
     own specific URL that can be pointed to and is indexed by search engines.
   - eCommerce categories can also be added as :ref:`mega menu items
     <website/header_footer/mega-menus>` for quick access.

.. _ecommerce/catalog/additional-features:

Additional features
===================

You can access and enable additional feature buttons such as a :guilabel:`Add to cart` or
:guilabel:`Wishlist` button or a :guilabel:`Comparison list`. To do so, open the website editor,
click the desired feature buttons. All three buttons appear when hovering the mouse over
a product's image.

- :icon:`fa-shopping-cart` (:guilabel:`Add to cart`): adds a button to
  :doc:`add the product to the cart <../checkout>`;
- :icon:`fa-exchange` (:guilabel:`Compare`): adds a button to compare products based on
  their price, variant, etc.;
- :icon:`fa-heart-o` (:guilabel:`Wishlist`): adds a button to :ref:`wishlist
  <ecommerce/products/wishlists>` the product.

.. _ecommerce/catalog/smart-search:

Smart search
============

With the **Theme Prime** theme, install the *Smart Search (Theme Prime)* app to replace the standard shop
search with a fuzzy search based on PostgreSQL trigram matching, so that visitors also find products
when they make a typo, use a different word order, or type only part of a product name. Special
characters in the search term (e.g., `BUS+`) are taken into account for the ranking, and the
"did you mean" suggestion is only offered when the search itself returns nothing.

Enable it in the theme's product search configuration, with the :guilabel:`Smart search` option;
the :guilabel:`Search in description` option extends the search to the product descriptions.

What visitors searched for is recorded in the theme's search report. The searched term itself is the
default search field of that report and is available as a :guilabel:`Search Term` group-by, so the most
frequent searches — and those returning no result — can be reviewed directly.

.. note::
   The smart search uses the search widget of the **Theme Prime** theme; it has no effect on other
   themes. The trigram search needs the PostgreSQL `pg_trgm` extension to be available in the
   database — ask your hosting provider or system administrator if the option has no effect.

.. seealso::
   :doc:`Products <../products>`
