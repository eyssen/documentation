====
Blog
====

**eYssen Blog** allows you to create and manage blog posts on your website to engage your audience
and build a community.

.. tip::
   If the Blog module is not yet installed, click :guilabel:`+New` on the website builder, select
   :guilabel:`Blog Post`, and click :guilabel:`Install`.

Creating a blog
===============

To create or edit a blog, go to :menuselection:`Website --> Configuration --> Blogs: Blogs`. Click
:guilabel:`New`, and enter the :guilabel:`Blog Name` and the :guilabel:`Blog Subtitle`.

The :guilabel:`Blog` menu item is added to your website's menu the first time you create a blog and
gathers all your blogs.

Adding a blog post
==================

Go to your website, click :guilabel:`+New` in the top-right corner, and select
:guilabel:`Blog Post`. In the pop-up, **select the blog** where the post should appear, write the
post's :guilabel:`Title`, and :guilabel:`Save`. You can then write the post's content and customize
the page using the website builder.

.. tip::
   - Illustrate your articles with copyright-free images from :doc:`Unsplash
     </applications/general/integrations/unsplash>`.
   - Type `/` in the text editor to format and add elements to your text.

.. important::
   Don't forget to toggle the :guilabel:`Unpublished` switch in the top-right corner to publish
   your post.

Using tags
==========

Tags let visitors filter all posts sharing the same tag. By default, they are displayed at the
bottom of posts, but can also be displayed on the blog's main page. To do so, click
:menuselection:`Edit --> Customize` and enable the :guilabel:`Sidebar`. By default, the sidebar's
:guilabel:`Tags List` is enabled.

To create a tag, go to :menuselection:`Website --> Configuration --> Blogs: Tags` and click
:guilabel:`New`. Fill in the:

- :guilabel:`Name`
- :guilabel:`Category`: tag categories let you group tags displayed on the sidebar by theme.
- :guilabel:`Used in`: to apply the tag to existing blog posts, click :guilabel:`Add a line`,
  select the posts, and click :guilabel:`Select`.

You can add and create tags directly from posts by clicking :menuselection:`Edit --> Customize` and
select the post's cover. Under :guilabel:`Tags`, click :guilabel:`Choose a record...`, and select
or create a tag.

.. screenshot:: blog-blog-create-tag
   :menu: Website ‣ Blog ‣ (post) ‣ Edit
   :shows: The blog post editing panel with the Tags field and a tag being added from its drop-down menu.
   :highlight: The Tags field (red frame).
   :data: Blog 'News', post 'Product launch', tag 'Release'.
   :module: website_blog
   :notes: English UI, light theme, 1440px width.

.. note::
   To manage tag categories, go to :menuselection:`Website --> Configuration --> Blogs: Tag
   Categories`.

Customizing blog homepages
==========================

Customize the content of blog homepages by opening a blog homepage and clicking :menuselection:`Edit
--> Customize`.

.. note::
   Settings apply to **all** blogs homepages.

:guilabel:`Top Banner`: :guilabel:`Name/Latest Post` displays the title of the latest post on the
top banner, while :guilabel:`Drop Zone for Building Blocks` removes the top banner and lets you use
any building block instead.

:guilabel:`Layout`: organizes posts as a :guilabel:`Grid` or :guilabel:`List`.

- :guilabel:`Cards`: adds a *card* effect.
- :guilabel:`Increase Readability`: improves the text's readability.

:guilabel:`Sidebar`: displays a sidebar containing an :guilabel:`About us` section.

- :guilabel:`Archives`: allows visitors to select a month and filter all posts created during that
  month.
- :guilabel:`Follow Us`: displays links to your social media networks. They can be configured using
  the Social Media building block somewhere on your website.
- :guilabel:`Tags List`: displays all tags related to a blog. Visitors can select a tag to filter
  all related posts.

:guilabel:`Posts List`: :guilabel:`Cover` displays the posts' images, and :guilabel:`No Cover` hides
them.

- :guilabel:`Author`: displays the posts' authors.
- :guilabel:`Comments/Views Stats`: displays the posts' number of comments and views.
- :guilabel:`Teaser & Tags`: displays the posts' first sentences and tags.

Customizing blog posts
======================

Customize posts by opening a blog post and clicking :menuselection:`Edit --> Customize`.

.. note::
   Settings apply to **all** posts.

:guilabel:`Layout`: :guilabel:`Title Inside Cover` displays the title inside the cover image, and
:guilabel:`Title above Cover` displays it above.

- :guilabel:`Increase Readability`: increases the text's readability.

:guilabel:`Sidebar`: displays the :guilabel:`Sidebar` and additional options:

- :guilabel:`Archive`: allows visitors to select a month and filter all posts created during that
  month.
- :guilabel:`Author`: displays the post's author and creation date.
- :guilabel:`Blog List`: displays links to all your blogs.
- :guilabel:`Share Links`: displays share buttons to several social networks.
- :guilabel:`Tags`: displays the post's tags.

:guilabel:`Breadcrumb`: displays the path to the post.

:guilabel:`Bottom`: :guilabel:`Next Article` displays the next post at the bottom, and
:guilabel:`Comments` enable visitors to comment on the post.

:guilabel:`Select To Tweet`: visitors are offered to tweet the text they select.

.. tip::
   Use :ref:`Plausible <analytics/plausible>` to keep track of the traffic on your blog.

.. _blog/subscribers:

Emailing new posts to subscribers
=================================

Visitors who click the :guilabel:`Subscribe` button of a blog become its subscribers. When you publish
a post, every subscriber receives an email about it.

The email
---------

The email is built from the :guilabel:`Blog: New Post` email template, so it is listed with the
other email templates and the next publication uses the text you edit there. It is sent in a card
layout and contains:

- the logo of the blog at the top: the :guilabel:`Logo` set on the blog, otherwise the logo of the
  website, otherwise the logo of the company (a default placeholder logo is never used);
- the name of the blog, the title and the subtitle of the post;
- the optional :guilabel:`Email introduction` of the post, shown under the subtitle. Fill it in on
  the post's form, under :menuselection:`Website --> Site --> Content --> Blog Posts`; leave it empty to send
  the subtitle only;
- a :guilabel:`Read the post` button;
- an :guilabel:`Unsubscribe from this blog` link.

To choose who sends the email, open the blog (:menuselection:`Website --> Configuration --> Blog
--> Blogs`) and fill in :guilabel:`Email From` with one address, optionally with a display name
(for example `News <news@example.com>`). If the field is empty, the email is sent in the name of the
user who publishes the post. The sender needs a valid email address.

.. screenshot:: blog-blog-email-settings
   :menu: Website ‣ Configuration ‣ Blog ‣ Blogs ‣ (blog)
   :shows: A blog form with Blog Name, Blog Subtitle, Email From and Logo filled in, and the Subscribers smart button.
   :highlight: The Email From and Logo fields and the Subscribers button (red frames).
   :data: Blog "News" with Email From "News <news@example.com>".
   :notes: English UI, light theme, 1440px width.

Language of the email
---------------------

A subscription made on the website remembers the language of the page the visitor was on, and the
email is sent in that language (the language of the contact does not change). One publication
therefore sends one email per language. Subscribers without a language, for example those
added in the backend before this setting existed, receive the email in the language used by the
person who publishes the post.

Managing subscribers
--------------------

The blog list shows the number of :guilabel:`Subscribers` of each blog. On the blog form, click the
:guilabel:`Subscribers` smart button to open the list of subscribers (visible to website
designers).

- To add a subscriber, click :guilabel:`New` and either pick a :guilabel:`Contact`, or type a name
  and an email address; a contact is created if none exists for that address.
- The :guilabel:`Language` of a line can be changed at any time. If you add a line without a
  language, the language of the contact is used, then the default language of the website.
- To unsubscribe someone, remove the line. The contact itself stays in the address book. The name
  and the email address of an existing line are edited on the contact form.

Unsubscribing
-------------

The :guilabel:`Unsubscribe from this blog` link in the email, and the :guilabel:`Unsubscribe` button on
the website, open a page that asks :guilabel:`Why are you unsubscribing?`. The visitor stays subscribed
until they send a note; a note is required. The notes are listed under :menuselection:`Website -->
Configuration --> Blog --> Unsubscribe feedback`.

Following the emails
--------------------

An email counts as sent only once the mail server has accepted it. :menuselection:`Website -->
Configuration --> Blog --> Post notices` lists every email with its recipient, the :guilabel:`Sent
On`, :guilabel:`Opened On` and :guilabel:`Clicked On` dates, its status (it can be filtered by
:guilabel:`Sent`, :guilabel:`Opened`, :guilabel:`Clicked` and :guilabel:`Error`) and, in the form,
the links that were clicked.

On a blog post, a banner shows how many emails were sent, and the :guilabel:`Opened` and
:guilabel:`Clicked` buttons show the percentage of the sent emails that were opened and clicked, the
same way as for a mailing. The list of blog posts has the optional columns :guilabel:`Sent`,
:guilabel:`Opened` and :guilabel:`Clicked`, and a :guilabel:`Recipients` button on each line.

.. _blog/seo:

SEO of tag pages
================

To improve how search engines see the tag pages of your blogs, go to :menuselection:`Website -->
Configuration --> Settings`, enable :guilabel:`Blog Tags in the Sitemap` in the :guilabel:`Blog` section,
and :guilabel:`Save`. This changes the following:

- **Sitemap**: the tag pages are added to :ref:`/sitemap.xml <website/seo/sitemap>`, for the tags
  that have a :guilabel:`Meta Title` set and are used on published posts. The `/feed` addresses and
  `/website/info` are left out of the sitemap, but remain reachable.
- **Localized tag addresses**: in a language other than the default one, the tag page is served with
  the tag name of that language in its address. The `hreflang` tags list the address of the tag page
  in each language of the website, with the tag name translated (see :ref:`Hreflang HTML tags
  <website/seo/hreflang>`).
- **Redirects**: opening a tag page with the tag name of another language (or an outdated one), for
  example `/hu/blog/tag/<english-name>`, redirects to the right address with **one** permanent
  (301) redirect that keeps the language prefix. The same applies when the blog name in the address
  is wrong as well.

.. note::
   Tag pages with several tags at once (e.g., `/tag/a,b`) keep the standard behavior.

.. _blog/index-seo:

SEO of the blog index
=====================

The page that lists all blogs (`/blog`) can have its own title and description for search engines
and social networks, separately for each website and language. Go to :menuselection:`Website -->
Configuration --> Settings`, enable :guilabel:`Meta Data of the Blog Page` in the :guilabel:`Blog` section,
and :guilabel:`Save`. Then open the website form
(:menuselection:`Website --> Configuration --> Websites`, in :doc:`developer mode
</applications/general/developer_mode>`), select the website, and fill in the :guilabel:`Blog Index
SEO` tab:

- :guilabel:`Blog Index Meta Title`: the full title of the page. It is used as written, so include
  the name of the website yourself (for example `AI blog: news and guides | My Website`). If empty,
  the standard title is kept.
- :guilabel:`Blog Index Meta Description`: the description of the page. If empty, the page has none.

The values also fill the title and description used when the page is shared on social networks. They
apply to the list of all blogs and its further pages, not to a single blog, a tag, a search or a
date filter. SEO values saved on the page itself with the :guilabel:`Optimize SEO` dialog take
precedence.

.. _blog/contents-landing:

Contents landing page
=====================

By default, a blog's landing page lists the posts in reverse chronological order, which suits news
but not reference content such as a handbook or a knowledge base. That list can be replaced with a
generated table of contents.

Go to :menuselection:`Website --> Configuration --> Settings`, enable :guilabel:`Table of Contents of a
Blog` in the :guilabel:`Blog` section, and :guilabel:`Save`. Then enable it per blog under :menuselection:`Website --> Configuration --> Blog --> Blogs`, with the
:guilabel:`Contents Landing` option. The blog
header designed in the website editor stays above the generated tree. The other options are:

- :guilabel:`Contents Sort` and :guilabel:`Contents Sort Direction`: the order of the posts within
  a section — by :guilabel:`Title`, :guilabel:`Publishing date`, :guilabel:`Created on`,
  :guilabel:`Last Updated on`, :guilabel:`Published Date` or by internal :guilabel:`ID`, ascending
  or descending.
- :guilabel:`Show Teaser`: shows each post's teaser or subtitle under its title.
- :guilabel:`Grouping Levels`: the tag categories used as nested grouping levels, in order. With
  the category *Chapter* as the first level and *Section* as the second, the contents page is
  grouped into chapters and, inside them, into sections. Leave it empty to simply list every
  published post in the sort order.
- :guilabel:`Section Order`: the order of the sections on the page, set by dragging. This writes
  the sequence of the corresponding tags.

.. screenshot:: blog-blog-contents-landing-settings
   :menu: Website ‣ Configuration ‣ Blog ‣ Blogs ‣ (blog)
   :shows: A blog record with the Contents Landing option enabled, the Contents Sort and sort direction fields, the Show Teaser option, the Grouping Levels list and the Section Order list.
   :highlight: The Contents Landing option and the Grouping Levels list (red frame).
   :data: Blog "Handbook" grouped by the tag categories "Chapter" and "Section".
   :module: website_blog_contents
   :notes: English UI, light theme, 1440px width.

.. screenshot:: blog-blog-contents-landing-page
   :menu: (website) ‣ Blog
   :shows: The generated contents landing page of a blog, with the chapters as headings, the sections under them and the post titles as links.
   :highlight: One chapter with its sections (red frame).
   :data: Blog "Handbook" with three chapters and about a dozen posts.
   :module: website_blog_contents
   :notes: English UI, light theme, 1440px width.

.. note::
   Only published posts appear on the contents page, and posts scheduled for a future date are left
   out until their publishing date.
