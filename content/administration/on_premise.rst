:show-content:

==========
On-premise
==========

You can download eYssen and use it on your own server free of charge. No subscription is needed.

.. _on-premise/duplicate:

Duplicate a database
====================

Duplicate a database by accessing the database manager on your server
(`<odoo-server>/web/database/manager`). Typically, you want to duplicate your production database
into a neutralized testing database. It can be done by checking the neutralize box when prompted,
which executes all :file:`neutralize.sql` scripts for every installed module.

.. toctree::

   on_premise/source
   on_premise/update
   on_premise/deploy
   on_premise/email_gateway
   on_premise/geo_ip
