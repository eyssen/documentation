=========================================
Show contacts and opportunities on a map
=========================================

The **map view** pins your contacts and your leads and opportunities on a map, so you can see where
your customers are before planning a visit or a delivery round. How the map works (the pins, the
pop-ups, the side panel, the :guilabel:`Geolocate addresses` button and the map provider) is
described on the general :doc:`map view </applications/general/map_view>` page. This page only lists
what is specific to the CRM.

In the CRM, the map is one of the view switcher buttons in:

- the :guilabel:`Customers` list of the *CRM* app: each pin is a contact;
- the :guilabel:`My Pipeline`, :guilabel:`Leads` and :guilabel:`Opportunities` views of the *CRM*
  app: each pin is the :guilabel:`Customer` of the lead or opportunity. In the side panel, the
  customers are listed with their opportunities under them.

The map follows the search bar: filter or group the opportunities first (by salesperson, stage or
sales team, for example), and the map shows what is left.

.. screenshot:: sales-crm-map-view
   :menu: CRM ‣ Sales ‣ My Pipeline ‣ Map view
   :shows: The map view of the pipeline: pins on an OpenStreetMap map, the search bar on top and the
      side panel with the "Geolocate addresses" button, the "without coordinates" count and the
      customers with their opportunities listed by name.
   :highlight: The "Geolocate addresses" button and the "without coordinates" count (red frames).
   :data: Ten opportunities of customers in Hungary, three of them without coordinates.
   :notes: English UI, light theme, 1440px width, full page.

An opportunity is pinned only when its customer has coordinates. If the panel shows records
:guilabel:`without coordinates`, click :guilabel:`Geolocate addresses`; see
:doc:`/applications/general/map_view` for how it works and its limits.
