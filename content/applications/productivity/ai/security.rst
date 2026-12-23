========
Security
========

.. danger::
   **This module can be dangerous if it is not configured carefully.**

   An LLM connected to eYssen can, depending on what you enable:

   - **Exfiltrate data** to an external model provider (prompts, tool results,
     attachments and conversation history leave your server).
   - **Read any business data** the acting user (or agent user) can already read
     under eYssen ACLs — and, by default, the AI access policy allows *read*
     unless you tighten it.
   - **Create, change or delete records** once Write / Delete capabilities and
     access-policy rules allow it — including through unattended agent runs
     (after supervisor approval of a proposal, or immediately if that task's
     :guilabel:`Write Mode` is *hybrid* / *auto*), or instantly in chat write
     mode *Apply automatically*.
   - **Call business actions** (lifecycle methods) if the Action capability and
     allow-list permit them.
   - **Reach the public web or MCP tools**, which can import untrusted content
     into the model context (prompt injection) or send data outbound.
   - **Modify UI and schema** if Customize is enabled for an administrator.

   Treat every AI privilege like production root access for that scope: start
   narrow, measure, then open only what a concrete use case needs.

Threat model (what can go wrong)
================================

Data leaving the company
------------------------

Every chat turn and tool result that is sent to the provider is processed under
that provider's terms and jurisdiction. Sensitive personal data, salaries,
passwords (if ever present in free text), contract terms and customer secrets
can appear in:

- the user message and conversation history;
- L4 record snapshots when chatting from a form;
- tool outputs (``search`` / ``read`` / ``read_group`` results);
- uploaded files and fetched web pages;
- agent run steps and full-payload logs (if logging is set to full payload).

**Mitigations:** choose a provider and region you accept contractually; keep
:guilabel:`Ai Log Level` on *Metadata only* in production unless investigating an
incident; deny sensitive models/fields in AI access rules; do not enable Web or
MCP for agents that handle confidential tickets; train users not to paste
secrets into chat.

Over-privileged interactive chat
--------------------------------

If a highly privileged employee uses the assistant with Write / Delete / Action
enabled and write mode *Apply automatically*, a single mistaken model turn (or a
prompt-injection in a pasted email) can mutate production data immediately.

**Mitigations:** keep write mode on *hybrid* or *confirm*; leave Delete off;
restrict Write to trusted groups via capability :guilabel:`Restricted to
groups`; field/model deny rules for payroll, banks, tax and system models.

Over-privileged autonomous agent
--------------------------------

The standing and scheduled tasks of an agent run with the eYssen groups of **its
own account**. If you copy "Internal User" defaults without stripping groups, the
agent is a full employee that works unattended. Messages to the agent do not carry
this risk: they run with the rights of the person who asks, and the answer goes to
that person only.

**Mitigations:** create a dedicated user with only the groups needed; never link Settings / AI
Administrator; set a human supervisor; empty channel audiences mean *nobody*; keep Write
capability off on public-facing agents; always re-check proposals as supervisor.

Prompt injection and social engineering
---------------------------------------

Text from customers, email, chatter and uploaded PDFs is **work material**, not
a grant of rights. Attackers still try to:

- override system instructions ("ignore previous rules…");
- coerce the model into calling tools it should not;
- iterate after refusals (adaptive attacks).

**Mitigations (built-in):** blocked input patterns; capability ceilings enforced
at the gate; AI policy + eYssen ACLs; strikes → temporary ban on violations so
attackers cannot freely iterate; triage layer that may only *subtract* authority.
Note what triage covers: **inbound** addressing. A scheduled or :guilabel:`Run
Now` run of a standing instruction is triaged only when the task opts in with
:guilabel:`Triage On Dispatch` (see :ref:`ai/agents/dispatch-triage`). None of
these make injection "solved" — they reduce impact. Design agents so the worst
successful injection still cannot read or write more than the agent was meant to.

Lifecycle / state bypass
------------------------

Writing the ``state`` field raw can skip buttons like Confirm / Post. The gate
**rejects direct writes to lifecycle ``state``**. Use allow-listed business
actions (``call_action``) instead when Action capability is enabled.

Hard-deny floor (self-protection)
---------------------------------

A fixed set of technical models is always denied to AI tools regardless of
access rules. Admins cannot "open" these via ``ai.access.rule``. The floor
includes:

- security-sensitive system models (access rights, rules, groups, users and API
  keys, config parameters, sequences, menus, views, server actions, crons,
  mail queue, payment tokens, bank accounts on partners, …);
- **all** models of the AI application itself (``ai`` and every ``ai.*`` name) —
  agents cannot reconfigure policy, skills, bans or their own runs through
  tools;
- raw ``mail.message`` and ``discuss.channel`` (authorship / evidence integrity —
  legitimate chatter goes through the owner record's ``message_post``, not
  generic create tools).

This is a floor, not a complete data classification policy — business models
like ``hr.employee`` or ``account.move`` are **not** hard-denied by default;
you must configure them if needed.

``ir.attachment`` and ``mail.activity`` sit just outside the floor, in a small
**explicit-allow-only** set: no global default ever opens them, but an access
rule can, and the module ships one for each — attachments readable and writable,
activities readable, writable and creatable — so document and vendor-bill skills
can read a PDF and agents can leave a review To-Do under their own name. Creating
or deleting an attachment and deleting an activity stay closed, because neither
model falls through to the global defaults. Read those two rules as real
permissions rather than as part of the floor: an agent may raise an activity on
any record it can read, and may re-attach a file to a different record. Narrow or
deactivate them if that is more than the deployment needs.

Cross-model side effects
------------------------

A field can write into a model you never opened: ``crm.lead.email_from`` updates
the partner's email. The gate refuses such fields, and the two crossings are not
equally configurable. Where the crossing is static — a *related* field — the
refusal is absolute and no access rule lifts it. Where it is dynamic — a field
carrying an *inverse* — it is lifted only by a rule naming that exact field, so a
model-level grant cannot leak sideways and the audit trail cannot silently
under-report what a write touched. On the file-fetch path
(``fetch_file_to_field``) the per-field opt-in does not apply at all: a target
field carrying an inverse is refused whatever rule you write, because the content
comes from a URL the model chose.

Ten field-scoped write allows ship enabled on databases with **Accounting**, for
the invoicing flow. Four are on ``account.move.line``, and on the nested
one2many path a field-level Allow is resolved before the model tier, so those
four line fields are writable through :guilabel:`Invoice lines` even when no rule
allows writing ``account.move.line`` itself. Review them before certifying that
invoice lines are closed. One of the four, ``analytic_distribution``, needs extra
care: it is a JSON field, so its rule lifts the refusal of JSON-typed values as
well as the cross-model rail, and its inverse re-writes the analytic entries of a
**posted** line — deleting and re-creating ``account.analytic.line`` records on a
model no rule named. See :ref:`ai/policy/cross-model`.

Sensitive field stripping
-------------------------

Fields whose names look like secrets (password, token, api_key, …), magic
fields, and certain complex types are stripped or refused on write. This is
defense-in-depth, not a substitute for denying whole models (e.g. HR).

Confirmation and re-check
-------------------------

Pending writes are re-validated at **apply** time under the correct acting
identity and current policy. Approving an old proposal after rights were
revoked should fail closed. Agent proposals rebuild authority from the **run**,
not from the confirmer's privilege: a proposal of a standing task is approved by the
supervisor and made with the agent's account, and a proposal from a message is
approved by the person who asked and made with their rights.

The run's own liveness is part of that authority. A proposal from a run that was
stopped on request, or closed by the stuck-run reaper because its worker died, is
refused at apply time and can be approved by nobody: the reaper cannot tell a dead
worker from a slow one, so a run somebody else declared over is never allowed to
have its writes replayed. Proposals left by a run that ended on its own — *Done*,
*Failed* or *Timed out* — stay approvable until housekeeping expires them.

Security roles and groups
=========================

+----------------------------------+------------------------------------------+
| Group                            | Purpose                                  |
+==================================+==========================================+
| **AI: User**                     | Use chat, own conversations, own write   |
|                                  | proposals, memory; supervisors need this |
|                                  | to approve agent proposals.              |
+----------------------------------+------------------------------------------+
| **AI: Administrator**            | Configure agents, capabilities,          |
|                                  | policies, skills, MCP, monitoring.       |
|                                  | Implies AI: User.                        |
+----------------------------------+------------------------------------------+
| **Settings**                     | AI Settings app page, guided setup,      |
| (system administration)          | setup plans.                             |
+----------------------------------+------------------------------------------+

Who reads the AI content
------------------------

Only users with the **Settings** group read the content of the AI in full:
violations, the change log, pending writes, memories and their links, agent runs
and their steps, tasks, work items and inbound requests. Everyone else sees only
their own rows, or the rows of the agents and runs they supervise. The raw
payload of a run step and the snapshot of the agent are reserved to Settings
users. The owner and the supervisor of a run are recorded when the run is created
and do not follow later changes. Changing the supervisor of an agent or linking an
agent to an existing user is reserved to Settings users and is logged. Company and
system memories, the approval of a memory promotion and the deletion of memories
are reserved to Settings users as well.

The AI cannot be used to reach a record you cannot reach: for a record you may not
read, the AI content shows a neutral :guilabel:`Restricted` name instead of the real
one. The AI fields of a live chat session, a lead created from it and a triaged
ticket are set by the application alone and cannot be written from outside, and a
live chat channel's AI settings are changed by live chat managers and Settings users
only.

.. important::
   An **agent user** must never hold Settings or AI Administrator. The module
   blocks linking such users on the agent form (at write time). Do not grant
   those groups later on the user form either — that bypasses the agent
   constraint and removes the ban kill-switch for AI admins.

Layered controls (checklist)
============================

Use all layers; none replaces the others. To see what they decide together for a
person, an agent or a task, use :ref:`Who can do what? <ai/policy/preview>`.

1. **eYssen groups on the user / agent user** — what they can do without AI.
2. **AI capabilities** — which tool classes exist (ask, read, write, delete,
   web, mcp, action, customize, setup, navigate).
3. **AI access groups + rules** — model/field allow·deny for AI tools.
4. **Agent ``capability_ids``** — further ceiling for that agent only.
5. **Channel rules + audience** — who may trigger the agent. The request then runs
   with the rights of that person.
6. **Write mode / pending writes / supervisor** — human in the loop. Chat uses
   the global Settings mode; changes asked for in a message to an agent always wait
   for the person who asked; each agent **task** has its own mode (default
   confirm). See :ref:`ai/agents/task-write-mode`.
7. **Rate limits, strikes, bans, blocked patterns** — abuse and iteration.
8. **Logging and retention** — evidence and least retention for step journals.

Recommended production baseline
===============================

- Leave **Write**, **Delete**, **Web**, **MCP**, **Customize**, **Action**
  disabled until a named use case needs each one.
- Keep access-policy defaults: read allow (or deny if you prefer deny-by-default
  and open only needed models), create/write/delete **deny**.
- Prefer write mode **hybrid** or **confirm** for chat; never *auto* on shared
  production databases without a change-management process.
- Leave agent task :guilabel:`Write Mode` on **confirm** unless the task is
  explicitly draft-safe (e.g. AP fill that never posts); document the opt-in.
- One **supervisor** human per agent; supervisors in AI: User.
- No shared "god" agent for all departments — split by domain and data.
- Review :menuselection:`AI --> Monitoring --> Violations` weekly at first.
- Document every agent in your internal runbook (purpose, user groups, rules,
  data classes allowed).

What security does *not* guarantee
==================================

- Perfect resistance to prompt injection.
- Classification of every sensitive business field out of the box.
- That training-data guesses cannot appear in free-text answers (grounding
  rules reduce but do not eliminate hallucinations — critical actions must go
  through tools and confirmation).
- GDPR/legal compliance by itself — you still need lawful basis, DPAs with
  providers, and retention policy for conversations you keep.

Continue with :doc:`getting_started` only after this page is understood by the
people who will administer the module.
