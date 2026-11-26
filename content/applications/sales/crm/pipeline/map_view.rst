=========================================
Show contacts and opportunities on a map
=========================================

The **map view** pins your contacts and your leads and opportunities on a map, so you can see where
your customers are before planning a visit or a delivery round. It is one of the view switcher
buttons in:

- the :guilabel:`Contacts` app and the :guilabel:`Customers` list of the *CRM* app: each pin is a
  contact;
- the :guilabel:`My Pipeline`, :guilabel:`Leads` and :guilabel:`Opportunities` views of the *CRM*
  app: each pin is the :guilabel:`Customer` of the lead or opportunity.

The map is drawn with OpenStreetMap, so nothing has to be configured. It follows the search bar:
filter or group the records first, and the map shows what is left.

.. screenshot:: sales-crm-map-view
   :menu: CRM ‣ Sales ‣ My Pipeline ‣ Map view
   :shows: The map view of the pipeline: pins on an OpenStreetMap map, the search bar on top and the
      side panel with the "Geolocate addresses" button, the "without coordinates" count and the
      customers with their opportunities listed by name.
   :highlight: The "Geolocate addresses" button and the "without coordinates" count (red frames).
   :data: Ten opportunities of customers in Hungary, three of them without coordinates.
   :notes: English UI, light theme, 1440px width, full page.

The side panel next to the map lists the pinned customers with their address and, under each, the
records (contacts, opportunities) found there; click a name to open the record.

Contacts without coordinates
============================

A contact can only be pinned when its address has coordinates. The panel shows how many records are
shown :guilabel:`without coordinates`. Click :guilabel:`Geolocate addresses` to look the coordinates
up from the addresses. One click processes at most 40 contacts that have no coordinates yet; contacts
that already have coordinates are not changed. Click the button again to continue with the rest.

.. note::
   If the map library cannot be loaded, the map area shows a message instead of the map.
