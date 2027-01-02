=========
Documents
=========

The **Documents** app keeps the files of your team in folders. Each folder has its own list of
people who may open, change or manage it. The app shows a preview of almost every kind of file,
keeps the older versions of a file, and also shows the files that are attached to your invoices,
orders, projects and other records.

To use it, install *Document Management* from :menuselection:`Apps`.

.. screenshot:: productivity-documents-overview
   :menu: Documents ‣ Documents
   :shows: The Documents app in list view: the folder tree on the left (Recent, Favorites, Shared with me, Model folders, Common folders, My folder, Files without a folder, Trash), the files of one common folder in the middle and the Details panel of a selected file on the right.
   :data: Common folder "Contracts" with the subfolder "2026" and some PDF and Excel files; tags "Signed" and "Draft".
   :module: document_management
   :notes: English UI, light theme, 1440px width.

Access rights
=============

The :ref:`access rights <access-rights/users>` of a user have a :guilabel:`Documents` section:

- :guilabel:`User`: opens the Documents app, has a personal folder, and uses the folders shared with
  them.
- :guilabel:`Manager`: also creates top level folders, tags and model folders, gives folders an
  e-mail address, changes the settings, and can take over a closed folder. A manager does not see closed or personal folders
  automatically.

These rights only open the app. What somebody can do in a folder depends on :ref:`the rights of that
folder <documents/access>`.

.. _documents/places:

Find your way
=============

:menuselection:`Documents --> Documents` shows the folders on the left and the files of the open
folder next to them. The tree has these places:

- :guilabel:`Recent`: the files you opened, downloaded or changed lately;
- :guilabel:`Favorites`: the files and folders you marked with a star;
- :guilabel:`Shared with me`: folders from the personal folders of other people to which you have
  access;
- :guilabel:`Model folders`: the files attached to records, see :ref:`documents/model-folders`;
- :guilabel:`Common folders`: the folders of your company;
- :guilabel:`My folder`: your personal folder;
- :guilabel:`Files without a folder`: files that are not in a folder and do not belong to a record;
- :guilabel:`Trash`: deleted files and folders that you can still restore.

Above the files, choose whether only :guilabel:`This folder` is shown, the folder :guilabel:`With
subfolders`, or :guilabel:`All files`.

The search bar looks for the name, the :guilabel:`Tag`, the :guilabel:`Contact`, the person who
uploaded the file, and the :guilabel:`Type`. With :guilabel:`Content` it finds words inside the
files. Filters such as :guilabel:`PDF`, :guilabel:`Images`, :guilabel:`Spreadsheets` or
:guilabel:`Without Tags` and the groups by folder, tag or contact narrow the list down.

To see everything about a file, select it and open :guilabel:`Details`: its size and place, the
shortcuts to it, the :guilabel:`Linked Contact`, a description, the tags, the connected records, the
versions, and the history with the comments.

Folders
=======

Create a folder
---------------

To create a folder, open the menu of an existing folder in the tree and click :guilabel:`New
Folder`. You need the :guilabel:`Editor` or :guilabel:`Owner` role there. A manager creates a new
common folder under :menuselection:`New --> New Top Level Folder`.

The same menu contains :guilabel:`Rename`, :guilabel:`Move`, :guilabel:`Access`, :guilabel:`Share with
a Link`, :guilabel:`Add to Favorites`, :guilabel:`Download` and :guilabel:`Move to Trash`, as far as
your role allows them. With :guilabel:`Mark as Inbox` the folder becomes an :ref:`inbox
<documents/inbox>`, and with :guilabel:`E-mail Address` it can :ref:`receive e-mails
<documents/email>`.

.. _documents/upload:

Add files
---------

Open a folder and drag files into it, or click :guilabel:`Upload`. The arrow next to the button
offers :guilabel:`Upload a Folder`, which keeps the subfolders, and, on a phone, :guilabel:`Take a
Photo`.

If the folder already has a file with the same name, choose :guilabel:`Save as a new version`,
:guilabel:`Keep both files` or :guilabel:`Do not upload`.

Move, copy and download
-----------------------

Select one or more files and use the buttons above the list, or right-click a file:

- :guilabel:`Move` puts the files into another folder. You can also drag them there;
- :guilabel:`Copy` makes an independent copy in another folder;
- :guilabel:`Add Shortcut` shows the file in a second folder too, without copying it. A shortcut
  gives nobody the right to open the file;
- :guilabel:`Download` saves the file. Several files, or a folder, come in one ZIP file.

.. note::
   An action works on up to 500 files at a time.

If more people would be able to open the files in the new folder, or if a person who uploaded a file
could not open it any more, the program lists their names and asks you to confirm.

.. _documents/attach:

Attach files to a record
------------------------

A file can be attached to an invoice, an order, a project, a contact or another record without
downloading it first.

#. Select one or more files and click :guilabel:`Attach to Record` above the list, or right-click a
   file.
#. Choose the kind of record. The most common ones are at the top of the list.
#. Select the record. You need the right to change it.

The files then appear among the attachments of the record. If it had no main attachment yet, the
file becomes that, so it is displayed next to the form.

- A file in a folder, a file of another record and a file added by somebody else stay where they are,
  and the record gets its own copy.
- A file of your own in :guilabel:`Files without a folder` moves to the record, and its public links
  end.
- A file whose content the record already has is left out, and a message tells you so.

Either all the selected files are attached or none of them. Nothing is read from the files: to get a
vendor bill, :ref:`create it from the file <documents/vendor-bill>`.

.. _documents/vendor-bill:

Create a vendor bill from a file
--------------------------------

With the *Invoicing* or *Accounting* app and the right to create vendor bills, select a PDF, a
picture (JPEG, PNG or WebP) or an XML file, and click :guilabel:`Create Vendor Bill`. A draft vendor
bill is made with its own copy of the file, and the original stays where it is.

- An electronic invoice, as an XML file or inside a PDF, is read, and the bill is filled in from it.
  For other files, enter the data on the draft.
- With several files selected, one draft is made from each file. A window shows the progress and any
  file that was refused, and :guilabel:`Open Bills` opens the new drafts.
- If there is already a bill of the file, of the same content, or of another file that came with the
  same e-mail, the program asks before it makes another one.

Nothing is posted: check the draft and confirm it as usual, see
:doc:`../finance/accounting/vendor_bills`. The :guilabel:`Details` of the file show the bills made
from it.

.. _documents/model-folders:

Model folders
-------------

A model folder shows the files that are attached to records, with one subfolder for each record,
contact or year. The files stay at their records, and everybody sees only the files of the records
they may read. Depending on the installed apps there are folders for :guilabel:`Vendor Bills`,
:guilabel:`Customer Invoices`, :guilabel:`Sales Orders`, :guilabel:`Purchase Orders`,
:guilabel:`Projects`, :guilabel:`Contacts` and :guilabel:`Employees`.

A manager can add others with :menuselection:`New --> New Model Folder`: choose the
:guilabel:`Kind of record`, a :guilabel:`Name`, and, under :guilabel:`Which records`, a condition.

With :guilabel:`Settings` in the menu of a model folder, or :menuselection:`New --> Settings of
Model Folders`, a manager can switch it off, or show it only to the members of some groups. This
only hides the folder in the Documents app: whoever may read the record can still open its files
there.

.. _documents/inbox:

Inbox
=====

Scanned letters, bills and other files that somebody has to deal with can wait in a queue. An inbox
is a normal folder with a mark: new files in it wait until someone processes them.

Mark a folder as an inbox
-------------------------

The :guilabel:`Owner` of a folder opens its menu and clicks :guilabel:`Mark as Inbox`:

- tick the option about the subfolders to mark also the subfolders that you own;
- tick :guilabel:`Let these files wait too` if the files that are already in the folder have to be
  processed as well.

:guilabel:`Remove Inbox Mark` ends it. Then nothing in the folder waits any more, and all files stay
where they are.

Process the files
-----------------

:menuselection:`Documents --> Inbox` shows the waiting files of every inbox that you can edit, the
oldest first. With several inboxes, choose one above the queue. The open file is displayed in the
middle, and the actions are next to it. On a phone, tap a file to open it.

.. screenshot:: productivity-documents-inbox
   :menu: Documents ‣ Inbox
   :shows: The Inbox screen: the queue of waiting files on the left, the preview of the open PDF in the middle, and on the right the name of the file, its folder, the time since when it waits, and the actions Create Vendor Bill, Create and Open, Move, Attach to Record and Done.
   :highlight: The queue and the actions (red frames).
   :data: Common folder "Incoming mail" marked as an inbox, with four waiting PDF files.
   :module: document_management
   :notes: English UI, light theme, 1440px width.

- :guilabel:`Create Vendor Bill` makes a draft bill and goes on to the next file.
  :guilabel:`Create and Open` also opens the bill. See :ref:`documents/vendor-bill`.
- :guilabel:`Move` puts the file into another folder.
- :guilabel:`Attach to Record` attaches it to a record, see :ref:`documents/attach`.
- :guilabel:`Move to Trash` deletes what nobody needs.
- :guilabel:`Done` only takes the file out of the queue. It stays in the folder. Click
  :guilabel:`Undo` in the message to take this back.
- :guilabel:`Next` skips the file, and it goes on waiting.

After each of these actions, except :guilabel:`Next`, the file leaves the queue for everybody. To let
a file wait again, select it in the folder and click :guilabel:`Back to the Queue`: it goes to the
end. If a colleague has processed a file in the meantime, the program tells you who it was and does
nothing twice.

.. _documents/email:

E-mail address of a folder
==========================

A common folder can have its own e-mail address. The attachments of the e-mails that are sent there
become files of the folder. If the folder is an :ref:`inbox <documents/inbox>`, they wait there, so
vendors can for example send their bills directly to it.

Set the address
---------------

You need the :guilabel:`Manager` right of the app and the :guilabel:`Owner` role of the folder. The
database also needs an :ref:`alias domain <email-outbound-alias-domain>`; if there is none yet, the
window tells you.

#. Open the menu of the folder and click :guilabel:`E-mail Address`.
#. Enter the first part of the :guilabel:`Address`. It can have letters without accents, digits,
   dots, hyphens and underscores.
#. Choose under :guilabel:`Who can send?` between :guilabel:`Colleagues` and :guilabel:`Colleagues and
   known contacts`.
#. Under :guilabel:`These can always send too`, list other addresses, or whole domains such as
   `@example.com`, with a comma between them.
#. Click :guilabel:`Save`, and send an e-mail to the address to try it.

.. screenshot:: productivity-documents-email
   :menu: Documents ‣ Documents ‣ (menu of a folder) ‣ E-mail Address
   :shows: The E-mail Address window of a folder with the address and its domain, the copy button, the choice of who can send, the list of other senders that can always send, and the Remove Address button.
   :highlight: The address and the choice of who can send (red frames).
   :data: Common folder "Incoming mail", address "bills@eyssen.example", colleagues and known contacts, one more domain.
   :module: document_management
   :notes: English UI, light theme, crop to the dialog.

:guilabel:`Remove Address` in the same window takes the address away. What was received stays in the
folder.

What becomes of an e-mail
-------------------------

- Each attachment becomes a file. Pictures that belong to the text of the e-mail, such as a logo in
  the signature, are left out.
- An e-mail without an attachment is kept whole, as an EML file. Automatic answers and replies that
  belong to the conversation of a record are not.
- The subject becomes the description of the files. If the sender is a known contact, it becomes
  their :guilabel:`Linked Contact`.
- The :guilabel:`Details` of a file show who sent it and what came with the same e-mail.

The files appear in the folder a moment after the e-mail has arrived. The sender gets no answer, and
no access to the folder.

Received e-mails
----------------

Editors and owners of the folder open :guilabel:`Received Mails` in its menu to see the e-mails of
the last 30 days and the files made from them.

An e-mail from any other sender is :guilabel:`Held`: its attachments are not in the folder until
somebody decides about it. The Inbox also shows how many e-mails wait for a decision. Choose:

- :guilabel:`Accept`: the attachments come into the folder;
- :guilabel:`Accept, and Always from This Sender`: the sender is also added to those who can always
  send. Only those who can set the address see this;
- :guilabel:`Discard`: the e-mail does not come into the folder. Until it disappears from the list,
  :guilabel:`Accept After All` brings it back.

The owners of the folder are notified of the e-mails that wait. Held e-mails are deleted after 30
days. If an e-mail could not be processed, it stays in the list with the reason, and with
:guilabel:`Try Again`.

Tags
====

With tags, files of different folders can be found together. To tag files, select them, click
:guilabel:`Tags`, tick the tags and click :guilabel:`Apply`. The other tags of the files stay.

Only managers create tags: they type a new name in the same window, or go to
:menuselection:`Documents --> Tags`, where each tag also has a color and, with several companies, a
company.

Share a document
================

.. _documents/access:

Rights of a folder
------------------

You share files by giving people access to the folder. Open the menu of the folder, click
:guilabel:`Access`, and add internal users or groups with a role:

- :guilabel:`Reader`: opens, downloads and copies files;
- :guilabel:`Editor`: also adds, changes, moves and trashes files, and adds and renames folders;
- :guilabel:`Owner`: also sets the rights, moves and trashes the folder, and deletes files for good.

Set an end date to give access only until that day. At least one owner has to stay without an end
date.

The rights of a folder also hold in its subfolders. To close a subfolder, untick :guilabel:`The
rights of the folder above apply here as well` there: then only the people listed on the subfolder
have access. :guilabel:`History of the Rights` shows who changed what.

.. screenshot:: productivity-documents-access
   :menu: Documents ‣ Documents ‣ (menu of a folder) ‣ Access
   :shows: The Access window of a folder with one owner, one editor group and one reader with an end date, the explanation of the three roles, and the option about the rights of the folder above.
   :data: Subfolder "2026" of the common folder "Contracts"; users "Mitchell Admin" and "Marc Demo".
   :module: document_management
   :notes: English UI, light theme, 1440px width.

To share something from :guilabel:`My folder`, create a subfolder in it and give access to that one.
The others find it under :guilabel:`Shared with me`.

The roles are for internal users. To show a file or a folder to a customer, a vendor or anybody else
outside, :ref:`share it with a link <documents/share-link>`.

.. _documents/share-link:

Share with a link
-----------------

With a link, people without a user account can open one file or one folder in their browser.

#. Select the file and click :guilabel:`Share with a Link` above the list, in the right-click menu or
   in the :guilabel:`Details`. For a folder, use the same entry in the menu of the folder. You need
   the right to change the file, or the :guilabel:`Owner` role of the folder.
#. Choose in :guilabel:`Works until` the last day of the link: 30 days from now by default, one year
   at most.
#. Enter a :guilabel:`Password (optional)` of at least 8 characters, and send it separately from the
   link.
#. Switch on :guilabel:`Allow download` if people may save the files. What they can see they can also
   keep, even without the download.
#. Click :guilabel:`Create Link`, then :guilabel:`Copy Link`, and send the link. Copy it right away:
   it cannot be shown again. If it is lost, create a new one.

.. screenshot:: productivity-documents-share
   :menu: Documents ‣ Documents ‣ (menu of a folder) ‣ Share with a Link
   :shows: The Share with a Link window of a folder: the last day, the optional password, the Allow download switch and the Create Link button, and below them an active link with a password and download allowed, with the Change Password and Revoke buttons.
   :highlight: The Create Link button and the active link (red frames).
   :data: Common folder "Brochures" with one active link.
   :module: document_management
   :notes: English UI, light theme, crop to the dialog.

The link of a folder shows all its files, also those that are added later. It includes the
subfolders of which the person who created the link is an owner, too. Visitors can open the files in
the viewer, and download them if that is allowed. They cannot change anything.

Under :guilabel:`Active links`, the same window lists the links that still work: who created them,
until when they work, and how often and when they were last opened. There you can:

- click :guilabel:`Set Password` or :guilabel:`Change Password`: whoever has the page open has to
  enter the new one;
- click :guilabel:`Revoke`: nobody can open the link any more.

A link also ends for good when the file or folder is moved or put into the trash, and when the person
who created it loses the right to share it or is archived. Visitors then see :guilabel:`This link
does not work`. After ten wrong passwords, a link with a password is locked for 15 minutes.

Editors and owners see in the :guilabel:`Details` of a shared file or folder that :guilabel:`People
outside can open this through a link.` The history shows who created or revoked a link.

Take over a folder
------------------

When nobody who owns a closed folder is available any more, a manager can use :menuselection:`New
--> Take Over a Folder`. The present owners are told, and the step is written to the history of the
rights. A personal folder can be taken over only after its user was archived.

Preview
=======

Click a file to open it in the viewer. The arrows lead to the next file of the list. The viewer
shows PDF files, pictures (also TIFF), audio and video, Word (DOCX) and OpenDocument texts,
PowerPoint (PPTX) presentations, Excel, OpenDocument and CSV tables, e-mails (EML, MSG) with their
attachments, web pages, Markdown, plain text and code, and the list of files in an archive such as
ZIP.

- Pictures and styles from other servers are not loaded in e-mails and web pages, so the sender does
  not see that you opened them.
- Files in the old Word and PowerPoint formats (DOC, PPT) and files protected with a password cannot
  be shown; download them. HEIC photos are shown only by browsers that support them.
- A document can look slightly different than in Office.

The same viewer opens the attachments in the chatter of the records.

Excel files can also be edited in the browser, see :doc:`spreadsheets/documents`.

.. _documents/versions:

Versions
========

When a file gets new content, the old content stays as a version. To add one, select the file and
click :guilabel:`Upload New Version`. If somebody else saved the file in the meantime, the upload is
refused, so nothing is overwritten.

The versions are listed in the :guilabel:`Details` of the file and, in the viewer, under
:guilabel:`Versions`. From the menu of a version you can open or download it, change its name, use
:guilabel:`Save as New File`, or :guilabel:`Restore` it. A restored version is saved again as the
newest one, so the others stay in the history.

Trash
=====

:guilabel:`Move to Trash` keeps files and folders for a number of days, 30 by default, and then they
are deleted for good. To take something back, open :guilabel:`Trash`, select it and click
:guilabel:`Restore`. Only an owner of the folder can use :guilabel:`Delete for Good`, which also
deletes all versions of the file.

Files that belong to a record have no trash: deleting them there is final.

When a record is deleted, its own files are deleted too. If somebody had also put such a file into a
common or personal folder with a shortcut, a copy is kept among the :guilabel:`Rescued Files`, which
only administrators can open.

Documents of a contact
======================

The :guilabel:`Documents` smart button on the contact form shows the files attached to the contact
and the files that have it as :guilabel:`Linked Contact`. The button is there as soon as there is
such a file. To link a file, open its :guilabel:`Details` and click the pencil next to
:guilabel:`Linked Contact`.

Settings
========

Managers find the settings in :menuselection:`Documents --> Settings`:

- :guilabel:`Days in the Trash`: 1 to 3650 days;
- :guilabel:`Versions to Keep`: when a file has more versions, the oldest ones are deleted. The
  first version and those with a name stay. `0`, the default, keeps all of them;
- :guilabel:`Largest ZIP File (MB)`: a larger download is refused. The default is 500 MB;
- :guilabel:`Files That Are Not Rescued`: the kinds of records for which no copy is kept when a
  record is deleted. The records of employees are in the list from the start, because their files
  are personal data.

Uninstall the app
=================

The app can be uninstalled only when no file would be lost. An administrator first goes to
:menuselection:`Settings --> Apps --> Keep or Export Documents` and chooses one of these:

- :guilabel:`Hand Over to a Person`: all files belong to one internal user from then on. The older
  versions are deleted;
- :guilabel:`Export and Delete`: download all files and versions in ZIP files, check them, and then
  delete them from the database.

Files that are attached to records are not concerned; they stay where they are.

.. seealso::
   :doc:`spreadsheets/documents`
