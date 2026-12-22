=======
Hosting
=======

.. _hosting/change-solution:

Change hosting solution
=======================

A database can be moved between the :doc:`shared <eyssen_cloud/shared>` and :doc:`private
<eyssen_cloud/private>` hosting of eYssen Cloud, and between eYssen Cloud and an :doc:`on-premise
<on_premise>` server. The database is not available during the move, so choose a time when nobody is
working.

From on-premise to eYssen Cloud
===============================

.. important::
   - Shared hosting is *not* compatible with **custom modules**, i.e., modules that are not part of
     the eYssen code. Uninstall them first, or choose private hosting.
   - The database must run Odoo 18.0. A database with an earlier version must be upgraded
     first.

#. For shared hosting, create a :ref:`duplicate of the database <on-premise/duplicate>` and
   uninstall all custom modules in the duplicate.
#. Use the database manager to create a backup in the *zip* format, which includes the filestore.
#. `Contact eYssen <https://www.eyssen.com/contactus>`_ to agree on the type of hosting, the address
   of the instance, the date of the move, and how to send the backup.
#. For private hosting, copy the custom modules to the instance. See
   :doc:`eyssen_cloud/private/private_code`.

.. warning::
   A backup contains all the data of the company. Do not send it by email.

From shared to private hosting
==============================

`Contact eYssen <https://www.eyssen.com/contactus>`_. The database, the files, and the users are
kept. After the move, you can add custom modules and use VS Code.

From private to shared hosting
==============================

The move is possible if:

- there are no modules in the private code, and none of the installed modules come from it;
- no module was imported from a ZIP file; and
- the eYssen code of the instance is not newer than that of the shared servers.

Uninstall the custom modules and remove them from :file:`~/code/user`, then `contact eYssen
<https://www.eyssen.com/contactus>`_.

From eYssen Cloud to on-premise
===============================

#. `Contact eYssen <https://www.eyssen.com/contactus>`_ and request a full backup of the database.
   It is a standard Odoo backup that contains the database and the filestore.
#. For private hosting, download the content of :file:`~/code/user` in VS Code, or push it to your
   own repository.
#. Install the eYssen code and the custom modules on the server. It must be at least as recent as
   the version used on eYssen Cloud.
#. Restore the backup from the database manager of the server.
