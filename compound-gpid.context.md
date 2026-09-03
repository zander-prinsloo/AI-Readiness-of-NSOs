# Project Context

Additional context for Copilot and the Compound GPID plugin. Edit freely --
this file is committed to git and shared with the team.

## Data Sources
<!-- Where does data come from? File paths, databases, APIs, vintage conventions -->

## Domain Rules
<!-- Project-specific rules that Copilot should always follow -->

### Private partner presentations

Partner-specific PowerPoint decks belong under `partner-presentations/` and
should use standalone Python builders with pinned `python-pptx` dependencies.
When a deck is based on an existing presentation, copy the relevant builders
deliberately rather than importing mutable source files when future edits must
not affect the originals. Keep a companion source map and validate slide count,
embedded-slide fidelity, and output isolation after each build.

## Work in Progress
<!-- Modules, features, or migrations currently underway -->

## Workspace Notes
<!-- Related folders, dependencies on other projects in the VS Code workspace -->

## Wiki Configuration
<!-- folder: wiki -->
<!-- audience: developers | researchers | end-users -->
<!-- tone: technical | conversational | formal -->
