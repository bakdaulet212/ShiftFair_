# ADR-02. Keep one offline process and an independent output check

**Status** Accepted for the PoC. FR-01/05/06, NFR-02/04.

A coordinator needs a portable roster and a warning about missing positions.
Use local UTF-8 JSON, a command-line runner, a checker separate from the
network and new output folders. Recompute eligibility, daily uniqueness,
load limits and block totals before writing any files. A false COMPLETE is a
release blocker. Keep a synthetic example in version control.

A shared web database would support concurrent edits but introduces access
management, hosting and synchronisation. A spreadsheet permits hand edits
but makes repeatable validation and version control harder. Local processing
trades collaboration for a reproducible one-person workflow. A new directory
prevents replacement. Partial writes can still occur on disk failure until B06.

Reconsider a server if several coordinators must edit one event. Before any
real-data pilot, review operator duties, consent and location of storage.
