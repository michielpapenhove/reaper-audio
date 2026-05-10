---
name: reaper-audio
description: Use for REAPER DAW automation, live REAPER HTTP bridge control, RPP project editing, SoX sound design, glitch audio generation, MIDI pattern generation, sampler-rack work, and reproducible audio experiments across music projects.
metadata:
  short-description: REAPER automation and audio-craft workflows
---

# REAPER Audio

Use this skill when working with REAPER projects, live REAPER bridge commands, `.RPP` files, MIDI generation, SoX processing, generated audio sources, sampler racks, or glitch/edit-based audio experiments.

## Default Workflow

1. Determine whether REAPER is live and reachable:

```bash
curl -sS --max-time 2 'http://127.0.0.1:8080/_/NTRACK;TRANSPORT'
```

2. If live control is available, prefer the bridge for reversible project mutations and immediate auditioning.
3. If editing `.RPP` files directly, preserve line endings, make a timestamped backup first, and keep edits tightly scoped.
4. For audio processing, inspect inputs and outputs with `soxi` or `sox --i`; run `sox FILE -n stats` when levels matter.
5. Keep generated files named by purpose and transformation. Use WAV or FLAC for intermediates.
6. Never delete source audio or project files unless the user explicitly asks.

## Common Commands

Use the global bridge command when available:

```bash
reaper-bridge --help
reaper-bridge marker "note from Codex"
reaper-bridge cursor 1.71428571428571
reaper-bridge four-floor --track "Drums MIDI" --start 0 --beats 4 --note 36 --velocity 112
reaper-bridge human-four-floor --track "Drums MIDI" --start 0 --seed 20260503
```

The bundled fallback is:

```bash
python ~/.codex/skills/reaper-audio/scripts/reaper_bridge.py --help
```

## References

Load only the reference needed for the task:

- `references/reaper_http_bridge.md`: live REAPER web control, custom bridge protocol, command safety, project-state checks.
- `references/jsfx_instrument_builds.md`: fast live-project workflow for creating custom JSFX instruments, inserting them through the bridge, adding MIDI, and saving.
- `references/rpp_editing_patterns.md`: `.RPP` structure, MIDI event syntax, line-ending and GUID habits.
- `references/sox_glitch_workflows.md`: SoX inspection, synthesis, one-shots, loop sequencing, glitch transformation ideas.
- `references/rs5k_sampler_rack.md`: REAPER-native sampler rack pattern using `Drums MIDI`, RS5K voice tracks, folder buses, and MIDI routing.

## Project Notes

Reusable knowledge belongs in this skill. Project-specific facts belong in the current project, for example `AUDIO_NOTES.md` or `PROJECT_NOTES.md`: tempo, track names, sample paths, current aesthetic direction, render history, and open questions.
