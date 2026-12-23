=======
VS Code
=======

Every private instance includes VS Code, a code editor that runs in the browser. Use it to edit the
private code, run commands, and read the server log. No local installation, VPN, or SSH key is
needed.

.. _eyssen-cloud/vscode/open:

Open VS Code
============

#. Add `/vscode` to the address of the instance, e.g., `https://mycompany.example.com/vscode`.
#. Wait while the :guilabel:`Starting VS Code…` page is displayed. The editor only starts when it is
   needed, which usually takes a few seconds.
#. Enter the VS Code password of the instance. eYssen provides it with the instance. It is not the
   password of an eYssen user.

The editor stops after eight hours without use and starts again at the next visit. An open browser
tab counts as use.

.. warning::
   Anyone with the VS Code password can read and change the code and the whole database. Only share
   it with people who maintain the instance.

.. _eyssen-cloud/vscode/files:

Files and directories
=====================

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Path
     - Content
   * - :file:`~/code/user`
     - Your private code. The terminal opens here.
   * - :file:`~/code/eyssen`
     - The eYssen code, read-only. Use it to look up how a standard module works.
   * - :file:`~/logs/odoo.log`
     - The log of the server on which VS Code runs.

.. _eyssen-cloud/vscode/terminal:

Use the terminal
================

Select :menuselection:`Terminal --> New Terminal` in the VS Code menu. The terminal displays the name
of the database, the version of the running code, and the available :doc:`commands <commands>`.

.. _eyssen-cloud/vscode/saved:

What is saved
=============

There is no need to back up the editor. The following are saved automatically and are restored when
the server restarts or is replaced:

- The private code in :file:`~/code/user`, about ten seconds after a change. The saved states are kept
  as :ref:`snapshots <eyssen-cloud/private-code/history>`.
- The home directory: VS Code settings, extensions, the command history, and the sign-ins and keys of
  the tools you use. Caches, logs, and files larger than 1 GB are not saved.

.. important::
   - Edited files must first be saved in the editor. Automatic saving in VS Code is turned off by
     default, so that a half-finished change is not used by accident.
   - Files stored outside the home directory are lost when the server restarts.
   - Python packages installed from the terminal are not available to the eYssen server. If a module
     needs an additional package, `contact eYssen <https://www.eyssen.com/contactus>`_.
