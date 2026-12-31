==================================
EKÁER notifications (Hungary)
==================================

In Hungary, the road transport of goods subject to the Electronic Public Road Trade Control System
(*EKÁER*) has to be notified to the tax authority (NAV) before the transport starts. eYssen creates
these notifications from the warehouse transfers, sends them to the EKÁER service of the NAV, and
follows them until they are finalized: the NAV returns the EKÁER number (*TCN*) of the
notification, and the modifications, corrections, deletions, and the finalization at arrival are sent
from the same record.

.. note::
   - To switch the feature on, go to :menuselection:`Accounting --> Configuration --> Settings` and
     enable :guilabel:`EKAER` in the :guilabel:`Hungarian Invoicing` section. It also installs the
     *Inventory* app and the delivery methods. The section belongs to the :doc:`Hungarian localization
     <../../../finance/fiscal_localizations/hungary>`. Switching the feature off deletes all the
     notifications with their EKÁER numbers.
   - The notifications are found in :menuselection:`Inventory --> Operations --> EKAER
     Notifications`. Inventory users can create, edit, and send them; deleting a notification record
     in eYssen is reserved for inventory administrators.
   - The access data of the EKÁER service can only be seen and changed by administrators (access
     right :guilabel:`Administration: Settings`).

.. _inventory/ekaer/configuration:

Configuration
=============

Go to :menuselection:`Inventory --> Configuration --> Settings`, to the :guilabel:`EKAER Reporting`
block (displayed for Hungarian companies). In the :guilabel:`EKAER Notification` setting, tick
:guilabel:`EKAER Reporting`, then set:

- :guilabel:`Mode`: :guilabel:`Test Mode` sends the notifications to the test service of the NAV,
  :guilabel:`Live Reporting` to the live (production) service;
- :guilabel:`Do not report to EKAER`: the XML message is built but not sent. Use it only for tests:
  no notification reaches the NAV.

Then, enter the access data of the EKÁER user of the company
under :guilabel:`Live Access` (:guilabel:`User (Live)`, :guilabel:`Password (Live)`,
:guilabel:`Signature Key (Live)`) and, for tests, under :guilabel:`Test Access` (:guilabel:`User
(Test)`, :guilabel:`Password (Test)`, :guilabel:`Signature Key (Test)`). The credentials of the
selected :guilabel:`Mode` are used. Click :guilabel:`Save`.

.. screenshot:: inventory-ekaer-settings
   :menu: Inventory ‣ Configuration ‣ Settings
   :shows: The "EKAER Reporting" block of the Inventory settings, with "EKAER Reporting" ticked, the
      "Mode" set to "Test Mode", the "Do not report to EKAER" checkbox, and the "Live Access" and
      "Test Access" settings with their user, password, and signature key fields.
   :highlight: The "Mode" field and the "Test Access" setting (red frames).
   :data: Test credentials filled in with throw-away values.
   :module: l10n_hu_ekaer
   :notes: English UI, light theme, 1440px width, crop to the block; use a throw-away secret.

The same settings are available on the form of a Hungarian company (:menuselection:`Settings -->
Users & Companies --> Companies`): the :guilabel:`EKAER Reporting` toggle next to the company
registry, and the :guilabel:`EKAER Reporting` tab with the :guilabel:`General`, :guilabel:`Live
Access`, and :guilabel:`Test Access` groups. In a multi-company database, each company has its own
settings and credentials.

The company must have its Hungarian tax number: the NAV identifies the notifying company with the
first eight digits of it. Without it, or without the user and password of the selected mode, the
sending is stopped with *The Hungarian VAT number of the company is not set.* or *EKAER credentials
are not set. Please check the Settings.*

.. note::
   Nothing is sent to the NAV while the :guilabel:`EKAER Reporting` option of the company is off: the
   sending buttons and :guilabel:`Query` are hidden on the notifications. The :guilabel:`EKAER
   Notification` button of the transfers and the menu are available without it, so notifications can be
   prepared in advance.

.. important::
   When a copy of the database is neutralized (e.g., a test or staging copy), the EKÁER reporting is
   switched off: the :guilabel:`Mode` is set back to :guilabel:`Test Mode`, the live credentials are
   removed, and :guilabel:`Do not report to EKAER` is ticked. The test credentials are kept.

The product data used
---------------------

Every item of a notification needs the customs tariff number (VTSZ) of its product. The notification
takes it from the :guilabel:`VTSZ`, :guilabel:`KN`, or :guilabel:`HS Code` of the product (see
:ref:`the products of the Hungarian localization <localizations/hungary/products>`): the first of
these codes that holds at least eight digits gives the VTSZ, and its first eight digits are sent
(e.g., `6103 43 00 00` gives `61034300`). Shorter codes are skipped.

The weight of an item is the :guilabel:`Weight` of the product multiplied by the quantity, so the
weight of the products should be set. The loading and unloading places are the addresses of the
partners and of the warehouses: their street must contain a house number.

.. _inventory/ekaer/create:

Create a notification from a transfer
=====================================

Open a receipt, a delivery, or an internal transfer that is not in the :guilabel:`Draft` or
:guilabel:`Cancelled` status, and click :guilabel:`EKAER Notification`. The notification is created
in :guilabel:`Draft` and opened, with:

- the :guilabel:`Transport Direction`: :guilabel:`Domestic` when the partner of the transfer is in
  the country of the company (and for internal transfers), otherwise :guilabel:`Import (Inbound)`
  for a receipt and :guilabel:`Export (Outbound)` for a delivery;
- the parties: for a receipt, the vendor is the :guilabel:`Seller` and the company the
  :guilabel:`Recipient`; for the other transfers, the company is the :guilabel:`Seller` and the
  partner of the transfer the :guilabel:`Recipient`;
- one delivery plan for the transfer, with its :guilabel:`Loading Place` and :guilabel:`Unloading
  Place`: for a receipt, the vendor and the address of the receiving warehouse; for a delivery, the
  address of the shipping warehouse and the customer; for an internal transfer, the addresses of the
  two warehouses;
- one item per operation of the transfer, with the product, the :guilabel:`Weight (kg)`, the
  :guilabel:`Value (HUF)`, and the :guilabel:`Transport Purpose` :guilabel:`Sale / Purchase`.

The quantity of an item is the quantity of the operation, or its demand when nothing is reserved
yet. Its value is the net value in HUF: the net price of the sales order line, otherwise the unit
price of the operation (the purchase price on a receipt), otherwise the sales price of the product,
converted to HUF at the rate of the scheduled date of the transfer.

The :guilabel:`EKAER` smart button of the transfer opens its notifications.

.. screenshot:: inventory-ekaer-picking-button
   :menu: Inventory ‣ Operations ‣ Deliveries ‣ (a ready delivery to a foreign customer)
   :shows: A delivery order form with the "EKAER Notification" button in the header and the "EKAER"
      smart button showing 1.
   :highlight: The "EKAER Notification" button (red frame).
   :data: Delivery WH/OUT/00012 to an Austrian customer, two products.
   :module: l10n_hu_ekaer
   :notes: English UI, light theme, 1440px width.

.. note::
   For the :doc:`internal transfers between warehouses <../warehouses_storage/multi_warehouse>`, the
   :guilabel:`EKAER Notification` button is also in the header of their transfers, once the
   transfer is done.

A notification can also be created from :menuselection:`Inventory --> Operations --> EKAER
Notifications` with :guilabel:`New`. In the :guilabel:`Delivery Plans` tab, add a line and select a
:guilabel:`Transfer`: its items are filled in (selecting another transfer replaces them). The first
transfer fills the :guilabel:`Transport Direction`, the :guilabel:`Seller`, and the
:guilabel:`Recipient` when they are empty. Several transfers can be grouped in one notification:
once a transfer is selected, the other plans offer only the transfers with the same partner and
operation type. Before that, the list follows the direction: the receipts of the seller for an
import, the deliveries to the recipient for an export, and the transfers of the recipient for a
domestic transport.

.. _inventory/ekaer/form:

The notification
================

The :guilabel:`Reference` (`EK000001`, ...) is given at the creation. The :guilabel:`TCN (Trade Card
Number)` returned by the NAV is shown under it once the notification is sent.

- :guilabel:`Transport Data`: :guilabel:`Date`, :guilabel:`Transport Direction`,
  :guilabel:`Notification Type` (:guilabel:`Normal` or :guilabel:`Simplified`),
  :guilabel:`Sequence`, :guilabel:`Seller Arranges Transport`, :guilabel:`Carrier EKAER ID` and
  :guilabel:`Carrier Name`, and :guilabel:`Carrier May Modify` (shown with a carrier EKÁER ID).
- :guilabel:`Parties`: :guilabel:`Seller`, :guilabel:`Recipient`, and :guilabel:`Company`. The NAV
  receives the name, the address, the country, and the tax number of the parties: the eight-digit
  tax number for Hungarian partners, the EU VAT number with its country prefix (e.g.,
  `DE811115368`) for foreign partners.
- :guilabel:`Vehicle` (:guilabel:`Vehicle Plate Number`, :guilabel:`Vehicle Country`) and
  :guilabel:`Trailer` (:guilabel:`Trailer Plate Number`, :guilabel:`Trailer Country`). The country
  is sent with the vehicle country code of the NAV (e.g., `H` for Hungary, `D` for Germany).
- :guilabel:`Loading Date` and :guilabel:`Arrival Date`.
- :guilabel:`Modification Reason`: shown once the notification is sent. The NAV requires it for a
  modification, a correction, or a deletion: it is sent as the reason of the changed vehicle and
  item data, or of the deletion. It is emptied after a successful sending.

The :guilabel:`Items` tab lists the items of all the delivery plans: the :guilabel:`Transfer`, the
number (:guilabel:`#`), the :guilabel:`Product` and :guilabel:`Product Name`, the :guilabel:`VTSZ
Code`, :guilabel:`KN Code`, and :guilabel:`HS Code`, the :guilabel:`Transport Purpose`
(:guilabel:`Sale / Purchase`, :guilabel:`Contract Work`, or :guilabel:`Other`), the
:guilabel:`Weight (kg)`, the :guilabel:`Value (HUF)`, and, as optional columns, the
:guilabel:`Weight Change Reason` and :guilabel:`Value Change Reason`. An item without any code is
shown in red.

.. tip::
   The codes of the items are those of the product: a VTSZ, KN, or HS code entered on an item is
   saved on the product, also by inventory users who cannot edit the products otherwise.

The form of a delivery plan (open a line of the :guilabel:`Delivery Plans` tab) shows its items with
further optional columns: :guilabel:`Batch Number`, :guilabel:`ADR Number`, :guilabel:`Expiration
Date`, :guilabel:`Factory Number`, :guilabel:`Importer Item Number`, and :guilabel:`VAT Guarantee
Exemption`.

.. screenshot:: inventory-ekaer-form
   :menu: Inventory ‣ Operations ‣ EKAER Notifications ‣ (a notified notification)
   :shows: An EKAER notification in the "Notified" status with its TCN under the reference, the
      Transport Data, Parties, Vehicle and Trailer groups, the Modification Reason field, and the
      Items tab with two items (VTSZ code, transport purpose, weight, value).
   :highlight: The header buttons and the TCN (red frames).
   :data: Notification EK000014, export to Austria, vehicle ABC-123 (H), TCN E0000000000000.
   :module: l10n_hu_ekaer
   :notes: English UI, light theme, 1440px width.

.. _inventory/ekaer/send:

Send and follow a notification
==============================

The buttons of the header send the notification to the NAV and change its :guilabel:`Status`:

.. list-table::
   :header-rows: 1
   :widths: 24 30 46

   * - Button
     - Available in
     - Effect
   * - :guilabel:`Send Notification`
     - :guilabel:`Draft`
     - Sends the notification, after a confirmation. The NAV returns the TCN, and the status
       becomes :guilabel:`Notified`.
   * - :guilabel:`Send Again`
     - :guilabel:`Draft`, when the NAV did not answer the first sending
     - Sends the notification once more, after a confirmation (see
       :ref:`inventory/ekaer/no-answer`).
   * - :guilabel:`Send Modification`
     - :guilabel:`Notified`, :guilabel:`Modified`
     - Sends the changed data (vehicle, items, ...). Requires the :guilabel:`Modification Reason`.
       The status becomes :guilabel:`Modified`.
   * - :guilabel:`Finalize`
     - :guilabel:`Notified`, :guilabel:`Modified`
     - Closes the notification at arrival, after a confirmation (this cannot be undone). The
       :guilabel:`Arrival Date` is sent, or today's date when it is empty. The status becomes
       :guilabel:`Finalized`.
   * - :guilabel:`Correct`
     - :guilabel:`Notified`, :guilabel:`Modified`, :guilabel:`Finalized`
     - Sends a correction of the data. Requires the :guilabel:`Modification Reason`. The status
       becomes :guilabel:`Corrected`.
   * - :guilabel:`Delete at NAV`
     - :guilabel:`Notified`, :guilabel:`Modified`
     - Deletes the notification at the NAV, after a confirmation. Requires the
       :guilabel:`Modification Reason`. The status becomes :guilabel:`Deleted`.
   * - :guilabel:`Query`
     - Every notification with a TCN
     - Asks the NAV for the status of the notification and updates it.
   * - :guilabel:`Reset to Draft`
     - :guilabel:`Deleted` (:ref:`developer mode <developer-mode>` only)
     - Puts the notification back to :guilabel:`Draft`.

The status :guilabel:`Inactive` means that the NAV closed the notification because it was not
finalized in time. A :guilabel:`Corrected` notification can only be queried.

In a modification or a correction, the items already known by the NAV are sent as modified, and the
items added since the last sending as new ones. The :guilabel:`Weight Change Reason` and
:guilabel:`Value Change Reason` of an item default to the :guilabel:`Modification Reason`.

Checks before sending
---------------------

Before sending, modifying, or correcting a notification, eYssen checks its items and refuses to send
it when:

- a product has no eight-digit VTSZ, KN, or HS code: *The following products have no 8-digit VTSZ,
  KN or HS code: ... Please fill one in on the Items tab!*;
- an item has no value: *The following products have no value: ... Please fill in their value on the
  Items tab!*;
- in a :guilabel:`Domestic` notification, an item has another :guilabel:`Transport Purpose` than
  :guilabel:`Sale / Purchase`: *The transport purpose of a domestic notification can only be Sale /
  Purchase.*;
- the address of a loading or unloading place has no house number: *The address of ... has no house
  number (...). The NAV requires the street and the house number of every loading and unloading
  place.*;
- the :guilabel:`Modification Reason` is empty, for a modification, a correction, or a deletion.

The phone number of a loading or unloading place is sent in international format (e.g.,
`+36301234567`); a phone number that cannot be converted is left out.

Errors and log
--------------

When the NAV rejects a request, its error message is displayed in a *NAV API Error* notification,
and the status of the notification does not change. When :guilabel:`Do not report to EKAER` is
ticked, an *EKAER Sending Disabled* notification reminds that nothing was sent. The :guilabel:`Log`
tab keeps the :guilabel:`Last Error`, the XML of the :guilabel:`Last Request` (the access data are masked), and
the XML of the :guilabel:`Last Response`. The notification also has a chatter for messages and activities.

.. _inventory/ekaer/no-answer:

When the NAV does not answer
----------------------------

If the connection breaks off after the request was sent, or the answer cannot be read, the NAV may
have received the request. The notification then shows the warning *The NAV may have received the
last request, but there is no usable answer*, with the name of the request. Look for the
notification at the NAV before sending anything again:

- If a first sending arrived, do not send it again: a second sending could create a second notification
  at the NAV. If it did not arrive, click :guilabel:`Send Again`.
- After a finalization or a deletion, click :guilabel:`Query`: the status returned by the NAV shows
  whether it was carried out, and the warning disappears.
- After a modification or a correction, compare the data at the NAV, and send it again if needed.

While a request is waiting for its answer, no other request can be sent about the same notification.
The :guilabel:`Without an Answer` filter of the list finds the notifications concerned.

.. screenshot:: inventory-ekaer-no-answer
   :menu: Inventory ‣ Operations ‣ EKAER Notifications ‣ (a draft notification whose sending got no answer)
   :shows: A draft EKAER notification with the yellow warning about the missing answer above the form and the
      "Send Again" button in the header.
   :highlight: The warning and the "Send Again" button (red frames).
   :data: Draft notification with "Without an Answer" = Notification; EKAER Reporting enabled in Test Mode.
   :module: l10n_hu_ekaer
   :notes: English UI, light theme, 1440px width, crop to the header and the first groups.

Automatic status update
-----------------------

The scheduled action :guilabel:`EKAER: Refresh the status of open notifications` runs once a day and
queries the NAV for every :guilabel:`Notified`, :guilabel:`Modified`, or :guilabel:`Corrected`
notification of the companies with :guilabel:`EKAER Reporting` enabled. A notification finalized,
deleted, or made inactive at the NAV gets the :guilabel:`Finalized`, :guilabel:`Deleted`, or
:guilabel:`Inactive` status in eYssen.

Find the notifications
======================

In :menuselection:`Inventory --> Operations --> EKAER Notifications`, the list shows the
:guilabel:`Reference`, :guilabel:`Date`, TCN, :guilabel:`Transport Direction`, :guilabel:`Seller`,
:guilabel:`Recipient`, :guilabel:`Vehicle Plate Number`, and :guilabel:`Status`. The search can be
done on the reference, the TCN, the parties, and the plate number, with the :guilabel:`Draft`,
:guilabel:`Reported`, :guilabel:`Finalized`, :guilabel:`Import`, :guilabel:`Export`, and
:guilabel:`Domestic` filters, and the notifications can be grouped by :guilabel:`Status`,
:guilabel:`Transport Direction`, or :guilabel:`Date`.

.. seealso::
   - :doc:`delivery_slips`: the :guilabel:`Transport Registration Number` printed on the delivery slip is a
     separate text field; it is not filled in from the notification.
   - :doc:`../../../finance/fiscal_localizations/hungary`
