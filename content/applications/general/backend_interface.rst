=================
Backend interface
=================

The back end (the interface used by internal users) can be adapted to the company and to the habits
of each user. This page describes what the backend theme and the related options add for the users,
and how an administrator can adapt the appearance to the company.

.. _backend-interface/theme:

eYssen backend theme
====================

The *backend theme* adds an application bar, a search in the menus, a dark mode, and the colors of
the company to the back end.

.. note::
   The theme is installed automatically on every new database. On an existing database, go to
   :menuselection:`Settings --> General Settings`, enable :guilabel:`Backend Theme` in the
   :guilabel:`Companies` section, and click :guilabel:`Save`.

With the theme, three more options appear under :guilabel:`Backend Theme` in the same section. Each
one is switched on separately, for all internal users:

- :guilabel:`Remember Column Widths`: see :ref:`backend-interface/column-width`;
- :guilabel:`Chatter Tools`: see :ref:`discuss/chatter-tools`;
- :guilabel:`Full Size Dialogs`: see :ref:`backend-interface/dialog-size`.

Home menu
---------

Click the home menu icon (the colorful grid of squares), in the top-left corner, or press :kbd:`Alt`
+ :kbd:`H`, to open the home menu: a panel showing the icon and the name of every application the
user has access to. Click an application to open it, or click outside the icons to close the panel.

A search field is displayed at the top of the home menu and is ready for typing as soon as the menu
opens: start typing, wherever the cursor is, to list, live, the matching applications and the menu
items of all applications (with their path, e.g., *Sales / Orders / Quotations*). Use the
:kbd:`Up` and :kbd:`Down` arrow keys to move through the results, and press :kbd:`Enter` to open the
highlighted one. The first press of :kbd:`Esc` clears the search, the next one closes the home menu.

.. screenshot:: general-backend-interface-home-menu-search
   :menu: Home menu
   :shows: The home menu open with the search field at the top, the text "quo" typed, and the list of matching applications and menu items below it, with the first result highlighted.
   :highlight: The search field and the first result (red frames).
   :data: Demo company "YourCompany HU", Sales app installed.
   :notes: English UI, dark theme, 1440px width, full window.

The eYssen logo is displayed in the middle of the navigation bar. It disappears when the menus of
the current application or the icons on the right of the bar need the room.

Apps bar
--------

The apps bar is a permanent shortcut bar listing the applications, so that the user can switch
from one application to another with a single click, without opening the home menu. The current
application is highlighted.

Each user chooses where the apps bar is displayed: click the profile avatar in the top-right
corner, select :guilabel:`Preferences`, and set the :guilabel:`Appsbar Position` field to one of
the following values:

- :guilabel:`Bottom Dock` (default): a floating dock centered at the bottom of the screen. Hover
  over an icon to enlarge it and display the name of the application. The dock hides itself while
  the home menu is open;
- :guilabel:`Left Small`: a narrow vertical bar on the left, with icons only;
- :guilabel:`Left Large`: a wide vertical bar on the left, with the icon and the name of each
  application, and the company's apps bar image at the bottom;
- :guilabel:`Right Small` and :guilabel:`Right Large`: the same two bars, on the right of the
  screen;
- :guilabel:`Invisible`: no apps bar.

Reload the page to apply the change.

.. note::
   - If the :guilabel:`Bottom Dock` is wider than the window, it is replaced by a single button
     (the grid of squares) in the bottom corner, which opens the home menu.
   - On tablets, the large bars shrink to the icons. On mobile phones, the large bars and the dock
     are hidden, and the applications are reached with the home menu button of the navigation bar.
   - The apps bar is not displayed around the website when it is opened for preview or edition.

.. screenshot:: general-backend-interface-appsbar-positions
   :menu: Avatar ‣ Preferences
   :shows: The Preferences dialog with the "Appsbar Position" selection open (Invisible, Bottom Dock, Left Small, Left Large, Right Small, Right Large) and, underneath, the "Color Scheme", "Dialog Size" and "Chatter Placement" fields ("Full Size Dialogs" and "Chatter Tools" are enabled in the settings).
   :highlight: The "Appsbar Position" field (red frame).
   :module: web_backend_theme
   :notes: English UI, light theme, crop to the dialog.

.. screenshot:: general-backend-interface-left-large
   :menu: Sales ‣ Orders ‣ Quotations
   :shows: The quotations list with the apps bar in "Left Large" position: application icons and names on the left, the current application highlighted, and the company image at the bottom of the bar.
   :highlight: The apps bar (red frame).
   :data: Demo company "YourCompany HU" with a company logo used as apps bar image.
   :module: web_backend_theme
   :notes: English UI, light theme, 1440px width, full window.

Company appearance
------------------

To adapt the theme to the company, go to :menuselection:`Settings --> General Settings`, and scroll
down to the :guilabel:`Companies` section:

- :guilabel:`Browser Icon`: upload the icon displayed on the browser tab while working in the back
  end. The setting is company-specific, and is available without the theme. The website has its own
  icon.
- :guilabel:`Backend Theme Appearance`: upload the :guilabel:`Appsbar Image`, displayed at the
  bottom of the apps bar in the :guilabel:`Left Large` and :guilabel:`Right Large` positions. The
  setting is company-specific; when the theme is installed, the image of each company is initialized
  with the eYssen logo.
- :guilabel:`Backend Theme Colors`: pick the :guilabel:`Brand`, :guilabel:`Primary`,
  :guilabel:`Success`, :guilabel:`Info`, :guilabel:`Warning`, and :guilabel:`Danger` colors. The
  brand color replaces the standard brand color (e.g., in the navigation bar), the primary color is
  used for the main buttons and the links, and the four others for the corresponding badges, alerts,
  and buttons. By default, the brand color is a dark ink color (`#111827`) and the primary color is
  a deep blue (`#093f7d`).

Click :guilabel:`Save`. The style sheets of the back end are regenerated with the new colors, and
the page reloads.

.. note::
   - The colors are stored on the company, but they are applied to the whole database: the colors
     saved last are the ones in use for all companies.
   - On a new database, the colors of the email layout (:guilabel:`Document Layout`) are also set
     to the theme: ink for the header, deep blue for the buttons. They can be changed afterwards
     in the same settings.

.. screenshot:: general-backend-interface-theme-settings
   :menu: Settings ‣ General Settings ‣ Companies section
   :shows: The "Browser Icon" setting, the ticked "Backend Theme" option, the "Backend Theme Appearance" setting with the Appsbar Image, the "Backend Theme Colors" setting with the six color pickers, and the "Remember Column Widths", "Chatter Tools" and "Full Size Dialogs" options.
   :highlight: The "Backend Theme Appearance" and "Backend Theme Colors" settings (red frames).
   :module: web_backend_theme
   :notes: English UI, light theme, 1440px width, crop to the Companies section.

.. _backend-interface/color-scheme:

Color scheme (dark mode)
------------------------

The back end comes in a light and a dark version. Each user chooses their own:

- click the color scheme button in the top bar (its tooltip reads :guilabel:`Switch to dark mode`)
  to switch to the dark version, and the same button (:guilabel:`Switch to light mode`) to return to
  the light one. The page reloads to apply the change;
- or click the profile avatar, select :guilabel:`Preferences`, and set the :guilabel:`Color Scheme`
  field to :guilabel:`Light`, :guilabel:`Dark`, or :guilabel:`System`. With :guilabel:`System`, the
  back end follows the light or dark setting of the operating system or the browser.

The choice is stored on the user, so it follows them from one computer to the other. When the theme
is installed on a database, the light version is set for all the existing users and is the default
for the new users.

The dark version also covers the dashboards and spreadsheets, the manual reconciliation tools, the
bill of materials selector, the knowledge editor, the pop-ups of the HTML editor (command menu,
table picker, link pop-up), the tooltips and the calendar colors. The body of an email template is
displayed on a light "paper", so that the text and the colors of the message stay readable, as the
recipient will see them.

.. note::
   The theme only styles the back end (the web client opened at :guilabel:`/odoo`). The website,
   the customer portal and the PDF reports always keep their own, light appearance, and are not
   affected by the theme colors nor by the color scheme. The :ref:`login page and the database
   manager <backend-interface/login>` have their own dark design.

.. screenshot:: general-backend-interface-dark-mode
   :menu: Sales ‣ Orders ‣ Quotations
   :shows: The quotations list in dark mode, with the top bar showing the "Switch to light mode" button.
   :highlight: The color scheme button in the top bar (red frame).
   :data: Demo company "YourCompany HU".
   :module: web_backend_theme
   :notes: English UI, dark theme, 1440px width, full window.

.. _backend-interface/login:

Login page and database manager
-------------------------------

The login page and the database manager (the screen listing the databases of the server, with the
buttons to create, duplicate, back up, restore, and delete a database) use a dark design with the
eYssen logo, whatever the color scheme chosen by the users. On a database with the website, the
login page is the one of the website and keeps the design of the website.

.. screenshot:: general-backend-interface-login
   :menu: /web/login
   :shows: The login page with the dark background, the eYssen logo above the card, the login and password fields and the Log in button.
   :highlight: The whole login card (red frame).
   :notes: English UI, 1440px width, database without the website.

.. _backend-interface/dialog-size:

Dialog size
===========

Pop-up windows (dialogs) can be displayed in the full size of the window. To let the users do it, go
to :menuselection:`Settings --> General Settings`, enable :guilabel:`Full Size Dialogs` in the
:guilabel:`Companies` section, and click :guilabel:`Save`. The option requires the :ref:`backend
theme <backend-interface/theme>`. Then:

- click the :icon:`fa-expand` :guilabel:`(Full size)` icon in the header of a dialog to enlarge it
  to the whole window, and the :icon:`fa-compress` icon, at the same place, to restore it. On
  dialogs that can also open their record in the main window, the button for that shows the
  :icon:`fa-external-link` icon;
- to choose the size all dialogs start with, click the profile avatar, select
  :guilabel:`Preferences`, and set :guilabel:`Dialog Size` to :guilabel:`Normal` (default) or
  :guilabel:`Full size`.

.. _backend-interface/column-width:

Column widths in list views
===========================

The width given to a column of a list view can be remembered. Go to :menuselection:`Settings -->
General Settings`, enable :guilabel:`Remember Column Widths` in the :guilabel:`Companies` section,
and click :guilabel:`Save`. The option requires the :ref:`backend theme <backend-interface/theme>`.

Drag the right border of a column header to resize the column: the same width is applied the next
time a list of the same model is displayed.

.. note::
   The widths are stored in the browser, per model and per field. They are therefore specific to
   the computer and the browser in use, and are lost when the browsing data of the site is cleared.

.. _backend-interface/no-quick-create:

Quick creation disabled in many2one fields
==========================================

When typing a new value in a many2one field (e.g., a customer on a quotation), eYssen normally
offers :guilabel:`Create "value"`, which creates the record at once with just a name. To avoid
incomplete contacts, products, etc., go to :menuselection:`Settings --> General Settings`, enable
:guilabel:`No Quick Creation` in the :guilabel:`Integrations` section, and click :guilabel:`Save`.
Only :guilabel:`Create and edit...` remains, which opens the full creation form.

.. _backend-interface/background-jobs:

Long exports and printing in the background
===========================================

Exporting a long list or printing many documents can take minutes. Two options of the
:guilabel:`Integrations` section of the :guilabel:`General Settings` let the user go on working in
the meantime, and announce the file when it is ready to download:

- :guilabel:`Export of Long Lists in the Background`;
- :guilabel:`Printing of Many Documents in the Background`.

See :doc:`/applications/essentials/background_jobs` for the use and the thresholds.

.. _backend-interface/clickable-tags:

Clickable tags
==============

On some forms, clicking a tag of a tags field opens the form of the corresponding record. This is
the case, for example, on the return merchandise (RMA) forms, to jump from a tag to the linked
document. In other tags fields, clicking a tag keeps its standard behavior.

.. seealso::
   - :doc:`optional_features`
   - :doc:`../productivity/discuss/chatter`
   - :doc:`../essentials/keyboard_shortcuts`
