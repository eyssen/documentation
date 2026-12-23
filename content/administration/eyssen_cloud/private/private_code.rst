============
Private code
============

The private code is the content of the :file:`~/code/user` directory: your own modules and
third-party modules. It belongs to you. eYssen stores its content with the instance, but does not
change it and does not connect to your repository.

.. _eyssen-cloud/private-code/add:

Add modules
===========

Every module must be placed directly in :file:`~/code/user`, e.g., :file:`~/code/user/my_module`.
eYssen does not find modules in deeper subdirectories.

Copy the module
---------------

Drag the module's directory from your computer to the :file:`user` directory in the VS Code explorer.

Use Git
-------

Version control is optional. Any Git provider can be used, as well as a repository without a remote.
To connect an existing repository that has the modules at its top level, run the following commands
in the terminal, with the address and the branch of your repository:

.. code-block:: console

   $ cd ~/code/user
   $ git init
   $ git remote add origin https://github.com/mycompany/my-modules.git
   $ git pull origin main

.. note::
   ``git clone`` into :file:`~/code/user` does not work, because the directory is never completely
   empty.

If the modules come from several repositories, clone each repository into its own subdirectory and
create a link for every module that is needed:

.. code-block:: console

   $ cd ~/code/user
   $ git clone https://github.com/mycompany/my-modules.git
   $ ln -s my-modules/my_module my_module

Install the module
------------------

.. code-block:: console

   $ odoo-restart
   $ odoo-update --install my_module

On a multi-server instance, run ``odoo-code release`` before these commands, so that the web servers
have the code of the module before it is installed.

.. _eyssen-cloud/private-code/single:

Update on a single server
=========================

#. Edit the files in VS Code and save them, or fetch the new version with ``git pull``.
#. Apply the change:

   - After changing Python code, restart the server:

     .. code-block:: console

        $ odoo-restart

   - After changing views, data, security, or translations, or after adding a field, update the module
     as well:

     .. code-block:: console

        $ odoo-restart
        $ odoo-update my_module

#. Check the result in the browser. If something does not work, read the log with ``odoo-log``.

The new state is saved and pinned automatically.

.. warning::
   On a single-server instance, the edited files are those of the live system. Test larger changes on
   a :ref:`staging instance <eyssen-cloud/staging>`.

.. _eyssen-cloud/private-code/multi:

Update on multiple servers
==========================

On a multi-server instance, the files are edited on the worker server. The web servers run the last
released version until the new one is released, so users do not see unfinished work.

#. Edit the files in VS Code and save them, or fetch the new version with ``git pull``.
#. Release the new version:

   .. code-block:: console

      $ odoo-code release

   The command saves the private code, updates the modules that changed, and pins the new version.
   The web servers then restart one after another.

#. Restart the worker server, so that the scheduled actions and the background jobs use the new Python
   code as well:

   .. code-block:: console

      $ odoo-restart

#. Follow the web servers until they are all in the `ok` state:

   .. code-block:: console

      $ odoo-code pods

.. important::
   All servers use the same database. ``odoo-update`` changes the database immediately, while the web
   servers still run the previous code. Use ``odoo-code release`` instead, which does both steps in
   the right order: the web servers get the new code right after the update.

.. _eyssen-cloud/private-code/history:

Return to an earlier version
============================

A snapshot of the private code is stored at every save. The snapshots of the last seven days and at
least the 30 most recent ones are kept.

#. List the snapshots:

   .. code-block:: console

      $ odoo-code history

   The marks `pinned`, `working`, and `previous` show which snapshot is in use, which one is being
   edited, and which one was in use before.

#. Return to a snapshot, using the first characters of its identifier:

   .. code-block:: console

      $ odoo-code pin --user=3f9c2a71b0de

The files in :file:`~/code/user` are replaced with those of the snapshot, the changed modules are
updated, and the servers restart. The state before the change is also saved, so it can be restored in
the same way.

.. note::
   This only returns the code to an earlier version. Data that was changed or deleted by an update is
   not restored. To restore data, use a :ref:`backup <eyssen-cloud/backups>`.
