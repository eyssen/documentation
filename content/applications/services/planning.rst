:show-content:

========
Planning
========

The **Planning** application plans the shifts of the employees on *workplaces* and *roles*, on a
time line, and then follows what really happened. It is made for businesses that run sites with
shifts: shops, warehouses, restaurants, production halls.

The work is organized in two layers:

- the **plan** layer is the roster: draft shifts that planners create on the :doc:`planner
  <planning/planner>`, change and then *publish*, so that the employees are told. Shifts can be
  drawn one by one or generated from :doc:`rotation patterns <planning/rotation>`;
- the **actual** layer records what happened. When a shift starts, a shift leader opens a
  :doc:`shift session <planning/shift_sessions>` for the site: the published plan of the session is
  copied into the actual layer, and the leader marks who came, who was late or absent, who moved to
  another workplace and who was called in. The *Planned versus actual* report compares the two
  layers. The actual layer is optional: it exists only while :guilabel:`Keep plan and actual apart`
  is switched on in the :ref:`settings <planning/settings>`. It is off on a new database.

The planner warns, but never blocks a change: a missing skill, a double booking, work outside the
working time of the employee (or during a time off) is displayed as a warning on the shift.
:doc:`Working-time rules <planning/working_time_rules>` go further: they check rest, hours and
consecutive days, and show their breaches on the planner. A breach of a rule set to
:guilabel:`Blocking` stops the *publishing* of the shifts concerned, until the shifts are changed or
a planning administrator overrides the breach. No rule exists until an administrator creates one or
loads a rule set.

On employee rows, the planner also shows the :doc:`hour quota <planning/hour_quota>` of the people
who work with flexible hours: the hours planned against the hours due in each week, month or frame
of weeks. With the :doc:`Time Off <planning/time_off>` application, time off shows on the planner
and lowers the hours due; with the :doc:`Attendances <planning/attendance>` application, check-ins
and check-outs fill the actual layer.

Start with the :doc:`configuration <planning/configuration>`: workplaces, roles, shift types and
settings.

.. screenshot:: services-planning-planner
   :menu: Planning ‣ Planner
   :shows: The planner in the week scale, with one row per employee, shift bars colored by shift type, a striped draft bar, an outlined bar "changed since publication" and a bar with a warning, a bar with a rule breach marker and chips under an employee name; the toolbar with Today, Day/Week/Month and the Rows switch (Employee, Workplace, Role).
   :highlight: The toolbar and the three kinds of bars (red frames).
   :data: Demo company "YourCompany"; workplace "Warehouse" with two sub-workplaces, six employees, shifts "Morning", "Afternoon" and "Night".
   :notes: English UI, light theme, 1440px width, full window.

Access rights
=============

The access rights of the application are set in :menuselection:`Settings --> Users & Companies -->
Users`, in the :guilabel:`Planning` section. Each level includes the previous one.

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Access right
     - What the user can do
   * - :guilabel:`User: own shifts`
     - See the :guilabel:`My shifts` menu, and, depending on the :ref:`setting <planning/settings>`,
       the published shifts of the company or only their own.
   * - :guilabel:`Shift leader`
     - Read the :guilabel:`Planner` of the workplaces they lead, and the rotation patterns of their
       people. When the plan and the actual are kept apart: open and run the :doc:`shift sessions
       <planning/shift_sessions>` of the sites they lead, read the sessions of the sites they work
       in, and read the :guilabel:`Actual` layer and the :guilabel:`Planned versus actual` report
       of their sites.
   * - :guilabel:`Planner`
     - Use the :guilabel:`Planner`, create, change and :ref:`publish <planning/publish>` the
       shifts, configure the workplaces, roles, shift types, :doc:`rotation patterns
       <planning/rotation>` and the people on them, and generate their shifts. Read the
       :doc:`working-time rules <planning/working_time_rules>` and the :guilabel:`Rule breaches`,
       the :doc:`Hour quota <planning/hour_quota>` report, and every session of their companies.
   * - :guilabel:`Administrator`
     - Everything above, plus the :guilabel:`Settings` of the application, creating and changing
       the working-time rules, loading a rule set, overriding rule breaches, reopening a closed
       session and deleting an empty one.

All the data is limited to the companies the user is working in.

.. toctree::
   :titlesonly:

   planning/configuration
   planning/planner
   planning/rotation
   planning/hour_quota
   planning/working_time_rules
   planning/shift_sessions
   planning/attendance
   planning/time_off
