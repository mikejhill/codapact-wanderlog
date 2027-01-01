---
name: codapact-wanderlog
description: >-
  Read and change Wanderlog trip plans (itineraries, places, budgets, checklists), search
  places and destinations, and browse guides through the `codapact-wanderlog` CLI. Use when
  the user asks about their Wanderlog trips or wants to plan, edit or look up a trip.
---

# Wanderlog

Run the CLI with `uvx codapact-wanderlog`. Everything you need is in the CLI itself:

1. `uvx codapact-wanderlog doctor` checks the setup and the sign-in.
2. `uvx codapact-wanderlog describe --brief` lists the commands, sign-in options and the
   steps to start.
3. `uvx codapact-wanderlog describe COMMAND [COMMAND ...]` gives the arguments of every command
   the task needs, in one call, and `pick_keys`: the keys `--pick` takes, to keep results small.
   Add `--schemas` for the output schema.

Use `--dry-run` before any change, and `--read-only` when you only need to look.
Trip keys grant access to a trip on their own: never paste them anywhere public.
