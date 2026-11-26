========
Map view
========

The *map* view displays records on a map, at the address of their contact. It is one of the views
of the view switcher, next to the list, kanban or form views, and is shown with the
:icon:`fa-map-marker` (:guilabel:`Map`) icon.

The map view is available on:

- the contacts (:menuselection:`Contacts` application and the customers of the :doc:`CRM
  </applications/sales/crm>`): a pin per contact;
- the pipeline, the leads and the opportunities of the CRM: a pin at the address of the customer of
  each lead;
- the equipment of :doc:`Equipment Management </applications/services/equipment>`: a pin at the
  location address of the equipment, or at the address of its customer when the location has no
  coordinates.

.. screenshot:: general-map-view-contacts
   :menu: Contacts ‣ Map
   :shows: The map view of the contacts, with pins on an OpenStreetMap background, a pop-up open on one pin listing a contact, and the side panel with the "Geolocate addresses" button and the list of contacts by address.
   :highlight: The side panel (red frame).
   :data: Demo contacts of "YourCompany HU" with coordinates.
   :module: map_view, contacts
   :notes: English UI, light theme, 1440px width, full window.

Reading the map
===============

- Each pin stands for an address. Click a pin to open a pop-up with the name and the address of the
  contact, and the list of records located there (several records of the same contact or of
  contacts at the same address share one pin). Click a record in the pop-up, or in the side panel,
  to open it.
- The side panel on the right lists the same addresses and records. The filters and the search bar
  of the view apply to the map: only the records found are pinned (up to 2,000 records).
- Under the :guilabel:`Geolocate addresses` button, the number of records :guilabel:`without
  coordinates` is displayed. They cannot be pinned until the coordinates of their contact are known.

Pin the records without coordinates
-----------------------------------

Click :guilabel:`Geolocate addresses` to compute the latitude and the longitude of the contacts that
have none, from their address. To keep the geocoding service from being overloaded, one click
processes at most 40 contacts: click again to continue. The contacts that already have coordinates
are never changed. The coordinates of a single contact can also be computed from its form (see
:doc:`integrations/geolocation`).

.. note::
   The :guilabel:`Geolocate addresses` button uses the service chosen in the :doc:`geolocation
   settings <integrations/geolocation>`. The feature must be enabled in :menuselection:`Settings
   --> General Settings --> Integrations --> Geo Localization`.

Map provider
============

The maps provided with eYssen ERP use OpenStreetMap, which needs no setting. A map can also be
configured to use Google Maps: it then reuses the API key entered for the geolocation in
:menuselection:`Settings --> General Settings --> Integrations`. Without a key, the map displays
:guilabel:`Add a Google Maps key in Settings to use this map.`. When the map library cannot be
loaded (e.g., without an Internet connection), the map displays :guilabel:`The map library did not
load.`.
