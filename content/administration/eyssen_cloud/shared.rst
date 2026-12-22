==============
Shared hosting
==============

On shared hosting, several instances run on the same servers with the same version of the eYssen
code. Each instance has its own database, files, users, and address. The data of one instance is not
accessible from another.

eYssen operates the servers and the code. There is no server to configure, and all work is done in
the web interface.

.. _eyssen-cloud/shared/updates:

Updates
=======

eYssen updates the code for all instances of the shared servers together. During an update, only the
modules whose code changed are updated in each database. The servers restart one after another, so
the instances stay available.

No action is needed from you. Reload the browser page after an update to load the new version of the
interface.

.. _eyssen-cloud/shared/limits:

Limitations
===========

The following are not available on shared hosting, because the code is common to all instances:

- custom modules and third-party modules that are not part of the eYssen code
- importing a module from a ZIP file
- VS Code, the command line, and direct database access
- choosing the date of an eYssen code update

If you need any of these, move the instance to :doc:`private hosting <private>`. The database and the
files are kept. See :ref:`hosting/change-solution`.
