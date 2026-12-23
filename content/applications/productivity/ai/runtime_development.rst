==================================
Customizing and developing with AI
==================================

An administrator can ask the assistant, in the chat, to make the changes that
could otherwise be made from the eYssen interface: a new field, a changed view, a
new menu, and, with the right capability, an automation, a scheduled action or a
piece of Python code. Changes that carry code are never applied by the AI itself.
The AI only *proposes* them, and a person applies them from a card in the AI panel.

Customizing models, menus and icons
===================================

With the :guilabel:`customize` capability (off by default, AI administrators,
see :doc:`capabilities_and_tools`), the assistant can:

- read the combined view of a model (the view with all its extensions) before it
  changes it, and add its change as an extension of its own, appended after the
  other extensions; sending the same change twice has no effect, and the assistant
  can also replace its previous extension when you ask for it;
- change the form, list and other views of the models that it created itself. The
  default view eYssen generates for such a model is stored when the first change is
  applied;
- create a **menu**: a menu entry that opens a list of records, under a parent
  menu given by its visible path (for example :menuselection:`Sales --> Orders`).
  A new *app* is a top-level menu with an icon and a first menu entry that opens
  the action. The assistant tells you when the page has to be reloaded to show the
  new menu;
- give an app an **icon**: either a picture it generated in your conversation,
  reduced to a small PNG, or an SVG drawing that it writes and that is rebuilt from
  a safe list of shapes.

Every change is recorded in :menuselection:`AI --> Configuration -->
Customizations`: each row shows when, who, the kind, the model, the state and the
number of revisions. From the row you can :guilabel:`Undo` it, :guilabel:`Revalidate`
it and :guilabel:`Export JSON`; a file exported there can be imported again on
another database. Undoing a menu does not remove menu entries that someone else
added under it.

Runtime development with change proposals
=========================================

The :guilabel:`Runtime development (code)` capability is off by default and open
to the :guilabel:`Settings` group only, because every field that holds code in eYssen
is reserved to it. When it is enabled, the assistant can propose:

- a **server action** (with code),
- a **scheduled action**,
- an **automation**, with code or with ordinary actions,
- a **validation rule**,
- a **computed field**,
- the **undo** of an earlier customization,
- the **installation of modules**.

The proposal appears as a card in the AI panel, titled :guilabel:`Proposed change`.
The card is written by the server, not by the AI: it shows

- a summary and the facts of the change: its kind, the model, the trigger, the
  watched fields, the interval, the binding, the type and the dependencies of a
  field; for an update, the old value, an arrow and the new value;
- the :guilabel:`Current code` and the :guilabel:`Proposed code`, and the
  :guilabel:`Differences`, with the code of the other languages that is written back
  for a translated field;
- the result of checks that do not run the code, and a fixed warning about changing
  a production database;
- the sentence of the AI, only as a note labelled :guilabel:`Assistant's note`.

The buttons of the card are :guilabel:`Cancel`, :guilabel:`Trial run` and
:guilabel:`Apply`.

- :guilabel:`Trial run` runs the code as you, in a transaction that is always rolled
  back, with guards that forbid committing, rolling back and direct database
  statements. The lines logged by the code are shown, and a result per record. For a
  scheduled action, the trial runs the whole job once, and the card tells you so
  before you click, and where e-mails would be sent.
- A step that can remove data asks for a second confirmation: tick :guilabel:`I
  understand that this can remove data` before :guilabel:`Apply` is enabled.
- :guilabel:`Apply` makes the change. It is refused when you are not the person for
  whom the proposal was made, when you no longer hold the capability, when the
  proposal is no longer pending, or when somebody edited the item since it was
  proposed. An AI agent can never apply a proposal.

A proposal that stays in the *Applying* state (for example because the server
stopped during a module installation) is marked as failed after six hours, with a
message in the conversation. Every applied change is recorded in the customizations
ledger, where it can be undone, and only the :guilabel:`Settings` users read the
code of these rows.

Reading the code that runs
==========================

With the same capability, and only for the :guilabel:`Settings` users, the assistant
can list the methods of a model as *this* database runs them and read the code of
each layer of a method, in the order in which the layers call each other, including
the code of your own modules. This lets it read a method before writing code that
calls it. Nothing is executed, the AI's own models are refused, and the layers that
the AI application itself adds to other models are named but not shown.
