================================
Search Engine Optimization (SEO)
================================

Search Engine Optimization, often abbreviated as SEO, is a digital marketing strategy to improve a
website's visibility and ranking in search engine results (e.g., in Google). It involves optimizing
various elements on your website, including its content, social sharing, URLs, images, and page
speed.

.. note::
   - eYssen provides several modules to help you build your website content, such as
     :doc:`eCommerce <../../ecommerce>`, :doc:`Blog <../../blog>`, :doc:`eLearning
     <../../elearning>`, and :doc:`Forum <../../forum>`.
   - All eYssen :doc:`themes <../web_design/themes>` rely on the CSS Framework `Bootstrap
     <https://getbootstrap.com/>`_ to render efficiently according to the device: desktop, tablet,
     or mobile, which positively impacts ranking in search engines.

.. seealso::
   `Magic Sheet - Optimize your website [PDF]
   <https://drive.google.com/drive/folders/1Ywip4tWF2DPkcBaEbeXJxIZg2CjkwKgb>`_

Content optimization
====================

To optimize a webpage's SEO, access the page, then go to :menuselection:`Website --> Site -->
Optimize SEO`.

.. screenshot:: website-seo-optimize-seo
   :menu: Website ‣ (page) ‣ Optimize SEO
   :shows: The Optimize SEO dialog with the Title, Description, Keywords and the search result preview.
   :highlight: The Title and Description fields (red frame).
   :data: Page 'About us' with a filled-in title and description.
   :module: website
   :notes: English UI, light theme, 1440px width.

.. note::
   If you change the title of a blog post or the name of a product, the link to the related webpage
   is automatically updated. The old link still functions as eYssen creates a
   :ref:`301 redirect <website/pages/URL-redirection>`, maintaining the SEO.

Keywords and Meta tags
----------------------

There are two types of keywords in SEO, which serve different purposes.

In-text keywords
~~~~~~~~~~~~~~~~

In-text keywords appear naturally throughout a page’s visible content (titles, headings, and body
text) and help search engines determine the topic and relevance of the page. These keywords have a
real impact on ranking. They cannot be edited in the :guilabel:`optimize SEO` pop-up.

.. important::
   It is strongly recommended to only use one H1 title per page for SEO.

Meta tags and meta keywords
~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Meta tags** are HTML elements that provide information about a webpage to search engines and
website visitors. They play a crucial role in SEO by helping search engines understand the content
and context of a webpage and attract visitors with appealing content. They can be edited in the
:guilabel:`optimize SEO` pop-up. There are two types of meta tags in eYssen:

- :guilabel:`Title` tags specify a webpage's title and are displayed as a clickable link in search
  engine results. They should be concise, descriptive, and relevant to the page's content. You can
  update the title tag of your webpage or keep it empty to use the default value based on the page’s
  content.

- :guilabel:`Description` tags summarize the webpage's content, often displayed in search engine
  results below the title. They are used to encourage the user to visit the page. You can update
  the description tag of your webpage or keep it empty to use the default value based on the page’s
  content.

.. note::
   The :guilabel:`Preview` card displays how the title and description tags should appear in search
   results. It also includes the URL of your page.

**Meta keywords** are placed in a hidden HTML tag `<meta name="keywords">`. Once used to describe a
page’s topic, this tag is now ignored by major search engines and has little or no impact on SEO.
To edit :guilabel:`Keywords`, enter the keywords you consider essential in this field and click
:guilabel:`Add` to see how they are used at different levels in your content (H1, H2, page title,
page description, page content) and the related searches in Google. The tool also suggests relevant
keywords.

Images
------

The size of images has a significant impact on page speed, which is an essential criterion for
search engines to optimize SEO ranking.

.. tip::
   Compare how your website ranks using `Google Page Speed <https://pagespeed.web.dev/?utm_source=psi&utm_medium=redirect>`_
   or `Pingdom Website Speed Test <https://tools.pingdom.com/>`_.

eYssen automatically compresses uploaded images and converts them to `Webp`. With this file format,
photos are smaller, which increases the page loading speed and, therefore, gives a better ranking in
SEO. All images used in the built-in :doc:`themes <../web_design/themes>` are also compressed by
default. If you are using a third-party theme, it may provide images that are not compressed
efficiently.

**To modify an image** from your website, select the image, click :guilabel:`Edit`, then go to the
:guilabel:`Customize` tab, and adapt the :guilabel:`Format` in the :guilabel:`Image` section.

.. important::
   Alt tags are used to provide context to what an image is displaying, informing search engine
   crawlers and allowing them to index an image correctly. Adding alt tags keywords in the
   :guilabel:`Description` field is essential from an SEO perspective. This description is added to
   the HTML code of your image, and it is shown when the image cannot be displayed.

Image for social share
~~~~~~~~~~~~~~~~~~~~~~

When you share your page on social media, your website logo is selected by default, but you can
search the :doc:`Unsplash image library <../../../general/integrations/unsplash>` or upload any
other image by clicking the :icon:`fa-upload` :guilabel:`(upload)` button.

.. tip::
   You can set a default social share image. Go to :menuselection:`Website --> Configuration --> Settings`
   in the :guilabel:`SEO`section and tick the :guilabel:`Default Social Share Image` checkbox.

.. note::
   - The :guilabel:`Social Preview` card displays how the page's information would appear when
     shared.

Indexation
==========

Website indexation is the process by which search engines, such as Google, discover, analyze, and
store information about a website's content in their database. Search engine bots, known as crawlers
or spiders, visit web pages and follow links to collect data, including text, images, and other
media. The purpose of indexation is to make a website's content searchable and discoverable to
users. Without being indexed, a website or a specific page on that site will not appear in search
engine results, regardless of how relevant or well-designed it is. Indexation is a fundamental step
in :abbr:`SEO (Search Engine Optimization)`, serving as the foundation for a website's visibility
and organic traffic.

.. note::
   **When you first create your website on eYssen, it will not appear directly in search engine
   results.** Search engines need time to crawl and index it, which can take anywhere from a few
   days to several weeks. For Google, you can use the :doc:`Search Console <../configuration/google_search_console>`
   and request indexing for specific URLs, though this does not guarantee faster results.
   If you have an existing website and are migrating, your previous website may still appear instead
   of the new one during that timeframe.

SEO impact when migrating your existing website to eYssen
---------------------------------------------------------

In most cases, migrating to eYssen will not negatively impact your SEO. While no platform can
guarantee that rankings will remain unchanged, follow these best practices to significantly reduce
the risk.

- Keep your existing content.

- Implement :ref:`redirects <website/pages/URL-redirection>` from old URLs to their new counterparts.

- Monitor traffic and indexation to make sure that everything is going well, using :doc:`../configuration/google_search_console`.

By doing this, you help search engines reindex your site and maintain your visibility in search
results.

.. note::
   It is normal to experience a traffic decrease in the first days.

.. tip::
   The :doc:`website import </applications/productivity/ai/website/import>` keeps the original
   addresses where it can and creates the 301 redirects for the others.

Prevent a page from being indexed
---------------------------------

To effectively prevent a page from appearing in search engine results, use one of the following
methods:

 - **noindex tag:** Access the page's :ref:`properties <website/pages/page_properties>` and toggle
   the :guilabel:`Indexed` switch off.

   .. note::
      This option is not yet available for :ref:`dynamic pages <website/pages/page_type>`.

 - **404 or 403:** Configure the page to return a 404 (Not Found) or 403 (Forbidden) HTTP status
   code. These codes signal to search engines that the page does not exist or is inaccessible,
   leading to its eventual removal from the index.

    - **404:** :ref:`Configure a 404 redirection. <website/pages/URL-redirection>`
    - **403:** Access the page's :ref:`properties <website/pages/page_properties>`
      and toggle the :guilabel:`Visibility` switch off or :ref:`unpublish the page <website/pages/un-publish-page>`.

 - **Google Search Console:** Use Google Search Console to request the removal of specific URLs from
   Google's index.

.. seealso::
   - :doc:`../configuration/google_search_console`
   - :doc:`pages`

Prevent a website from being indexed
------------------------------------

To prevent a website from appearing in search engine results, go to
:menuselection:`Configuration --> Settings`, then in the :guilabel:`Website Info` section, add a
random value in the :guilabel:`Domain` field. Doing so automatically inserts the following tag into
the page source:

.. code-block:: html

       <meta name="robots" content="noindex"/>

This tag instructs search engines not to index the site. After applying the change, it may take
several days or weeks for search engines to update their results and remove the website.

.. example::
   This can be used to prevent websites from test databases from appearing in search results.

.. _website/seo/sitemap:

Sitemap
=======

The sitemap points out website pages and their relation to each other to search engine crawlers.
eYssen generates a `/sitemap.xml` file, including all URLs. For performance reasons, this file is
cached and updated every 12 hours.

.. note::
   If your website has a lot of pages, eYssen automatically creates a Sitemap Index file, respecting
   the `sitemaps.org protocol <http://www.sitemaps.org/protocol.html>`_, grouping sitemap URLs in
   45000 chunks per file.

Every sitemap entry has three attributes that are computed automatically:

- `<loc>`: the URL of a page.
- `<lastmod>`: last modification date of the resource, computed automatically based on the related
  object. For a page related to a product, this could be the last modification date of the product
  or the page.
- `<priority>`: apps may implement their priority algorithm based on their content (for example,
  a forum might assign a priority based on the number of votes on a specific post). The priority of
  a static page is defined by its priority field, which is normalized (16 is the default).

.. tip::
   To prevent pages from appearing in a sitemap, go to :menuselection:`Site --> Properties`, and
   toggle off the :guilabel:`Indexed` feature.

     .. screenshot:: website-seo-page-properties
        :menu: Website ‣ Site ‣ Pages ‣ (page) ‣ Properties
        :shows: The page properties dialog with the Indexed option toggled off, so the page is excluded from the sitemap.
        :highlight: The Indexed option (red frame).
        :data: Page 'Thank you' excluded from the sitemap.
        :module: website
        :notes: English UI, light theme, 1440px width.

.. _website/seo/multilingual-sitemap:

Multilingual sitemap
--------------------

By default, the sitemap lists the pages in the default language of the website. To list every language,
go to :menuselection:`Website --> Configuration --> Settings`, enable :guilabel:`Multilingual Sitemap` in
the :guilabel:`SEO` section, and :guilabel:`Save`. The sitemap then contains the address of each page in
every language of the website, together with links to its other language versions (`hreflang` and
`x-default`). Addresses that redirect to another page are left out. The setting applies to the selected
website, and the cached sitemap is renewed when it is changed.

.. _website/seo/shop-sitemap:

Shop pages in the sitemap
-------------------------

If you keep the shop out of search results (for example with a `noindex` tag), you can also leave it
out of the sitemap. Go to :menuselection:`Website --> Configuration --> Settings`, enable :guilabel:`Shop
outside the Sitemap` in the :guilabel:`Shop - Products` section, and :guilabel:`Save`. Then open the website
form (:menuselection:`Website --> Configuration --> Websites`,
in :doc:`developer mode </applications/general/developer_mode>`), select the website, and enable
:guilabel:`Exclude Shop from Sitemap` (next to :guilabel:`Domain`). The `/shop` page and the shop
category pages (`/shop/category/...`) are then no longer listed in `/sitemap.xml`. The product pages
stay listed. The option applies to this website only.

robots.txt
==========

A `robots.txt` file instructs search engine crawlers which parts of a website they are permitted to
access. Its primary purpose is to:

 - **Prevent overloading the website:** By guiding crawlers away from certain sections, robots.txt
   helps manage server load.
 - **Control access to resources and detailed descriptions:** It can prevent crawlers from accessing
   media files (images, videos), CSS stylesheets, and JavaScript files, and from reading the content
   (text) of specific pages.

When indexing your website, search engines first look at the robots.txt file. eYssen automatically
creates one robot.txt file available on `mydatabase.example.com/robots.txt`.

.. note::
   Reputable bots adhere to robots.txt; others may require blocking via
   :ref:`Cloudflare <domain-name/naked/cloudflare>` on your custom domain.

Edit robots.txt
---------------

By editing a robots.txt file, you can control which site pages are accessible to search engine
crawlers. To add custom instructions to the file, go to :menuselection:`Website --> Configuration
--> Settings`, scroll down to the :guilabel:`SEO` section, and click :guilabel:`Edit robots.txt`.

.. example::
   If you do not want robots to crawl the `/about-us` page of your site, you can edit the
   robots.txt file to add `Disallow: /about-us`.

.. important::
   While `robots.txt` prevents content from being crawled, **it does not guarantee that a page
   will not be indexed**. A page can still appear in search results if it is linked to from other
   crawled pages (indexed by "reference"). Google generally does not recommend using robots.txt to
   block webpages that you wish to keep out of search results entirely.

Advanced features
=================

Structured data markup
----------------------

Structured data markup is used to generate rich snippets in search engine results. It is a way for
websites to send structured data to search engine crawlers, helping them understand your content and
create well-presented search results.

By default, Google supports many `rich snippets <https://developers.google.com/search/blog/2009/05/introducing-rich-snippets>`_
for content types, including Reviews, People, Products, Businesses, Events, and Organizations.

Microdata is a set of tags, introduced with HTML5, that help search engines better understand your
content and display it in a relevant way. eYssen implements microdata as defined in the schema.org
`specification <https://schema.org/docs/gs.html>`_ for events, eCommerce products, forum posts, and
contact addresses. This allows your product pages to be displayed in Google using extra information
like the price and rating of a product:

.. image:: seo/rich-snippet.png
   :alt: snippets in search engine results

.. seealso::
   :doc:`/applications/productivity/ai/website/seo` for AI-written titles and descriptions, the SEO
   audit, structured data (JSON-LD) for the organisation and FAQ blocks, and ``/llms.txt``.

.. _website/seo/jsonld:

Structured data of the website (JSON-LD)
----------------------------------------

Besides microdata, every page of your website can carry structured data in the JSON-LD format that
describes your organization. Go to :menuselection:`Website --> Configuration --> Settings`, enable
:guilabel:`Structured Data (Schema.org)` in the :guilabel:`Blog` section, and :guilabel:`Save`. The data
are set on the website form (:menuselection:`Website --> Configuration
--> Websites`, in :doc:`developer mode </applications/general/developer_mode>`), on the :guilabel:`Structured
Data` tab.

Under :guilabel:`Organization`:

- :guilabel:`Structured Data (JSON-LD)`: turns the structured data of the website on or off. It is
  on by default.
- :guilabel:`Organization Name`: the name of the organization. If empty, the website name is used.
- :guilabel:`Organization Description`: a short description, translatable per language.
- :guilabel:`Organization E-mail` and :guilabel:`Organization Phone`: contact data. If empty, the
  e-mail address and phone number of the company are used.
- :guilabel:`Profiles (sameAs)`: one address per line for your profiles on other sites (LinkedIn, X,
  GitHub, and so on). The social network links of the website are added automatically.
- :guilabel:`FAQPage from FAQ blocks`: builds question and answer data from the FAQ blocks of a page
  (accordion, details or FAQ blocks), unless the page already contains its own FAQ data.

Under :guilabel:`Main Entity` you can describe what the website offers:

- :guilabel:`Main Entity`: :guilabel:`None`, :guilabel:`SoftwareApplication` or
  :guilabel:`Service`.
- :guilabel:`Main Entity Pages`: the paths, separated by commas and without the language prefix,
  where the entity is published (for example `/, /pricing`). The default is `/`.
- :guilabel:`Entity Name`, :guilabel:`Entity Description` and :guilabel:`Category / Service Type`:
  translatable. If the name is empty, the organization name is used. For a software application the
  category is the application category (for example `BusinessApplication`); for a service it is the
  service type.
- :guilabel:`Offer Price`, :guilabel:`Offer Currency` and :guilabel:`Offer Page`: if you enter a
  price (for example `0` or `29.00`), the entity also states an offer. The offer page is the path or
  address of your pricing page.

Every page also states the website itself. Blog posts additionally carry the data of the post
(title, dates, author, image) and a breadcrumb trail. Only information that visitors can already
see is published.

.. seealso::
   The AI website assistant has its own :guilabel:`Structured data` setting. See
   :doc:`/applications/productivity/ai/website/seo`.

.. _website/seo/llms-txt:

llms.txt
--------

The `llms.txt` file is a text file in Markdown for AI assistants and search tools. To write one, go to
:menuselection:`Website --> Configuration --> Settings`, enable :guilabel:`llms.txt` in the :guilabel:`SEO`
section, and :guilabel:`Save`. On the website form, the :guilabel:`llms.txt` tab holds two texts that your website serves exactly as you write
them, for all languages in one file:

- :guilabel:`llms.txt`: served at `/llms.txt`.
- :guilabel:`llms-full.txt`: served at `/llms-full.txt`.

If a text is empty, the address answers with a "not found" page. The files are marked `noindex`, so
search engines do not list them. When the AI website assistant publishes its own `/llms.txt`, the
text you enter here takes precedence at `/llms.txt`; if it is empty, the generated file is served.

.. _website/seo/hreflang:

Hreflang HTML tags
------------------

eYssen automatically includes `hreflang` and `x-default` tags in the code of your website's
multilingual pages. These HTML attributes are crucial in informing search engines about a specific
page's language and geographical targeting.

The tags are generated for each request, so the variant shown to a search engine is always the right
one for the URL it requested:

- On the canonical URL of a page, the `hreflang` and `x-default` tags point to every language
  version of the page.
- On a URL with a query string (e.g., `?utm_source=...` or `?gclid=...`), the page is not the
  canonical URL, and the `hreflang` block is omitted.
- The `noindex` robots tag that depends on the requested domain (added when the request does not
  come from the website's indexable domain) is only rendered for that domain.


.. _website/seo/blog-tags:

Blog tags
~~~~~~~~~

With :guilabel:`Blog Tags in the Sitemap` enabled in the Website settings, the tag pages of the blog
(`/blog/<blog>/tag/<tag>`) also get the slug of the tag translated into each language in the `hreflang`
and canonical URLs. For example, the Hungarian version of a tag page links to the English page with
the English tag slug, and the English page links back to the Hungarian tag slug. See :ref:`Blog SEO
<blog/seo>` for the redirects applied when the address contains a wrong slug.

.. seealso::
   :doc:`../configuration/translate`
