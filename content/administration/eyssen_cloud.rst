:show-content:

============
eYssen Cloud
============

eYssen Cloud is the hosting platform of eYssen. eYssen runs the servers, the PostgreSQL database, the
file storage, and the backups, so there is nothing to install. An **instance** is one database with
its own address, users, and files.

There are two types of hosting:

- :doc:`Shared <eyssen_cloud/shared>`: several instances run on common servers and use the same
  code. eYssen manages the code and installs the updates. This type suits companies that use the
  standard apps without custom modules.
- :doc:`Private <eyssen_cloud/private>`: the instance has its own server, or several servers. You can
  add your own modules, work in a browser-based VS Code editor, and decide when to update the eYssen
  code.

.. list-table::
   :header-rows: 1
   :stub-columns: 1
   :widths: 40 30 30

   * -
     - Shared
     - Private
   * - Servers
     - Common, managed by eYssen
     - Dedicated to the instance, one or more
   * - eYssen code updates
     - Installed by eYssen
     - Started by you
   * - Custom modules
     - Not available
     - Available
   * - VS Code, shell, and database access
     - Not available
     - Available
   * - Automatic backups
     - Included
     - Included

eYssen Cloud is available with a subscription, which includes the server and extra services. Its
price depends on the number of users.

The plans, the resources, and the backup schedule of each plan are listed on the `pricing page
<https://www.eyssen.com/pricing>`_.

.. _eyssen-cloud/backups:

Backups
=======

eYssen Cloud backs up every instance automatically. A backup contains the database and the attached
files. For a private instance, it also contains the private code and records which version of the
eYssen code was running.

To restore a backup, or to get a copy of the database, `contact eYssen
<https://www.eyssen.com/contactus>`_.

.. _eyssen-cloud/staging:

Staging instances
=================

A staging instance is a separate private instance for testing. It is a copy of the production
instance, including the database, the files, and the code. The copy is a :doc:`neutralized database
<neutralized_database>`, so it does not send emails to customers or run scheduled actions.

Test new modules and eYssen code updates on a staging instance before using them in production. To
create a staging instance, or to refresh it from production, `contact eYssen
<https://www.eyssen.com/contactus>`_.

.. toctree::
   :titlesonly:

   eyssen_cloud/shared
   eyssen_cloud/private
