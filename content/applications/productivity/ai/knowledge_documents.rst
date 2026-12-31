===============================
AI in Knowledge and cloud files
===============================

Two add-ons connect the AI to the places where your company keeps its articles and files. They build
on the knowledge sources described in :doc:`knowledge_sources`, so the same indexing, citation and
access rules apply. They are installed automatically when the app they need is installed: *AI
Knowledge* needs the Knowledge app, and *AI Cloud Storage* needs cloud storage.

.. important::
   The pgvector extension and an embedding model are required for all knowledge sources (see
   :doc:`knowledge_sources`).

Knowledge articles as sources
=============================

In :menuselection:`AI --> Knowledge --> Sources`, create a source and choose the
type :guilabel:`Knowledge articles`. Pick one or more :guilabel:`Knowledge
spaces` (every article of the space is used) and/or single :guilabel:`Articles`.
:guilabel:`Include sub-articles` is on by default. At least one space or article
is needed. Templates and articles in the trash are not indexed, and a source
covers at most 2000 articles by default.

- Each article is indexed together with its position in the space (space, parent
  articles, title), so a search finds it by context. A citation chip in an
  answer opens the article.
- When an article changes, only that article is indexed again, at the next
  indexing run (every 10 minutes) or when you click :guilabel:`Index now`.
  Moving an article takes its sub-articles along; deleting an article removes
  its excerpts at once.
- The Knowledge app's own sharing is respected for every question: a private,
  archived or trashed article is never cited to someone who may not see it, even
  before it is indexed again. Files embedded in an article are not indexed with
  it; add them as a file source if you need them.

.. _ai/knowledge/ask:

Ask the knowledge base
======================

:menuselection:`AI --> Knowledge --> Ask` opens the :guilabel:`Ask the knowledge base` screen. The
same screen is available to the Knowledge users as :menuselection:`Knowledge --> Ask`, after
:guilabel:`Content`. Type a question in the :guilabel:`Search articles` field: the AI answers from
the indexed articles only, and every statement is followed by a numbered reference such as [1] that
opens the matching article. Below the answer, the :guilabel:`Articles` list shows the articles that
were found, with their space and an extract around the match.

- The answer uses only the articles the user is allowed to read: the other articles are dropped
  before anything is sent to the model.
- The screen needs the :guilabel:`AI: User` group, the *Ask* capability, an embedding model and at
  least one :guilabel:`Knowledge articles` source that has been indexed. Otherwise a message says
  what is missing, for example that no embedding model is configured, that no knowledge articles
  are indexed yet, or that the sources are not indexed yet.
- When nothing matches, the screen says that nothing in the knowledge articles matches the search,
  and no answer is generated.

Draft an article with AI
========================

In the article editor, the top bar shows :guilabel:`Draft with AI` when a main
AI model is configured, you are an AI user and the article is not locked or in
the trash. It saves the article and opens a dialog with three steps:

1. :guilabel:`Brief`: describe :guilabel:`What should the article cover?` (the
   title is the default). If knowledge sources are available to you, you can
   switch on :guilabel:`Use the knowledge sources` so that the AI draws on your
   company's own material. Click :guilabel:`Propose an outline`.
2. :guilabel:`Outline`: the AI proposes 3 to 8 sections as a list. Edit it
   freely, or click :guilabel:`New outline` to ask again. Then click
   :guilabel:`Write the article`.
3. :guilabel:`Preview`: read the finished article. Click :guilabel:`Insert into
   the article`, or :guilabel:`Write again` or go back. When the article already
   has text, choose :guilabel:`When accepting` between :guilabel:`Replace the
   current content` and :guilabel:`Add after the current content`.

The AI sees the title, the space, the current content and the names of the
parent and sibling articles that you may see, and the excerpts from the sources
when you chose them. It is told not to invent company facts and to put
placeholders in square brackets, so review and complete the draft. The text goes
into the article with your rights, is recorded in the AI change log and counts
as a normal edit in the article history.

AI cover
--------

When an image model is configured (see :doc:`models_and_providers`), a picture
button in the top bar (tooltip :guilabel:`Generate a cover image with AI`) opens
a dialog with an editable description of the cover (by default a calm, wide
banner for the title, without text). Click :guilabel:`Generate`, look at the
preview, and then :guilabel:`Use as cover`, try again or :guilabel:`Change the
description`. The cover appears above the article.

Files in cloud storage
======================

With AI Cloud Storage installed, files that are stored with the cloud storage
provider can be indexed like local files, wherever the knowledge sources read
attachments: file sources and record sources. The
server downloads the file through the signed download link of the configured
provider.

- Only secure (https) links are followed and redirects are not. A file larger
  than 25 MB by default (100 MB at most) is skipped, and each file has a time
  budget, so a failed or too large download skips that file only.
- Cloud files are downloaded completely every time the source is indexed again;
  there is no local cache. If cloud storage is not configured, the source fails
  with a clear message.
