=================
Backend interface
=================

Several eYssen and community modules change the look and the ergonomics of the back end (the
interface used by internal users). This page describes what they add for the users, and how an
administrator can adapt the appearance to the company.

.. _backend-interface/theme:

eYssen backend theme
====================

The *eYssen Backend Theme* module (`eyssen_backend_theme`) replaces the standard navigation of the
back end and lets each company use its own colors.

.. note::
   The theme is installed automatically on every new database. On an existing database, go to
   :menuselection:`Settings --> eYssen ERP`, and, in the :guilabel:`General Modules` section, enable
   :guilabel:`eYssen ERP Backend Theme`. The theme installs along with it the :ref:`dialog size <backend-interface/dialog-size>` and :ref:`column
   width <backend-interface/column-width>` modules described below, the :doc:`chatter placement
   <../productivity/discuss/chatter>` preference (`muk_web_chatter`), and the calculator
   (`odoo_calculator_tool`).

Home menu
---------

Click the home menu icon (the colorful grid of squares), in the top-left corner, or press
:kbd:`Alt` + :kbd:`H`, to open the home menu: a panel showing the icon and the name of every application the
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

The eYssen logo is displayed in the middle of the navigation bar. It disappears when the menus of the
current application or the icons on the right of the bar need the room.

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
   :shows: The Preferences dialog with the "Appsbar Position" selection open (Invisible, Bottom Dock, Left Small, Left Large, Right Small, Right Large) and, underneath, the "Color Scheme", "Dialog Size" and "Chatter Placement" fields.
   :highlight: The "Appsbar Position" field (red frame).
   :module: eyssen_backend_theme, muk_web_dialog, muk_web_chatter
   :notes: English UI, light theme, crop to the dialog.

.. screenshot:: general-backend-interface-left-large
   :menu: Sales ‣ Orders ‣ Quotations
   :shows: The quotations list with the apps bar in "Left Large" position: application icons and names on the left, the current application highlighted, and the company image at the bottom of the bar.
   :highlight: The apps bar (red frame).
   :data: Demo company "YourCompany HU" with a company logo used as apps bar image.
   :module: eyssen_backend_theme
   :notes: English UI, light theme, 1440px width, full window.

Company appearance
------------------

To adapt the theme to the company, go to :menuselection:`Settings --> General Settings`, and scroll
down to the :guilabel:`Companies` section:

- :guilabel:`Backend Theme Appearance`: upload the :guilabel:`Appsbar Image`, displayed at the
  bottom of the apps bar in the :guilabel:`Left Large` and :guilabel:`Right Large` positions. The
  setting is company-specific; when the theme is installed, the image and the :guilabel:`Favicon` of
  each company are initialized with the eYssen default images.
- :guilabel:`Backend ThemeColors`: pick the :guilabel:`Brand`, :guilabel:`Primary`,
  :guilabel:`Success`, :guilabel:`Info`, :guilabel:`Warning`, and :guilabel:`Danger` colors. The
  brand color replaces the standard Odoo brand color (e.g., in the navigation bar), the primary
  color is used for the main buttons and the links, and the four others for the corresponding
  badges, alerts, and buttons. By default, the brand color is a dark ink color (`#111827`) and the
  primary color is a deep blue (`#093f7d`); databases that were using the former red primary color
  switched to the blue one, unless the color had been customized.

Click :guilabel:`Save`. The style sheets of the back end are regenerated with the new colors, and
the page reloads.

.. note::
   - The colors are stored on the company, but they are applied to the whole database: the colors
     saved last are the ones in use for all companies.
   - The :guilabel:`Favicon` field is not used yet.
   - On a new database, the colors of the email layout (:guilabel:`Document Layout`) are also set
     to the theme: ink for the header, deep blue for the buttons. They can be changed afterwards
     in the same settings.

.. screenshot:: general-backend-interface-theme-settings
   :menu: Settings ‣ General Settings ‣ Companies section
   :shows: The "Backend Theme Appearance" setting with the Appsbar Image and Favicon image fields, and the "Backend ThemeColors" setting with the six color pickers.
   :highlight: The two setting blocks (red frame).
   :module: eyssen_backend_theme
   :notes: English UI, light theme, 1440px width, crop to the two blocks.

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
is installed on a database, the dark version is set for all the existing users and becomes the
default for the new users. On a database where the theme was already running before the dark version
became the default, the users keep the light version until they change it, and so do the new users.

The dark version also covers the dashboards and spreadsheets, the manual reconciliation tools, the
bill of materials selector, the knowledge editor, the pop-ups of the HTML editor (command menu, table picker, link pop-up), the
tooltips and the calendar colors. The body of
an email template is displayed on a light "paper", so that the text and the colors of the message
stay readable, as the recipient will see them.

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
   :module: eyssen_backend_theme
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

Recipients of a message
-----------------------

In the chatter, clicking the :icon:`fa-envelope-o` (:guilabel:`envelope`) icon of a message lists
the recipients who were notified by email. With the theme installed, the email address of each
recipient is displayed next to their name.

.. _backend-interface/dialog-size:

Dialog size
===========

With the *MuK Dialog* module (`muk_web_dialog`), pop-up windows (dialogs) can be displayed in
full-screen mode:

- click the :icon:`fa-expand` (:guilabel:`expand`) icon in the header of a dialog to enlarge it to
  the whole window, and the :icon:`fa-compress` (:guilabel:`compress`) icon to restore it;
- to choose the initial state of all dialogs, click the profile avatar, select
  :guilabel:`Preferences`, and set :guilabel:`Dialog Size` to :guilabel:`Minimize` (default) or
  :guilabel:`Maximize`.

.. _backend-interface/column-width:

Column widths in list views
===========================

With the *List View Column width Adjustment* module (`web_listview_column_width_cr`), the width
given to a column of a list view is remembered: drag the right border of a column header to resize
the column, and the same width is applied the next time a list of the same model is displayed.

.. note::
   The widths are stored in the browser, per model and per field. They are therefore specific to
   the computer and the browser in use, and are lost when the browsing data of the site is cleared.

.. _backend-interface/no-quick-create:

Quick creation disabled in many2one fields
==========================================

When typing a new value in a many2one field (e.g., a customer on a quotation), Odoo normally offers
:guilabel:`Create "value"`, which creates the record at once with just a name. With the *Disable
Many2one Quick Create* module (`web_no_quick_create`), this option is removed from many2one fields,
to avoid incomplete contacts, products, etc. Only :guilabel:`Create and edit...` remains, which opens
the full creation form.

.. _backend-interface/clickable-tags:

Clickable tags
==============

The *Clickable Many2many Tags Widget* module (`widget_many2many_clickable`) provides a variant of
the tags field in which clicking a tag opens the form of the corresponding record. It is used, for
example, by the eYssen return merchandise (RMA) forms to jump from a tag to the linked document.
In other tags fields, clicking a tag keeps its standard behavior.

.. seealso::
   - :doc:`eyssen_erp_settings`
   - :doc:`../productivity/discuss/chatter`
   - :doc:`../essentials/keyboard_shortcuts`
