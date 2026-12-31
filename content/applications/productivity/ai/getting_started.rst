===============
Getting started
===============

Install the app
===============

1. Activate :doc:`developer mode <../../general/developer_mode>` if you need
   technical menus later; ordinary setup does not require it.
2. Go to :menuselection:`Apps`, remove the *Apps* filter if needed, search for
   **AI**.
3. Install **AI**.

.. important::
   The PostgreSQL server must provide the pgvector extension before you install the
   app; otherwise the installation stops with a message. See
   :doc:`knowledge_sources`.

The parts of the AI that belong to your other apps are installed automatically: for
example knowledge sources, voice and the MCP server with the AI app itself, the
website builder and the website import with Website, the live chat agent with Live
Chat, and the buttons in CRM, Sales or Invoicing. Installing them does not open
anything by itself: the MCP server, the live chat agent and the capabilities that
change data stay off until you turn them on. The shared :doc:`task memory
<task_memory>` and a few other features are switched on in :menuselection:`Settings --> AI`, in the
:guilabel:`More AI Features` section.

After install, the **AI** root menu appears for users in the **AI: User** group.

Assign access rights
====================

1. Open :menuselection:`Settings --> Users & Companies --> Users`.
2. Every internal user is **AI: User** automatically (and users with the
   **Settings** right are **AI: Administrator**), so nothing is needed for
   them. Portal and public users never have the group. What the assistant may
   do for each person is limited by the capabilities and the access rules.
3. For administrators who configure providers, policies and agents, enable
   **AI: Administrator**.
4. System settings (API keys, global defaults, guided setup) still require
   **Settings** / Administration rights.

.. tip::
   Supervisors of autonomous agents must be **AI: User** (so they can open
   write proposals). They do not need AI Administrator unless they also
   configure the platform.

Connect a provider
==================

1. Open :menuselection:`AI --> Configuration --> Providers --> LLM Providers`.
2. Create or open a provider and set:

   - :guilabel:`Provider type` — eYssen AI Gate, OpenRouter, OpenAI, Anthropic, xAI
     or Google Gemini, or a personal subscription (see
     :doc:`models_and_providers`).
   - :guilabel:`API key` — write-only; stored in system parameters, never shown
     again in clear text.
   - Optional :guilabel:`Base Url` override for compatible gateways.
   - Timeouts / retries / call deadline as needed for your workers.

3. Use the provider's **Refresh models** (or equivalent) action to import the
   model catalogue and prices where available.
4. Open :menuselection:`AI --> Configuration --> Settings` and set
   :guilabel:`AI Model` to the model the interactive assistant should use. If that
   model runs on a personal subscription, also set a :guilabel:`Background AI Model`
   for texts written on a schedule.

.. important::
   The assistant is a **tool-calling** loop. Choose a model with tool / function
   support enabled on the :guilabel:`Models` form (``supports_tools``).

Safe defaults after install
===========================

Out of the box the platform is intentionally cautious:

+---------------------------+-----------------------------------------------+
| Area                      | Default                                       |
+===========================+===============================================+
| Capabilities **ask**,     | Enabled for AI users                          |
| **read**, **navigate**,   |                                               |
| **setup** (admins only)   |                                               |
+---------------------------+-----------------------------------------------+
| **write**, **delete**,    | **Disabled**                                  |
| **web**, **mcp**,         |                                               |
| **customize**, **action** |                                               |
+---------------------------+-----------------------------------------------+
| Access policy defaults    | read **allow**; create / write / delete       |
|                           | **deny** at model level                       |
+---------------------------+-----------------------------------------------+
| Field-level write allows  | Ten field-scoped write rules on               |
|                           | ``account.move`` / ``account.move.line``      |
|                           | (:doc:`access_policy`)                        |
+---------------------------+-----------------------------------------------+
| Chat write mode           | **hybrid** (auto-create; confirm update /     |
|                           | delete / file attach)                         |
+---------------------------+-----------------------------------------------+
| Default agent             | **Jarvis** (chat persona, no linked user)     |
+---------------------------+-----------------------------------------------+
| Support Assistant agent   | Present but **inactive** until you link a     |
|                           | user and open channel audiences               |
+---------------------------+-----------------------------------------------+

Those ten field-level rules exist so the invoice / vendor-bill flow keeps
working, and they are seeded only where **Accounting** is installed. Nothing
writes while the Write capability is off, so they take effect only once you
enable it.

.. tip::
   Once Write is on, expect some ordinary fields to be refused anyway, because
   writing them also writes a second model. The refusal names the model and the
   fields it would not write, but not the reason — read
   :ref:`ai/policy/cross-model` before you conclude that policy is broken.

First conversation
==================

1. Ensure your user has **AI: User** and a main model is set.
2. Click the AI bubble in the systray (backend), or open
   :menuselection:`AI --> Conversations` and start a chat.
3. Ask something that needs this database, for example: "Which modules are
   installed?" or "Search partners named Acme".
4. The assistant should call tools (``get_environment``, ``search``, …) rather
   than inventing schema.

If nothing answers, check: provider active, API key set, main model set, user
not banned, rate limits not exhausted
(:doc:`monitoring`).

Optional next steps
===================

- Tighten read policy for HR / accounting models — :doc:`access_policy`.
- Enable Write only for a pilot group — :doc:`capabilities_and_tools`.
- Activate **Support Assistant** or design domain agents —
  :doc:`agents` and :doc:`agent_recipes`.
- Review the full security checklist — :doc:`security`.
