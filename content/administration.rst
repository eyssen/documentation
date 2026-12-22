:nosearch:
:show-content:
:hide-page-toc:
:show-toc:

===================
Database management
===================

These guides provide instructions on how to install and maintain Odoo databases.

.. seealso::
    :doc:`History of Versions <administration/supported_versions>`

Installation
============

Depending on the intended use case, there are multiple ways to install Odoo - or not install it at
all.

- :doc:`eYssen Cloud <administration/eyssen_cloud>` is the easiest way to use Odoo in production or to
  try it. eYssen runs the servers and the backups. :doc:`Shared hosting
  <administration/eyssen_cloud/shared>` suits companies that use the standard apps, and
  :doc:`private hosting <administration/eyssen_cloud/private>` suits companies that need custom modules.

- :doc:`Packaged installers <administration/on_premise/packages>` are suitable for testing Odoo and
  developing modules. They can be used for long-term production with additional deployment and
  maintenance work.

- :doc:`Source install <administration/on_premise/source>` provides greater flexibility, as it
  allows, for example, running multiple Odoo versions on the same system. It is adequate to develop
  modules and can be used as a base for production deployment.

- A `Docker <https://hub.docker.com/_/odoo/>`_ base image is available for development or
  deployment.

.. toctree::
    :titlesonly:

    administration/eyssen_cloud
    administration/on_premise
    administration/hosting
    administration/neutralized_database
    administration/supported_versions
    administration/mobile
