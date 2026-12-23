====================
Providers and models
====================

eYssen AI talks to language-model providers over their web APIs. This page
explains what to configure once, so that every other AI feature (chat, writing
assistant, knowledge sources, voice, images) has a model to work with.

Providers
=========

Open :menuselection:`AI --> Configuration --> Providers --> LLM Providers` and
create one provider per account you use. The supported types are eYssen AI Gate,
OpenRouter, OpenAI, Anthropic, xAI and Google Gemini, plus three providers that
run on a personal subscription (see :ref:`ai/providers/local-cli`); any
OpenAI-compatible gateway works through the :guilabel:`Base Url` field. The API key is write-only: once saved it
is never shown again.

A hosted provider needs its API key. If it has none, the request fails at once
with the message "The AI provider has no API key. Set it under AI >
Configuration > Providers." instead of being sent and rejected by the provider.
A self-hosted endpoint such as Ollama, LM Studio or vLLM needs no key. That is
the case when the :guilabel:`Base Url` points to the local machine
(``localhost``), to a private network address, to a name ending in ``.local``,
``.localhost``, ``.internal`` or ``.lan``, or to a plain host name without dots,
such as ``http://ollama:11434/v1``.

Click :guilabel:`Refresh Models` on the provider to import its model catalogue
(and prices where the provider publishes them). Refreshing never overwrites a
price you entered by hand.

.. _ai/providers/gate:

eYssen AI Gate
==============

*eYssen AI Gate* is eYssen's own AI service. It is a prepaid balance: the provider
uses your eYssen AI API key (created in your account at gate.eyssen.ai, where you
also top up and manage keys) and the default address of the service, so there is
nothing else to configure. The cost of each call is recorded in the AI log.

The provider offers four models. The provider always calls exactly the model that
is set in the :guilabel:`AI Model` setting, for an agent or for a feature, and
never replaces it:

- ``eyssen/auto``: the service picks a suitable model for each request, so the
  price follows the difficulty of the job. It serves chat, embeddings and images.
  It is the default :guilabel:`AI Model` of a new Gate provider.
- ``eyssen/fast``, ``eyssen/standard`` and ``eyssen/expert``: always the same
  level.

On the provider form:

- The block at the top shows the live status of the key: under :guilabel:`This API
  key`, what it has :guilabel:`Spent`, its :guilabel:`Limit` (or :guilabel:`No
  limit`) and what is :guilabel:`Available`; under :guilabel:`Your account`, the
  :guilabel:`Balance` and the date it is :guilabel:`Valid until`. The
  :guilabel:`Refresh` button reloads it and :guilabel:`Top up / Buy` opens the
  page where the balance is bought. The key itself is never sent to the browser.
- The :guilabel:`Usage` tab (AI administrators only) shows what the AI did for
  you in a chosen period, or in a custom range: completed tasks, conversations,
  success rate, average response time, cost and remaining balance, the cost by
  task, the smart model selection, the daily activity and the last calls. It
  shows costs and counts, not tokens.
- :guilabel:`Mask identifiers`: e-mail addresses, phone numbers, IBANs, card
  numbers and EU or UK tax and personal ID numbers are masked before the request
  leaves for the AI model and restored in the answer. Names, companies,
  addresses, images and attachments are not masked, and the keys, tokens and
  passwords are always filtered whatever this setting says. Tasks that need the
  exact value (checking an IBAN, a VAT lookup, matching partners by e-mail or
  phone) may work worse, and masked requests are never queued as a batch
  (see :ref:`ai/monitoring/batch`), so enable it only if your internal policy
  requires it.
- :guilabel:`Timeout`: a new Gate provider waits 180 seconds for an answer, because
  the most demanding requests can take more than a minute. The value is capped so
  that it fits the time limit of the server's workers.

When a call is refused because the provider has no key, the key is invalid or
disabled, or the balance or the limit of the key is used up, an :guilabel:`Unlock
eYssen AI` dialog is shown instead of a raw error, in the chat and on the AI
buttons alike. It explains the reason and offers a button to get or top up eYssen
AI, :guilabel:`Enter API key` (for administrators) and :guilabel:`Not now`.

The answers of the Gate are received as they are produced, so a long answer is not
cut off while the model is still writing; the :guilabel:`Timeout` is the silence
allowed between two signs of life, not the length of the answer. An answer that did
not arrive in time is never asked for again, with any provider, because the
provider bills what it has generated and a second request would cost twice;
connection failures are still retried.

The same account can also search the web (see :ref:`ai/config/web-providers`).

.. _ai/providers/local-cli:

Claude Code, Grok CLI and ChatGPT on a personal subscription
============================================================

Three provider types, :guilabel:`Claude Code (local subscription)`,
:guilabel:`Grok CLI (local subscription)` and :guilabel:`ChatGPT via Codex CLI
(local subscription)`, use the Claude Code, the Grok or the Codex
command-line program that is installed and signed in on the computer that runs
eYssen, so that the AI features run on the subscription of a person instead of a
paid API key. eYssen only uses the program to produce the answers: the tools, the
access gate and the audit log are still those of the AI application, and the
program's own tools are switched off.

.. warning::
   These providers are **for personal use only**. A subscription belongs to one
   person: do not share it with other users, follow the terms of use of Anthropic,
   xAI or OpenAI, and expect the usage limits of your own subscription. The form shows a
   notice, and the provider cannot be used until :guilabel:`Personal use accepted`
   is ticked (the form records who accepted it and when). eYssen never asks for or
   stores your login.

Specific fields of these providers:

- :guilabel:`CLI Path`: the full path of the program, for the Settings users. Leave
  it empty to search the usual folders.
- :guilabel:`Sign-in command` (Grok and ChatGPT): run it once in a terminal, as the
  operating system user that runs eYssen. eYssen uses its own profile, so your personal
  Grok or Codex setup is untouched. For Claude, sign in from a
  terminal with ``claude`` and then ``/login``.
- :guilabel:`Check CLI`: reports the version of the program and whether it is signed in.
- :guilabel:`Refresh Models` reads the models from the program itself.

None of these providers offers embeddings or speech to text, and they cannot serve
the live chat agent or the phone host. For work in the background, choose a
:guilabel:`Background AI Model` of another provider (see :ref:`the settings
<ai/config/background-model>`).

.. _ai/providers/codex:

ChatGPT via Codex CLI
---------------------

This provider uses your ChatGPT plan. No API key is needed.

#. Install the Codex command-line program on the computer that runs eYssen.
#. Create a provider with the type :guilabel:`ChatGPT via Codex CLI (local
   subscription)`, tick :guilabel:`Personal use accepted` and save.
#. Run the :guilabel:`Sign-in command` shown on the form in a terminal and choose
   ChatGPT.
#. Click :guilabel:`Check CLI`, then :guilabel:`Refresh Models`. The model
   ``codex-default`` is the default model of the program.

Only the person who accepted the terms can use the provider, and only in their own
signed-in eYssen session. Other users, scheduled agents, visitors and background jobs
are refused. The provider does not analyse uploaded pictures.

It can also generate pictures, for the same person only: choose a model of the
provider in :guilabel:`Image Model`, or leave that field empty when the
:guilabel:`AI Model` is already one of them. The installed version of the program must
support image generation, and the profile that eYssen uses must not have a
configuration file (``config.toml``) of its own. If a picture cannot be made, you get
an error; no other provider is used instead.

Usage of the personal subscription providers
--------------------------------------------

:guilabel:`Think longer` in the AI panel raises the reasoning effort; otherwise it
is low. Under every answer, the chat panel shows which provider and model gave it.

On a server (for example a container), the administrator can sign in once with a
long-lived Claude Code token kept in a file, restrict the provider to a single
owner, who then uses it in their own signed-in web session (other users, scheduled
actions and background jobs are refused), and limit how many calls run at once.
These are settings of the eYssen configuration file of the server, and the provider
can be switched off for the whole server there as well.

Kinds of models
===============

Every model has a :guilabel:`Kind`. The kind decides where the model can be
chosen:

- :guilabel:`Chat` models answer conversations and drive the assistant, the
  writing assistant and all the one-click features. Choose one under
  :menuselection:`AI --> Configuration --> Settings` in :guilabel:`AI Model`.
  The assistant calls tools, so pick a model that supports tool calling.
- :guilabel:`Image generation` models create pictures for the AI panel, the
  editor and the product and Knowledge cover features. Set the model by hand to
  this kind, then pick it in :guilabel:`Image Model` under :menuselection:`AI
  --> Configuration --> Settings`. Anthropic, Claude Code and Grok CLI offer no image
  models; use another provider for images. The chat models of the ChatGPT provider can
  be picked there directly (see :ref:`ai/providers/codex`).
- :guilabel:`Embedding` models turn text into vectors for knowledge sources and
  similar tasks (see :doc:`knowledge_sources`). OpenAI, Google Gemini and
  OpenRouter provide them; xAI, Anthropic and the personal subscription providers do
  not.
- :guilabel:`Speech to text` models transcribe audio for dictation and call
  transcription (see :doc:`voice`). Any provider with an OpenAI-compatible audio
  transcription route works, including a custom base URL such as Groq or a
  self-hosted Whisper server, and the eYssen AI Gate, which offers the model
  :guilabel:`eYssen Transcribe (speech to text)` (billed to your eYssen AI
  balance). Anthropic, OpenRouter and the personal subscription providers are refused.

What Refresh Models does for each kind
======================================

- Models whose id contains ``embed`` are filed as :guilabel:`Embedding`
  automatically and never offered to the chat loop. OpenRouter lists embedding
  models on a separate endpoint, so a refresh of an OpenRouter provider also
  fetches that list and adds those models; if that second request fails, the
  normal refresh still succeeds.
- Models whose id contains ``whisper`` or ``transcribe`` are filed as
  :guilabel:`Speech to text`.
- Image models are not detected: open the model and set its :guilabel:`Kind` to
  :guilabel:`Image generation` yourself. A refresh never changes a kind you set
  by hand.

Where each model is chosen
==========================

- :guilabel:`AI Model`, :guilabel:`Background AI Model` and :guilabel:`Image Model`:
  :menuselection:`AI --> Configuration --> Settings`, block :guilabel:`Model`.
- :guilabel:`Embedding model`: same page, block :guilabel:`Knowledge sources`.
- :guilabel:`Speech-to-text model`: same page, block :guilabel:`Voice`.

Reasoning and cost
==================

Only models flagged as reasoning-capable react to :guilabel:`Think longer` in
the AI panel (see :doc:`panel`). Flag a model only if its API documents a
reasoning effort or a thinking budget: other models reject the extra parameter.

Each model has unit prices (per million tokens, per image or per audio minute).
They feed the cost cap in the settings and the log entries. A model without
prices is not blocked, but the cost cap cannot count it.

.. important::
   Everything a model is asked is sent to the provider you chose. Pick providers
   whose data terms fit your obligations, and keep the log level on
   :guilabel:`Ai Log Level` metadata only unless you need payloads.
