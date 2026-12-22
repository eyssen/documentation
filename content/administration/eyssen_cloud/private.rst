:show-content:

===============
Private hosting
===============

On private hosting, the instance has its own server with guaranteed resources. In addition to
the web interface, you have access to:

- a :doc:`browser-based VS Code editor <private/vscode>` with a terminal
- :doc:`commands <private/commands>` to restart the server, read its log, and update modules
- a directory for your :doc:`private code <private/private_code>`
- the version of the :doc:`eYssen code <private/eyssen_code>` that the instance runs

.. _eyssen-cloud/private/code:

The two parts of the code
=========================

The instance runs code from two directories:

.. list-table::
   :header-rows: 1
   :widths: 25 25 50

   * - Directory
     - Content
     - Who changes it
   * - :file:`~/code/eyssen`
     - The eYssen code (`eyssen-owl`)
     - eYssen develops it. It is read-only on the instance. You choose which version runs.
   * - :file:`~/code/user`
     - The private code
     - You. It holds your own modules and third-party modules.

If a module with the same name exists in both directories, the one in the eYssen code is used.

The **pin** records which version of both parts the instance runs. A server that restarts, or a new
server, always starts with the pinned code.

.. _eyssen-cloud/private/layouts:

Single-server and multi-server instances
========================================

A private instance runs in one of two layouts. The database and the files are stored outside the
servers in both cases, so changing the layout does not move any data.

**Single-server instance**
   One server does everything: it serves the users, runs the scheduled actions and the background
   jobs, and hosts VS Code. This layout suits most companies.

**Multi-server instance**
   Two or more **web servers** share the user traffic, and a separate **worker server** runs the
   scheduled actions and the background jobs. VS Code runs on the worker server. This layout suits
   instances with many users or a busy website.

The layout changes how new code reaches the users:

.. list-table::
   :header-rows: 1
   :stub-columns: 1
   :widths: 30 35 35

   * -
     - Single server
     - Multiple servers
   * - Editing the private code
     - The server runs the edited files directly after a restart.
     - Only the worker server runs the edited files. The web servers keep running the released
       version.
   * - Putting private code into use
     - ``odoo-restart`` and ``odoo-update``
     - ``odoo-code release``
   * - Updating the eYssen code
     - ``odoo-code pin --owl=18.0``
     - ``odoo-code pin --owl=18.0``
   * - Availability during a restart
     - Short interruption
     - The servers restart one after another, so the instance stays available.

To find out which layout an instance uses, run ``odoo-code pods`` in the terminal. A single-server
instance has one server with the role `all`. A multi-server instance has servers with the roles
`web` and `worker`.

To change the layout or the resources of an instance, `contact eYssen
<https://www.eyssen.com/contactus>`_.

.. toctree::
   :titlesonly:

   private/vscode
   private/commands
   private/private_code
   private/eyssen_code
