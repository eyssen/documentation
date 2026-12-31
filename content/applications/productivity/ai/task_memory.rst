==================
Shared task memory
==================

Shared task memory keeps a short, dated history of the work on a project task: what was decided,
what is blocked, which test passed, and what comes next. The colleagues you choose share this
history, the AI panel can use it when they ask about the task, and an AI app connected to your
database can read it and add to it.

It is separate from the personal memories of the assistant (see :doc:`skills_and_memory`), and it is
off until an administrator creates a work memory space for a project.

Requirements
============

Go to :menuselection:`Settings --> AI`. In the :guilabel:`More AI Features` section, enable the
options one after the other, and click :guilabel:`Save`:

- :guilabel:`Shared Work Memory`: the spaces that hold the work reports. The database server needs
  the vector extension of PostgreSQL (see :doc:`knowledge_sources`).
- :guilabel:`Work Memory of Projects`: the task history in the Project app. The option appears when
  :guilabel:`Shared Work Memory` is enabled.
- :guilabel:`Work Memory for External AI Apps`: only if AI apps such as Claude or ChatGPT should
  read or add work reports. It works with the :doc:`MCP server <mcp_server>`, and appears when
  :guilabel:`Work Memory of Projects` is enabled.

.. warning::
   Disabling :guilabel:`Shared Work Memory` deletes the memories.

Create a work memory space
==========================

A space belongs to one project and lists who may read and add to its history. Settings
administrators create spaces:

#. Go to :menuselection:`AI --> Memory --> Work memory spaces` and click :guilabel:`New`.
#. Enter a name, and select the :guilabel:`Company` and the :guilabel:`Project`. They cannot be
   changed after you save. A project can have one space only.
#. In :guilabel:`Readers`, add the users who may read the history. In :guilabel:`Contributors`,
   add the users whose work is recorded; they can also read.
#. Choose what is recorded automatically:

   - :guilabel:`Record contributor task edits`: a line when a contributor changes the assignees, the
     stage, the priority or the deadline of a task. It names the changed fields, not their values.
   - :guilabel:`Record contributor task state changes`: a line with the old and the new status
     when a contributor changes the status of a task.

   Both are off by default. Descriptions and chatter messages are never recorded.
#. Decide on the other options, which are off by default:

   - :guilabel:`Allow explicitly authorized MCP checkpoints`: AI apps may add reports (see
     :ref:`ai/task-memory/mcp`).
   - :guilabel:`Index handovers with the configured embedding provider`: the reports can also be
     found by meaning, not only by words. The texts are then sent to the provider of the embedding
     model, so turn it on only if that provider is approved for this content.

.. screenshot:: productivity-ai-task-memory-space
   :menu: AI --> Memory --> Work memory spaces
   :shows: The form of a work memory space for a project, with readers, contributors and options.
   :highlight: The Readers and Contributors fields
   :data: A space "Website relaunch" for a project of the same name, with two readers and two
          contributors, and both recording options on.
   :notes: English UI, light theme, 1440px width, full window.

To stop using a space, turn off :guilabel:`Active`. Spaces cannot be deleted.

Who can see the history
=======================

You see the history of a task when all of these are true:

- you are an internal user in the :guilabel:`AI: User` group;
- you are listed as a reader or a contributor of the space. This also applies to administrators;
- you may read the project and the task in eYssen;
- the project and the task are active, and you work in the company of the task.

The user accounts of agents never have access.

.. important::
   Everyone listed in a space can read the reports of every task they can open in that project. Do
   not use one space for groups that must not see each other's confidential work.

Read the history of a task
==========================

Open the task and click :guilabel:`Task memory`. The button is shown only if you can see the
history. The window lists the latest 50 entries with the date, the person, the app that sent them,
the kind and the text. :guilabel:`Related tasks` lists up to five tasks of the same project that
share a module or a problem with this one.

.. screenshot:: productivity-ai-task-memory-history
   :menu: Project --> a task --> Task memory
   :shows: The Task memory window over a task form, with several entries and the related tasks.
   :data: A task with a decision, a passed test, a status change and a next step from two people.
   :notes: English UI, light theme, 1440px width, full window.

Entries cannot be edited or deleted. A wrong entry is corrected with a new one.

- If a task is moved to another project, its history is hidden. It is shown again when the task is
  moved back.
- If a task is deleted, its history is deleted too. Archive the task to keep it.

Ask the AI about the task
=========================

When you open the AI panel on such a task, the assistant knows the latest reports: the last five
entries, and the last decision, blocker, test result and next step. Ask, for example, "What is still
open on this task?" or "Why did we choose this supplier?".

- The assistant needs the :guilabel:`Read data` capability, and the :doc:`access rules
  <access_policy>` must allow reading tasks.
- The reports are statements of people and apps, not verified facts. Any change the assistant
  prepares in such a chat waits for your confirmation.
- Your personal memories are neither used nor saved in this chat.
- A chat belongs to one task. For another task, start a new chat.

.. _ai/task-memory/mcp:

Work reports from AI apps
=========================

An AI app that you use for your work, such as a coding assistant, can read the history of a task
before it starts and add short reports while it works. This needs **AI Memory for MCP** and a
connection to the :doc:`MCP server <mcp_server>`.

Reading and adding are two separate permissions. An app gets them only if it asks for them and you
allow them on the consent page:

- *Read shared work summaries in your authorized project spaces.*
- *Automatically append task checkpoints without asking each time, only in spaces where this is
  enabled. No editing or deleting.*

To let an app add reports, an administrator also has to prepare the space:

#. Open the space and turn on :guilabel:`Allow explicitly authorized MCP checkpoints`.
#. Add the app in :guilabel:`Approved checkpoint clients`. If the list is empty, no app can add
   reports. Only AI administrators see this field.

The person who connects the app must be a contributor of the space. Apps that connect with an eYssen
API key never get these permissions. :guilabel:`Connected AI apps` in your preferences shows which
connections have them, and :guilabel:`Disconnect` ends them (see :doc:`mcp_server`).

A report is one short text with a kind: a decision, a blocker, a test result, a change, a next
step, a release or a correction. It never changes the task itself.

.. warning::
   Texts that look like passwords or keys are refused, but this filter does not recognize every
   secret. Tell the people and the apps that write reports not to include confidential data.

.. seealso::
   - :doc:`skills_and_memory`
   - :doc:`mcp_server`
   - :doc:`security`
