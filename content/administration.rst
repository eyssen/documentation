:nosearch:
:show-content:
:hide-page-toc:
:show-toc:

===================
Database management
===================

These guides provide instructions on how to install and maintain eYssen databases.

.. seealso::
    :doc:`History of Versions <administration/supported_versions>`

Installation
============

Depending on the intended use case, there are multiple ways to install eYssen - or not install it at
all.

- :doc:`eYssen Cloud <administration/eyssen_cloud>` is the easiest way to use eYssen in production
  or to try it. eYssen runs the servers and the backups. :doc:`Shared hosting
  <administration/eyssen_cloud/shared>` suits companies that use the standard apps, and
  :doc:`private hosting <administration/eyssen_cloud/private>` suits companies that need custom
  modules.

- :doc:`Source install <administration/on_premise/source>` runs eYssen on your own server, directly
  from the source code. It suits companies that operate their own servers, and developers who create
  modules. It also allows running multiple versions of eYssen on the same system.

.. toctree::
    :titlesonly:

    administration/eyssen_cloud
    administration/on_premise
    administration/hosting
    administration/neutralized_database
    administration/supported_versions
    administration/mobile
