========
Commands
========

The terminal of :doc:`VS Code <vscode>` provides commands for the daily tasks. They already know the
database and the configuration of the instance, so no connection details are needed.

.. _eyssen-cloud/commands/server:

Server
======

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Command
     - Description
   * - ``odoo-status``
     - Shows whether the server is running, since when, and whether it answers.
   * - ``odoo-restart``
     - Restarts eYssen and waits until it answers again. Needed after changing Python code.
   * - ``odoo-log``
     - Displays the last 200 lines of the log and follows it. Use ``--lines=1000`` to display more
       lines. Press :kbd:`Ctrl+C` to stop.

On a multi-server instance, these commands act on the worker server, where VS Code runs. They do not
restart the web servers or show their log.

.. _eyssen-cloud/commands/database:

Modules and database
====================

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Command
     - Description
   * - ``odoo-update my_module``
     - Updates a module in the database. Separate several modules with commas:
       ``odoo-update my_module,my_other_module``.
   * - ``odoo-update --install my_module``
     - Installs a module.
   * - ``odoo-update all``
     - Updates all installed modules. This can take a long time.
   * - ``odoo-shell``
     - Opens a Python shell with access to the eYssen models. Changes are only stored after
       ``env.cr.commit()``.
   * - ``odoo-db``
     - Opens the PostgreSQL command line (``psql``) on the database.

.. danger::
   ``odoo-shell`` and ``odoo-db`` work on the live database. A wrong command can destroy data. Try it
   on a :ref:`staging instance <eyssen-cloud/staging>` first.

.. _eyssen-cloud/commands/code:

Code versions
=============

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Command
     - Description
   * - ``odoo-code status``
     - Shows the pin, the saved state of the private code, and whether there are unsaved changes.
   * - ``odoo-code pods``
     - Lists the servers of the instance with their role, code version, and state. Add ``--log`` to
       list their restarts and database updates.
   * - ``odoo-code history``
     - Lists the saved snapshots of the private code, newest first.
   * - ``odoo-code save``
     - Saves the private code immediately instead of waiting for the automatic save.
   * - ``odoo-code release``
     - Multi-server instance: sends the current private code to the web servers.
   * - ``odoo-code pin --user=<snapshot>``
     - Returns the private code to an earlier snapshot.
   * - ``odoo-code pin --owl=<version>``
     - Changes the version of the eYssen code.

``odoo-code release`` and ``odoo-code pin`` update the modules whose code changed before the new
version is used. Two options change this:

- ``--update=my_module,my_other_module`` updates the listed modules instead.
- ``--no-update`` does not update any module.

.. _eyssen-cloud/commands/states:

Server states
-------------

``odoo-code pods`` displays the state of each server. The most common ones are:

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - State
     - Meaning
   * - `ok`
     - The server runs the pinned code.
   * - `preparing`, `waiting for its turn`, `restarting`
     - The server is changing to the new code.
   * - `updating the database`
     - The modules are being updated.
   * - `behind the pin`
     - The server works, but still runs the previous code.
   * - `rolled back`, `held`
     - The new code did not start. The server runs the previous code. See
       :ref:`eyssen-cloud/eyssen-code/problems`.
   * - `replaced`
     - A new server has taken the place of this one. No action is needed.
   * - `not reporting`
     - The server has been silent for more than 15 minutes. It was removed or has a problem.
