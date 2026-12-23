============================
Mailing lists and blacklists
============================

Creating or importing mailing lists in eYssen is very useful when curating content to specific
groups of people that already share similar demographics or interests. Mailing lists are also a
great way to get started if a company is migrating from another system, and already has a
established audience.

Moreover, providing an audience with the option to 'unsubscribe' from mailings, helps businesses
maintain good customer relations, by giving recipients the power to control what they are (and
aren't) sent.

Mailing lists
=============

In the :guilabel:`SMS Marketing` app, there's an option on the header menu called :guilabel:`Mailing
Lists`. When clicked, a sub-menu is revealed with options for :guilabel:`Mailing Lists` and
:guilabel:`Mailing List Contacts`.

Click :menuselection:`Mailing Lists --> Mailing Lists` to see an overview of all mailing lists in
the database.

.. screenshot:: sms-mailing-lists-blacklists-mailing-list-main-page
   :menu: SMS Marketing ‣ Mailing Lists ‣ Mailing Lists
   :shows: The Mailing Lists kanban with cards showing the number of recipients and the mailings sent to each list.
   :data: Two lists: 'Newsletter (HU)' and 'Webshop customers'.
   :module: mass_mailing_sms
   :notes: English UI, light theme, 1440px width.

To edit any existing list, select the desired list from the :guilabel:`Mailing Lists` page, and
proceed to modify it in a number of ways.

To create a new mailing list, click :guilabel:`Create` in the upper left corner of the
:guilabel:`Mailing Lists` page. Doing so, will reveal a blank mailing list template form.

.. screenshot:: sms-mailing-lists-blacklists-sms-mailing-list-popup
   :menu: SMS Marketing ‣ Mailing Lists ‣ Mailing Lists ‣ New
   :shows: The New Mailing List pop-up window with the Mailing List name entered and the Show In Preferences checkbox.
   :highlight: The Show In Preferences checkbox (red frame).
   :data: New list 'Spring campaign'.
   :module: mass_mailing_sms
   :notes: English UI, light theme, 1440px width.

First, choose a name for the :guilabel:`Mailing List`, and activate the option :guilabel:`Is
Public`, to make the mailing list accessible to recipients on the :guilabel:`Subscription Management
page`. Doing so allows users to update their subscription preferences at any time.

.. note::
   Checking the :guilabel:`Is Public` box is not required, but is recommended to maintain good
   customer relations.

When those fields are filled in, click :guilabel:`Create` to finalize the form. Then on the main
:guilabel:`Mailing Lists` dashboard, the new mailing list that was just created will be accessible.

To edit or customize the mailing list further, select the mailing list from the main
:guilabel:`Mailing Lists` page to reveal the mailing list detail form.

Along the top of the mailing list detail form, there are various analytical smart buttons displaying
statistics for different metrics related to the mailing list (e.g. :guilabel:`Recipients`,
:guilabel:`Mailings`, etc.).

To review or edit any of those elements, click the desired smart button to reveal a separate page
with in-depth data associated with the mailing list.

To make changes to the mailing list itself, click the :guilabel:`Edit` button in the upper-left
corner of the mailing list detail form.

.. screenshot:: sms-mailing-lists-blacklists-sms-mailing-list
   :menu: SMS Marketing ‣ Mailing Lists ‣ Mailing Lists
   :shows: An opened mailing list with its Recipients, Mailings and Subscribers smart buttons.
   :highlight: The smart button row (red frame).
   :data: List 'Newsletter (HU)' with about 120 recipients.
   :module: mass_mailing_sms
   :notes: English UI, light theme, 1440px width.

.. note::
   Don't forget to hit the :guilabel:`Save` button once changes have been made.

Mailing lists contacts
======================

Access contacts information from one or more mailing lists navigate to :menuselection:`Mailing Lists
--> Mailing List Contacts` to reveal a dashboard with with all the contacts associated with one or
more of the configured mailing lists in the database.

.. screenshot:: sms-mailing-lists-blacklists-mailing-list-contacts-page
   :menu: SMS Marketing ‣ Mailing Lists ‣ Mailing List Contacts
   :shows: The Mailing List Contacts list view with the Name, Mobile, Mailing Lists and Blacklist columns.
   :data: About ten demo contacts with mobile numbers.
   :module: mass_mailing_sms
   :notes: English UI, light theme, 1440px width.

.. note::
   By default, eYssen reveals the :guilabel:`Mailing List Contacts` page with the :guilabel:`Exclude
   Blacklisted Phone` filter in the search bar. Therefore only showing contact information for
   recipients who still want to receive communications and mailings.

Communication history in the Chatter
------------------------------------

An accessible record of every sent mailing(s) is kept on each recipient's *chatter* section, located
beneath a recipient's contact form (in the *Contacts* application).

Database users can reference the chatter to easily keep track of communications, and see a history
of interactions with contacts and prospects.

For example, sales representatives can use the chatter to quickly find out which :abbr:`SMS (Short
Message Service)` mailing promotions a certain customer has received (or not received).

.. screenshot:: sms-mailing-lists-blacklists-sms-marketing-chatter
   :menu: Contacts
   :shows: A contact form's chatter showing the logged SMS messages sent to that contact.
   :highlight: The logged SMS entries in the chatter (red frame).
   :data: Contact 'Anna Kovács' with two sent SMS messages.
   :module: mass_mailing_sms
   :notes: English UI, light theme, 1440px width.

Blacklist
=========

eYssen *SMS Marketing* has a :guilabel:`Blacklist` feature that provides recipients with the power
to add their phone number to a list of people who no longer want to receieve communications or
mailings.

This is also known as the unsubscribe process: customers will automatically be added onto a
*blacklist*, if they click :guilabel:`Unsubscribe`, via their :guilabel:`Subscription Management`
page. Customers can also be added manually to the blacklist, if necessary.

To see a complete collection of blacklisted numbers, navigate to the :menuselection:`SMS Marketing
app --> Configuration --> Blacklisted Phone Numbers` to reveal a dashboard containing every
blacklisted phone number in the database.

.. screenshot:: sms-mailing-lists-blacklists-sms-blacklist-menu
   :menu: SMS Marketing ‣ Configuration ‣ Blacklisted Phone Numbers
   :shows: The Blacklisted Phone Numbers list with the Phone, Reason and Active columns.
   :data: Two blacklisted numbers.
   :module: mass_mailing_sms
   :notes: English UI, light theme, 1440px width.

To manually add a number to a blacklist, click the :guilabel:`Create` button in the upper-left
corner of the dashboard and enter the phone number on the next page's form. There's also a
checkbox to indicate whether that particular phone numnber is :guilabel:`Active` (or not).

.. screenshot:: sms-mailing-lists-blacklists-sms-blacklist-create
   :menu: SMS Marketing ‣ Configuration ‣ Blacklisted Phone Numbers ‣ New
   :shows: A new blacklist record with the Phone Number field filled in.
   :highlight: The Phone Number field (red frame).
   :data: Number '+36 30 123 4567'.
   :module: mass_mailing_sms
   :notes: English UI, light theme, 1440px width.

Once the form is completed, click :guilabel:`Save` to add it to the :guilabel:`Blacklisted Phone
Numbers` list. To remove any number from the blacklist, select the desired number on the dashboard,
and then, on the phone number's form, click :guilabel:`Unblacklist`.

Importing blacklists
--------------------

During a software/platform migration, it is possible to import an already existing blacklist of
contacts. This would include customers, who have already asked to be blacklisted` on :abbr:`SMS
(Short Message Service)` mailings.

To do that, navigate to :menuselection:`SMS Marketing app --> Configuration --> Blacklisted Phone
Numbers`, and then select the :guilabel:`Favorites` drop-down menu (beneath the search bar), and
click :guilabel:`Import records`.

.. screenshot:: sms-mailing-lists-blacklists-import-blacklist
   :menu: SMS Marketing ‣ Configuration ‣ Blacklisted Phone Numbers ‣ (gear) ‣ Import records
   :shows: The import screen for blacklisted phone numbers with the Phone column mapped.
   :highlight: The column mapping row (red frame).
   :data: A CSV file with three phone numbers.
   :module: mass_mailing_sms
   :notes: English UI, light theme, 1440px width.
