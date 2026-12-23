.. _setup/update:

==============
Bugfix updates
==============

Introduction
============

In order to benefit from the latest improvements, security fixes, bug corrections and
performance boosts, you may need to update your eYssen installation from time to time.

This guide only applies to eYssen on your own server. On eYssen Cloud, see the updates of
:doc:`shared hosting <../eyssen_cloud/shared>` and of :doc:`private hosting
<../eyssen_cloud/private/eyssen_code>`.

The terminology surrounding software updates is often confusing, so here are some preliminary
definitions:

Updating (an eYssen installation)
  Refers to the process of obtaining the latest revision of the source code of the version you use.
  For example, updating your eYssen 18 to the latest revision. The source code can be restored by
  going back to the previous revision.

Upgrading (an eYssen database)
  Refers to a complex data processing operation where the structure and contents of your
  database is permanently altered to make it compatible with a new version of eYssen.
  This operation is irreversible. Historically, this process has also been known as a "migration"
  because it involves moving data around inside the database, even though the database may end up at
  the same physical location after the upgrade.

This page describes the typical steps needed to *update* an eYssen installation to the latest
revision. If you want to upgrade a database to a new version, `contact eYssen
<https://www.eyssen.com/contactus>`_.

In a nutshell
=============

Updating eYssen is accomplished by replacing the source code with its latest revision, and by
updating the installed modules. Your data is preserved.

Updating is also most appropriately accomplished by the person who deployed eYssen initially,
because the procedure is very similar to the :doc:`installation <source>`.

Step 1: Make a backup of your database
======================================

The update procedure is quite safe and should not alter your data. However it's always best to take
a full database backup before performing any change on your installation, and to store it somewhere
safe, on a different computer.

If you have not disabled the database manager screen (see :ref:`here <security>` why you should), you
can use it (link at bottom of your database selection screen) to download a backup of your
database(s). If you disabled it, use the same procedure than for your usual backups.

Step 2: Get the latest source code
==================================

Choose the method that matches your current installation.

Git
---

If you have cloned the `eYssen repository <https://github.com/eyssen/eyssen>`_, change into its
directory and run the following commands::

     git fetch
     git rebase --autostash

The last command may encounter source code conflicts if you had edited the eYssen source code
locally. The error message will give you the list of files with conflicts, and you will need to
resolve the conflicts manually, by editing them and deciding which part of the code to keep.

Archive
-------

If you have downloaded the source code as a ZIP archive, download the latest archive from the
`eYssen repository <https://github.com/eyssen/eyssen>`_ and extract it to a temporary location on
your server. Then, replace the directory of your current installation with the extracted one.

Watch out for any specific configuration files that you may have manually copied or modified in the
old directory, and copy them over to the new one.

Step 3: Update the modules
==========================

Stop the server, install the dependencies again (see :ref:`install/dependencies`), and update the
modules of the database, where `mydb` is the name of the database::

     python3 odoo-bin --addons-path=addons -d mydb -u all --stop-after-init

Finally, start the server again.
