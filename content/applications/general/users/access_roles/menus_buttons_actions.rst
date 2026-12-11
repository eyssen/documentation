===================================
Menus, buttons, actions and reports
===================================

The :guilabel:`Menus`, :guilabel:`Buttons` and :guilabel:`Actions` tabs of a role remove entries of
the interface from its members. Some of them only hide; the others also refuse the call when the
web client or the external API makes it. Each section below says which.

.. _access-roles/menus:

Menus
=====

The :guilabel:`Menus` tab says: *Display only. The data behind a hidden menu is protected by the
Models tab.*

Add one line per menu:

- :guilabel:`Menu`: the menu to hide. Its sub-menus are hidden with it, and so is an application
  whose menus are all hidden.
- :guilabel:`Mode`: :guilabel:`Hidden`, or :guilabel:`No Restriction` to show again, for the
  members of this role, a menu that a parent role hides.

A hidden menu leaves the application switcher, the menu bar and the menu search. The records it
opens stay reachable in other ways (a link, another menu, a smart button): to protect them, deny
reading the model or filter the records in the :guilabel:`Models` tab (see
:doc:`models_and_records`). A role that denies reading a model also hides the menus that open it.

.. _access-roles/buttons:

Buttons
=======

The :guilabel:`Buttons` tab says: *Hidden in the views; a method button is also refused when
called by the client. A button of type Action is only hidden: to forbid the action, add an action
line. The same effect may be reachable another way.*

Find the buttons of a model
---------------------------

Save the role, then click :guilabel:`Find Buttons` in the tab:

#. Choose the :guilabel:`Model`, for example `Sales Order`, and click :guilabel:`Find Buttons`.
   The list shows every button found in the views of the model: its :guilabel:`Label`, its
   :guilabel:`Type`, the :guilabel:`Button` it is told apart by, the :guilabel:`Views` that hold
   it, and whether the role :guilabel:`Already Has a Line` for it.
#. Tick :guilabel:`Hide` on the buttons to hide from the members.
#. Click :guilabel:`Hide Selected Buttons`. A line is added for each, in mode :guilabel:`Hidden and
   Forbidden`, and the role opens again.

The buttons that no line can hold are left out of the list, and counted: *Buttons left out because
no line can hold them (a method every model has, or one the client cannot call)*.

.. screenshot:: general-access-roles-find-buttons
   :menu: Settings ‣ Users & Companies ‣ Roles ‣ (a role) ‣ Buttons tab ‣ Find Buttons
   :shows: The Find Buttons dialog for the model Sales Order, with the list of buttons (Hide,
      Label, Model, Type, Button, Views, Already Has a Line) and the "Hide Selected Buttons" button.
   :highlight: The ticked "Hide" boxes and the "Hide Selected Buttons" button (red frames).
   :data: Role "Salesperson", model "Sales Order"; "Cancel" and "Send PRO-FORMA Invoice" ticked.
   :notes: English UI, light theme, 1440px width, crop to the dialog.

Button lines
------------

A button line can also be added by hand with :guilabel:`Add a line`:

- :guilabel:`Model`: the model whose views hold the button.
- :guilabel:`Type`: :guilabel:`Method` for a button that runs an operation of the model (fill in
  the :guilabel:`Method`), :guilabel:`Action` for a button that opens an action (choose the
  :guilabel:`Action`; its :guilabel:`Action Type` is shown).
- :guilabel:`Label`: the text of the button, filled when it is picked with :guilabel:`Find
  Buttons`.
- :guilabel:`Mode`: :guilabel:`Hidden and Forbidden`, or :guilabel:`No Restriction` to lift the
  line of a parent role.

A button of type :guilabel:`Method` is hidden in every view of the model, and refused when the
client calls it: *You cannot use the button … of …* The buttons are told apart by their method:
two buttons that run the same method (for example :guilabel:`Send by Email` and :guilabel:`Send
PRO-FORMA Invoice` on a sales order) are hidden together.

A line on a method that is not a button of the views warns: *This method is not a button in the
views of the model. If the web client calls it by itself (chatter, followers, activities),
forbidding it breaks that part of the screen.*

.. important::
   Not covered, as the tab states: *A button line applies to the model it names; the same effect
   may be reachable through another button, another model or a chatter action. Embedded action
   buttons of a view stay visible; running a forbidden one is refused. The AI assistant's tool
   calls do not pass these restrictions.*

.. example::
   Salespeople must not cancel confirmed orders. Open :guilabel:`Find Buttons` on `Sales Order`,
   tick :guilabel:`Cancel`, and click :guilabel:`Hide Selected Buttons`. The :guilabel:`Cancel`
   button leaves the order form for the members, and a cancellation sent by the client is refused.

.. _access-roles/actions:

Actions and reports
===================

The :guilabel:`Actions` tab restricts reports, server actions and window actions (the entries of
the :guilabel:`Print` and :icon:`fa-cog` :guilabel:`Actions` menus, and the
screens that menus open). Other kinds of actions cannot be chosen.

Add one line per action:

- :guilabel:`Action`: the report, server action or window action.
- :guilabel:`Mode`:

  - :guilabel:`Hidden and Forbidden`: *Removed from the Print and Action menus and refused when the
    client loads, runs or prints it. Code running for the user may still use it. A window action
    is only hidden: to stop a wizard, also add a button line on its confirm button.* The refusal
    reads *You cannot use the action …*
  - :guilabel:`Hidden Only`: *hiding, not forbidding; the action only leaves the Action and Print
    menus of the views chosen in Hidden In, and still runs when it is opened or called.*
  - :guilabel:`No Restriction`: lifts the line of a parent role for this action.

- :guilabel:`Hidden In` (:guilabel:`Hidden Only` lines): :guilabel:`List`, :guilabel:`Form` or
  :guilabel:`List and Form`. *List also stands for the kanban and the other views showing several
  records.*

Two reports that print the same document template are forbidden together. A line of mode
:guilabel:`No Restriction` or :guilabel:`Hidden Only` on a report whose template another forbidden
report uses warns: *Still forbidden: the report … uses the same template and is forbidden.*

The line also warns when forbidding the action affects other parts of the interface:

- *These menus open this action and will show an error: …* Hide these menus too in the
  :guilabel:`Menus` tab.
- *Home action of … user(s): they get an error at login.* Change the home action of these users.

.. important::
   Not covered, as the tab states: *Reports produced inside a business flow are not refused: e-mail
   attachments from templates, invoice sending, postal letters, stored PDF copies, and the portal's
   document downloads. A menu or a home action that opens a forbidden action stays visible and
   shows an error when opened. Website routes that run a published server action are not covered.
   A document download built by a module's own route (for example the invoice Download button) is
   not refused: add a button line on that button. When a button does a step and then prints, the
   step happens and only the print is refused.*

.. example::
   Salespeople must not print or send pro-forma invoices.

   #. In the :guilabel:`Actions` tab, add the report `PRO-FORMA Invoice` in mode
      :guilabel:`Hidden and Forbidden`: it leaves the :guilabel:`Print` menu and printing it is
      refused.
   #. The e-mail sent by :guilabel:`Send PRO-FORMA Invoice` attaches the PDF without passing
      through the print: hide the button too, in the :guilabel:`Buttons` tab. This button runs the
      same method as :guilabel:`Send by Email`, so both leave the form: decide whether the members
      may lose the e-mail button of their quotations.

.. seealso::
   - :doc:`models_and_records`
   - :doc:`why_cant_they_see_it`
