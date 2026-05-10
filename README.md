# REAPER Audio Skill

A pi/Codex skill for working with REAPER-based audio projects. It helps agents inspect and automate live REAPER sessions, edit `.RPP` project files safely, generate MIDI ideas, build sampler-rack workflows, and create reproducible SoX/glitch audio experiments.

## What this skill does

Use this skill when a task involves:

- Live REAPER control through the local HTTP/web bridge.
- Adding markers, moving the cursor, creating MIDI items, or making reversible project changes.
- Direct `.RPP` editing while preserving backups, line endings, GUID habits, and REAPER project structure.
- MIDI pattern generation for drums, synth parts, and sketch material.
- SoX-based sound design, one-shots, loops, transformations, and glitch processing.
- REAPER-native sampler workflows, especially RS5K drum/sampler racks.

The skill emphasizes safe, inspectable changes: check project state first, avoid deleting source material, keep generated files named by purpose, and document project-specific discoveries outside the reusable skill files.

## Contents

- `SKILL.md`  
  The main skill definition and default workflow. It explains when to use the skill, how to check whether REAPER is reachable, and which reference file to load for each type of task.

- `scripts/reaper_bridge.py`  
  A fallback Python CLI for sending structured commands to the local REAPER bridge when the global `reaper-bridge` command is not available.

- `references/reaper_http_bridge.md`  
  Notes for live REAPER web/HTTP control, bridge protocol usage, safety checks, and state inspection.

- `references/jsfx_instrument_builds.md`  
  Workflow notes for quickly creating custom JSFX instruments, inserting them into a live REAPER project, adding MIDI, and saving results.

- `references/rpp_editing_patterns.md`  
  Practical patterns for direct `.RPP` editing, including project structure, MIDI event syntax, media references, and backup habits.

- `references/sox_glitch_workflows.md`  
  SoX commands and recipes for audio inspection, synthesis, one-shots, loop sequencing, and glitch transformations.

- `references/rs5k_sampler_rack.md`  
  REAPER-native sampler rack conventions using RS5K voice tracks, folder buses, MIDI routing, and a dedicated drum MIDI track.

- `agents/openai.yaml`  
  Optional agent metadata describing the display name, short description, and default prompt for this skill.

## Typical workflow

1. Check whether a live REAPER instance is reachable.
2. Prefer bridge-based live changes for immediate auditioning and reversibility.
3. If editing `.RPP` files directly, make a timestamped backup first.
4. Inspect audio with `soxi`, `sox --i`, or `sox FILE -n stats` before destructive processing.
5. Keep generated audio/MIDI assets reproducible and clearly named.
6. Store project-specific notes in the current music project, not in this reusable skill.
