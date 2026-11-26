:show-content:

========
Planning
========

The **Planning** application plans the shifts of the employees on *workplaces* and *roles*, on a
time line, and then follows what really happened. It is made for businesses that run sites with
shifts: shops, warehouses, restaurants, production halls.

The work is organized in two layers:

- the **plan** layer is the roster: draft shifts that planners create, change and then *publish*, so
  that the employees are told;
- the **actual** layer records what happened. When a shift starts, a shift leader opens a *shift
  session* for the site: the published plan of the session is copied into the actual layer, and the
  leader marks who came, who was late or absent, who moved to another workplace and who was called
  in. The *Planned versus actual* report compares the two layers.

The planner warns, but never blocks: a missing skill, a double booking, work outside the working
time of the employee (or during a time off) is displayed as a warning on the shift.

.. screenshot:: services-planning-planner
   :menu: Planning ‣ Planner
   :shows: The planner in the week scale, with one row per employee, shift bars colored by shift type, a striped draft bar, an outlined bar "changed since publication" and a bar with a warning; the toolbar with Today, Day/Week/Month and the Rows switch (Employee, Workplace, Role).
   :highlight: The toolbar and the three kinds of bars (red frames).
   :data: Demo company "YourCompany HU"; workplace "Warehouse" with two sub-workplaces, six employees, shifts "Morning", "Afternoon" and "Night".
   :module: planning, web_scheduler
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
     - Open and run the :doc:`shift sessions <planning/shift_sessions>` of the sites they lead, read
       the sessions of the sites they work in, read the :guilabel:`Actual` layer and the reports of
       their sites, and read the rotation patterns of their people.
   * - :guilabel:`Planner`
     - Use the :guilabel:`Planner`, create, change and :ref:`publish <planning/publish>` the
       shifts, configure the workplaces, roles, shift types and rotation patterns, and read every
       session of their companies.
   * - :guilabel:`Administrator`
     - Everything above, plus the :guilabel:`Settings` of the application, reopening a closed
       session and deleting an empty one.

All the data is limited to the companies the user is working in.

.. toctree::
   :titlesonly:

   planning/configuration
   planning/planner
   planning/shift_sessions
   planning/time_off
