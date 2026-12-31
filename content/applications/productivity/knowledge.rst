=========
Knowledge
=========

The **Knowledge** app is the knowledge base of the database: internal users write, organize, and
share *pages* — rich-text documents that can be nested under each other and grouped into *spaces*.

.. note::
   The app uses its own rich-text editor. It is independent of the database's other content, so
   pages are edited only in the Knowledge app.

Access rights
=============

The :guilabel:`Knowledge` category of the :ref:`access rights <access-rights/users>` offers two
levels:

- :guilabel:`User`: can read all pages, create pages, and edit the pages they created.
- :guilabel:`Manager`: can additionally manage spaces, all pages, and the app's configuration.

Spaces
======

A **space** is a top-level container that groups related pages, e.g., one space per department or
per product. Managers create spaces in :menuselection:`Knowledge --> Configuration --> Spaces`:

- :guilabel:`Name` and :guilabel:`Icon`: how the space appears in the sidebar;
- :guilabel:`Slug`: the technical identifier, generated from the name;
- :guilabel:`Description`: a short explanation of what belongs in the space;
- :guilabel:`Sequence`: the order of the spaces in the sidebar.

Every page belongs to exactly one space, and a page can only be nested under a parent page of the
same space.

A new database starts with a default space named :guilabel:`General` and a page named
:guilabel:`Welcome to Knowledge`, so the sidebar is never empty. Opening the Knowledge app from the
menu goes straight to a page, ready to be edited.

Pages
=====

Go to :menuselection:`Knowledge --> Content` to open the editor. The left sidebar shows the spaces
and, inside each of them, the page tree; the selected page is displayed on the right.

Search pages
------------

The :guilabel:`Search pages` field at the top of the sidebar searches the title and the text of the
pages, ignoring accents and capital letters. The results replace the page tree and show the page
title, its space, and a short extract around the match; click a result to open the page. When
nothing matches, :guilabel:`No results` is displayed. Only the pages the user can read are found.

With the *AI* application, :menuselection:`Knowledge --> Ask` answers a question from the pages as
well (see :ref:`ai/knowledge/ask`).

Create and organize pages
-------------------------

- Click :icon:`fa-plus` :guilabel:`New page` to add a page to a space, or :guilabel:`Add child page`
  on a page to nest a new page under it.
- Drag pages in the sidebar to reorder them.
- Click the title of the page to rename it, and click :guilabel:`Add icon` to enter an emoji shown
  next to the title in the tree.

.. screenshot:: productivity-knowledge-editor
   :menu: Knowledge ‣ Content
   :shows: The Knowledge editor with the sidebar (spaces and nested page tree) on the left, a page with its icon, title and formatted body on the right, and the top bar with the favorite, lock and settings buttons.
   :data: Space "Handbook" with pages "Onboarding", "Onboarding / First week", "Processes".
   :module: knowledge
   :notes: English UI, light theme, 1440px width.

Write content
-------------

The editor toolbar offers the usual rich-text formatting:

- text styles: :guilabel:`Bold` (:command:`Ctrl` + :command:`B`), :guilabel:`Italic`
  (:command:`Ctrl` + :command:`I`), :guilabel:`Underline` (:command:`Ctrl` + :command:`U`),
  :guilabel:`Strikethrough`, and inline :guilabel:`Code`;
- structure: :guilabel:`Heading 1` to :guilabel:`Heading 3`, :guilabel:`Bullet List`,
  :guilabel:`Numbered List`, :guilabel:`Checklist`, :guilabel:`Blockquote`, :guilabel:`Callout`,
  :guilabel:`Code Block`, :guilabel:`Table`, :guilabel:`Horizontal Rule`, :guilabel:`Toggle /
  Expand` sections, and a :guilabel:`Table of Contents` generated from the headings;
- media and links: :guilabel:`Insert Link` (:command:`Ctrl` + :command:`K`), :guilabel:`Insert
  Image`, :guilabel:`Insert Video`, and :guilabel:`Insert File`.

Each time the body is saved, the page version is increased, and the page records who edited it and
when. The top bar shows the current version, and the :guilabel:`Page settings` the last editor.

.. screenshot:: productivity-knowledge-toolbar
   :menu: Knowledge ‣ Content
   :shows: The editor toolbar expanded above a page body that contains a heading, a checklist, a callout and a table.
   :highlight: The formatting toolbar (red frame).
   :module: knowledge
   :notes: English UI, light theme, crop to the toolbar and the first part of the body.

Favorites, locking, and trash
-----------------------------

- Click the :icon:`fa-star-o` :guilabel:`(star)` icon to :guilabel:`Add to favorites`. The mark is
  personal: other users do not see it.
- Click :guilabel:`Lock page` to prevent the title and the body from being modified;
  :guilabel:`Unlock page` restores editing.
- Click :guilabel:`Send to trash` to remove a page from the tree. The page is archived, not deleted.
  Managers find it with the :guilabel:`Archived` filter in :menuselection:`Knowledge -->
  Configuration --> Pages`.

Comments
--------

Select text in the body and click :guilabel:`Add Comment` to mark a passage for discussion. The
followers of the page are notified, with the selected text.

Access rights of a page
=======================

By default, a page can be opened by all users of the app. The :guilabel:`Page settings` define who can
open it and who can edit it:

- :guilabel:`Base Access` sets the level applied to every internal user: :guilabel:`Full edit`,
  :guilabel:`Read only`, or :guilabel:`No access`. A page with :guilabel:`No access` is only shown to
  its author, to the managers, and to the users and groups listed under :guilabel:`Access Rights`.
- :guilabel:`Custom Access` makes the page define its own access level. Without it, a page inherits
  the access of its parent page, together with the access rights given there.
- Under :guilabel:`Access Rights`, choose :guilabel:`User` or :guilabel:`Group` and
  :guilabel:`Read` or :guilabel:`Write`, click :guilabel:`Add`, and enter the name. These entries
  take precedence over the base access.

The author of the page, the managers, and the users with the :guilabel:`Write` right can edit it. The
base access :guilabel:`Full edit` alone does not let other users edit the page: give them the
:guilabel:`Write` right. Only the author and the managers can change the access of a page or move it
under another page.

A page that a user cannot open does not appear in the page tree, in the search, or in the AI answers,
and its link, attachments, and comments cannot be opened either.

.. important::
   Hidden pages are protected from version 18.0.1.2.0 of the *Knowledge* module. In earlier versions,
   every user of the app can open every page, whatever its settings are. Update the module before you
   store confidential information in the app.

Depending on these settings, the page belongs to one of three sections, displayed in the
:guilabel:`Page settings`:

- :guilabel:`Team`: base access set to :guilabel:`Full edit` or :guilabel:`Read only`;
- :guilabel:`Personal`: base access set to :guilabel:`No access`;
- :guilabel:`Collaborative`: at least one user or group is listed under :guilabel:`Access Rights`.

.. screenshot:: productivity-knowledge-access
   :menu: Knowledge ‣ Content
   :shows: The Page Settings dialog scrolled to the Access Rights section, with the Base Access selection, the "Custom access" checkbox and one user line with the Write permission.
   :highlight: The "Base Access" field and the access list (red frame).
   :data: Page "Salary policy" with Base Access "No access" and one group granted "Read".
   :module: knowledge
   :notes: English UI, light theme, 1440px width.

Import articles from another database
=====================================

Articles can be copied from another eYssen database into the Knowledge app. First go to
:menuselection:`Settings --> General Settings`, enable :guilabel:`Import Knowledge Articles` in the
:guilabel:`Integrations` section, and click :guilabel:`Save`. Then go to :menuselection:`Knowledge
--> Configuration --> Import` and follow the steps:

#. :guilabel:`Select Source`: choose the import source.
#. :guilabel:`Connection Settings`: enter the :guilabel:`Odoo URL`, the :guilabel:`Database`, the
   :guilabel:`Login`, and the :guilabel:`API Key / Password` of the source database. Choose a
   :guilabel:`Target Space` to import everything into one space, or enable :guilabel:`Create spaces
   from root articles` to turn each top-level article into a space. :guilabel:`Skip "Welcome"
   articles` leaves out the personal onboarding articles.
#. :guilabel:`User Mapping`: the wizard lists the authors found in the source database and matches
   them with local users where possible; complete the :guilabel:`Local User` column for the
   remaining ones.
#. :guilabel:`Importing` and :guilabel:`Done`: the wizard reports the number of
   :guilabel:`Articles Found`, :guilabel:`Articles Imported`, and :guilabel:`Errors`, together with
   an :guilabel:`Import Log`.

.. note::
   The import requires a user with API access on the source database.

.. screenshot:: productivity-knowledge-import
   :menu: Knowledge ‣ Configuration ‣ Import
   :shows: The Import Knowledge wizard on the Connection Settings step, with the Odoo URL, Database, Login and API key fields, the Target Space field and the two option checkboxes.
   :data: Source database "mycompany", target space empty.
   :module: knowledge_importer
   :notes: English UI, light theme, 1440px width, use a throw-away API key.
