===========
eYssen code
===========

The eYssen code (`eyssen-owl`) contains the whole program: the core, based on Odoo Community, and
all the modules developed or maintained by eYssen. New features and corrections are added to it
continuously. A private instance stays on its version until you change it. eYssen does not update it
without you.

Update the eYssen code regularly to receive security and bug fixes.

.. _eyssen-cloud/eyssen-code/update:

Update to the latest version
============================

The steps are the same on single-server and multi-server instances.

#. Test the update on a :ref:`staging instance <eyssen-cloud/staging>`, especially if the instance has
   private modules.
#. Note the current version. It is displayed in the `eyssen-owl` line:

   .. code-block:: console

      $ odoo-code status

#. Start the update:

   .. code-block:: console

      $ odoo-code pin --owl=18.0

   `18.0` stands for the latest version of the eYssen 18 code.

#. Wait until all servers are in the `ok` state:

   .. code-block:: console

      $ odoo-code pods

#. Check the most important processes in the browser.

The command does the following:

#. It downloads the new version.
#. It updates the installed modules whose code changed. eYssen keeps running during this step, but
   it can be slower. If the update of a module fails, the pin does not move and the servers keep
   their code.
#. It pins the new version.
#. The servers notice the change within about 30 seconds and restart with the new code.

.. _eyssen-cloud/eyssen-code/restart:

Restart on one or more servers
------------------------------

- **Single server**: the instance is not available while eYssen restarts. Update when few people are
  working.
- **Multiple servers**: the servers restart one after another. Each one waits until the previous one
  works again, so the instance stays available.

.. _eyssen-cloud/eyssen-code/version:

Use a specific version
======================

Instead of `18.0`, enter the full 40-character identifier of a version (Git commit). Use this to
install in production exactly the version that was tested on staging:

.. code-block:: console

   $ odoo-code pin --owl=<identifier>

The same command returns the instance to the version noted before an update.

.. note::
   Returning to an earlier version does not undo the changes that the update made in the database. If
   data must be restored as well, use a :ref:`backup <eyssen-cloud/backups>`.

.. _eyssen-cloud/eyssen-code/problems:

If an update fails
==================

**The module update fails**
   The message `module update failed: the pin is NOT moved` is displayed, and the servers keep their
   code. The cause is in the lines above the message. It is often a private module that is not
   compatible with the new version. Correct the module and run the command again.

**A server does not start with the new code**
   The server returns to the previous code by itself, and the other servers do not try the new version.
   ``odoo-code pods`` displays the `rolled back` and `held` states. Read the log, correct the problem,
   and pin a working version.

**Another update is running**
   Two updates never run on a database at the same time. The second one waits until the first one is
   finished.

If the problem persists, `contact eYssen <https://www.eyssen.com/contactus>`_ and send the output of
``odoo-code status`` and ``odoo-code pods``.

.. _eyssen-cloud/eyssen-code/major:

Move to a new major version
===========================

``odoo-code`` changes the version of the eYssen code within the same major version. To
move to a new major version, `contact eYssen <https://www.eyssen.com/contactus>`_.
