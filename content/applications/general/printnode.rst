=========
PrintNode
=========

*PrintNode* lets users print reports and files straight on the printers of their office, warehouse
or shop, instead of downloading a PDF and printing it from the browser. The printers are connected
to a computer on which the PrintNode client runs; the database talks to the `PrintNode
<https://www.printnode.com>`_ service, which hands the job over to the client.

The feature also reads USB scales connected to the same computers, and sends raw label data (ZPL,
EPL, ESC/POS) to label printers.

.. note::
   A `PrintNode <https://www.printnode.com>`_ account, with the client installed on the computers
   the printers are connected to, is required. To install the feature, go to
   :menuselection:`Settings --> General Settings`, enable :guilabel:`PrintNode` in the
   :guilabel:`Integrations` section, and click :guilabel:`Save`. A :guilabel:`PrintNode` application
   then appears in the main menu.

Access rights
=============

Every internal user can print, and sees their own print jobs. The :guilabel:`PrintNode`
:guilabel:`Manager` access right (:menuselection:`Settings --> Users & Companies --> Users`) is
needed to set up the accounts, printers, workstations and printer rules, and to see the print jobs
of every user. The default administrator of the database is a manager.

Setting up
==========

Connect a PrintNode account
---------------------------

#. Go to :menuselection:`PrintNode --> Configuration --> Accounts`, and click :guilabel:`New`.
#. Give the account a name (e.g., `Warehouse printers`), and paste the :guilabel:`API Key` created
   in your PrintNode account.
#. Select a :guilabel:`Company` if the printers of the account may only be used in one company.
   Leave the field empty to share them between all companies.
#. Click :guilabel:`Test Connection` to check the key, then :guilabel:`Synchronise`.

The synchronisation reads the computers, the printers (with their trays, paper sizes and other
capabilities) and the scales of the account from PrintNode. It is repeated automatically every hour
by a scheduled action, and the state of the print jobs is refreshed every ten minutes. Click
:guilabel:`Synchronise` at any time to update them at once.

The :guilabel:`Webhooks` tab of the account lets PrintNode report the changes of a job or a computer
at once, instead of waiting for the next refresh: click :guilabel:`Register This Database` to
register the :guilabel:`Webhook Address` of the account at PrintNode. The :guilabel:`Tags` and
:guilabel:`API Keys` tabs show the tags and the keys of the PrintNode account.

.. screenshot:: general-printnode-account-form
   :menu: PrintNode ‣ Configuration ‣ Accounts ‣ (an account)
   :shows: The account form with the "Test Connection" and "Synchronise" buttons, the "Computers" and "Printers" stat buttons, the API key (masked), the company and the "At PrintNode" group.
   :highlight: The "Test Connection" and "Synchronise" buttons (red frame).
   :data: Account "Warehouse printers" with two computers and three printers.
   :module: printnode
   :notes: English UI, light theme, 1440px width, mask the API key.

Printers, computers and scales
------------------------------

:menuselection:`PrintNode --> Devices` lists what was read from PrintNode:

- :guilabel:`Printers`: the :guilabel:`Print Options` tab sets the defaults of the printer (tray,
  paper, resolution, sides, colour, collate, fit to page), and the :guilabel:`Capabilities` tab
  shows what the printer offers. Use :guilabel:`Print a Document` to send a file to the printer and
  :guilabel:`Cancel Waiting Jobs` to cancel the jobs that the computer has not received yet;
- :guilabel:`Computers`: the computers running the PrintNode client, with their state and their
  :guilabel:`Printers` and :guilabel:`Scales` tabs. :guilabel:`Read Scales` reads the scales of the
  computer, and :guilabel:`Delete at PrintNode` removes the computer from the PrintNode account;
- :guilabel:`Scales`: the USB scales connected to the computers. Click :guilabel:`Read Now` to read
  the current weight; the last mass, the resolution and the time of the measurement are displayed.
  PrintNode keeps a measurement for 45 seconds only, so a scale that is switched off or asleep gives
  an error.

An obsolete printer can be archived: it is then no longer offered.

Choose the printer of each report
---------------------------------

When a report is printed directly, eYssen chooses the printer in the following order, the first
match wins:

#. a :ref:`printer rule <printnode/rules>` for this report **and** this user;
#. the printer of the user's :ref:`workstation <printnode/workstations>`;
#. a printer rule for this report only;
#. a printer rule for this user only;
#. the user's own printer, set in their :guilabel:`Preferences`;
#. the company printer.

.. _printnode/rules:

Printer rules
~~~~~~~~~~~~~

Go to :menuselection:`PrintNode --> Configuration --> Printer Rules`, and add a line for each
exception: the :guilabel:`Report`, the :guilabel:`User`, and the :guilabel:`Printer`. A rule needs a
report, a user, or both: leave the other one empty to cover every user or every report. The
:guilabel:`Sequence` handle sets the order between rules of the same kind, and a rule can be
archived with the :guilabel:`Active` toggle.

.. example::
   Invoices always go to the printer of the accounting office, whoever prints them: a rule with the
   report :guilabel:`Invoices` and no user. A warehouse manager prints their delivery slips on a
   dedicated printer: a rule with their name and the report :guilabel:`Delivery Slip`.

.. _printnode/workstations:

Workstations
~~~~~~~~~~~~

A workstation is a place of work (e.g., a packing desk or a shop counter) with its own printers and
scale. Go to :menuselection:`PrintNode --> Configuration --> Workstations`, click :guilabel:`New`,
and select:

- the :guilabel:`Printer` that receives the documents printed by the users working there;
- the :guilabel:`Label Printer` that receives the text reports (ZPL and other raw printer data); if
  it is empty, they are sent to the workstation's printer;
- the :guilabel:`Scale`;
- the :guilabel:`Company`, if the workstation is only offered in one company.

Users select the workstation they are working at in the top bar (see below), so that a person who
moves from one desk to another prints on the right printers without any change of setting. The
:guilabel:`Users Working Here` list of the workstation shows who is currently using it.

Company printer and print job log
---------------------------------

Go to :menuselection:`PrintNode --> Configuration --> Settings`:

- :guilabel:`Company Printer`: the printer used when no rule applies and the user has no printer of
  their own. It is a setting of each company;
- :guilabel:`Keep Print Jobs (days)`: print jobs older than this number of days are deleted from
  the log. With `0`, nothing is deleted.

Reports that are never printed directly
---------------------------------------

Some reports are always meant to be downloaded. To exclude a report from direct printing, even for
the users who print directly, open it in :ref:`developer mode <developer-mode>`, in
:menuselection:`Settings --> Technical --> Actions --> Reports`, and tick :guilabel:`Never Print
Directly`. Only PDF and text reports can be sent to a printer.

Printing
========

Choose where your prints go
---------------------------

The printer icon in the top bar opens a small menu with what concerns the user:

- :guilabel:`Your prints go to`: the printer that will be used for the next print;
- :guilabel:`Workstation`: the place the user works at (see :ref:`above
  <printnode/workstations>`);
- :guilabel:`My printer`: the user's own printer, or :guilabel:`Company printer`;
- :guilabel:`Print reports directly instead of downloading`: when ticked, a report that is opened
  (an invoice, a delivery slip, etc.) is sent to the printer instead of being downloaded, and a
  notification confirms :guilabel:`Sent to printer ...`.

The same three choices can be made in the :guilabel:`Preferences` of the user, in the
:guilabel:`PrintNode` group (:guilabel:`Print Directly`, :guilabel:`PrintNode Printer`,
:guilabel:`PrintNode Workstation`). On the user form, managers find them in the
:guilabel:`Preferences` tab.

.. screenshot:: general-printnode-systray
   :menu: (top bar) ‣ Printer icon
   :shows: The printer menu of the top bar, open: "Your prints go to" with a printer name, the Workstation selection, the "My printer" selection and the "Print reports directly instead of downloading" switch.
   :highlight: The whole menu (red frame).
   :data: Workstation "Packing desk 1", printer "Zebra ZD421".
   :module: printnode
   :notes: English UI, light theme, crop to the top-right corner.

Print records from the Action menu
----------------------------------

On every list or form of a model that has a PDF or text report, select the records, click the
:icon:`fa-cog` :guilabel:`Actions` menu, and select :guilabel:`Print with PrintNode`. In the
dialog, choose the :guilabel:`Report`, the :guilabel:`Printer`, the :guilabel:`Tray` (optional) and
the :guilabel:`Quantity`, then click :guilabel:`Print`. The printer proposed is the one chosen by
the rules above.

Print a file
------------

Go to :menuselection:`PrintNode --> Print a Document` (or click :guilabel:`Print a Document` on a
printer), and choose the :guilabel:`Printer` and the source of the document:

- :guilabel:`Uploaded file`: a file uploaded in the dialog;
- :guilabel:`Attachments`: attachments already stored in the database;
- :guilabel:`Document behind a URL`: a document that PrintNode downloads itself, optionally with a
  :guilabel:`URL Authentication` (:guilabel:`Basic` or :guilabel:`Digest`), a user and a password.

The :guilabel:`Content` is a :guilabel:`PDF` or :guilabel:`Raw printer data (ZPL, EPL, ESC/POS...)`.
Set the :guilabel:`Quantity`, a :guilabel:`Title`, and how long PrintNode keeps the job when the
computer is offline (:guilabel:`Expires After (s)`, `0` for the PrintNode limit). For a PDF, the
:guilabel:`PDF Options` group sets the copies, the pages (e.g., `1,3`, `2-5` or `4-`), the sides,
the rotation, the fit to page, the colour, the collate option, the tray, the paper, the resolution,
the media and the number of pages per sheet; what is left empty follows the printer's own setting.

Follow the print jobs
---------------------

:menuselection:`PrintNode --> Print Jobs` lists the jobs. Users see their own jobs; managers see
all of them. Filter on :guilabel:`My Jobs`, :guilabel:`Waiting`, :guilabel:`Failed` or
:guilabel:`Printed`, or group by :guilabel:`Printer`, :guilabel:`Printed By`, :guilabel:`State` or
the day. On a job:

- the :guilabel:`State History` tab shows the states reported by PrintNode, with their messages;
- :guilabel:`Refresh State` reads the current state from PrintNode;
- :guilabel:`Cancel` cancels a job that is still waiting;
- :guilabel:`Open Document` opens the record the report was printed from.

.. seealso::
   :ref:`pos/printnode`
