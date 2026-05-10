# RPP Editing Patterns

REAPER `.RPP` files are text project files and can be edited programmatically for project structure, tracks, media items, inline MIDI, routing, markers, regions, and rough arrangements.

Confirmed habits:

- Preserve existing line endings. Many REAPER project files use CRLF.
- Make a timestamped backup before substantial edits.
- Generate fresh GUIDs for new tracks, track IDs, items, item IGUIDs, pooled MIDI IDs, source GUIDs, and FX IDs.
- Insert new tracks before the final root `>` of the project.
- Keep existing tracks untouched unless the user asks for changes.
- Prefer relative media paths into the project `Media/` folder.
- Do not assume MIDI tracks make sound; they need an instrument, MIDI hardware output, or routing.

## Project Basics

Tracks are top-level blocks under `<REAPER_PROJECT ...>`:

```text
  <TRACK {GUID}
    NAME "Track Name"
    ...
  >
```

Items are nested inside tracks:

```text
    <ITEM
      POSITION 0
      LENGTH 1.71428571428571
      ...
    >
```

Inline MIDI item source:

```text
      <SOURCE MIDI
        HASDATA 1 960 QN
        CCINTERP 32
        POOLEDEVTS {GUID}
        E 0 90 3c 7f
        E 240 80 3c 00
        E 0 b0 7b 00
      >
```

External MIDI source:

```text
      <SOURCE MIDI
        FILE "Media/random_glitch_notes_140bpm.mid"
      >
```

## MIDI Events

RPP inline MIDI event syntax:

```text
E delta status note velocity
```

Examples:

- `E 0 90 3c 7f`: note-on immediately, MIDI note 60, velocity 127, channel 1.
- `E 240 80 3c 00`: after 240 PPQ ticks, note-off for note 60.
- `E 0 b0 7b 00`: all-notes-off on channel 1.

At 960 PPQ:

- Quarter note: `960`
- Eighth note: `480`
- Sixteenth note: `240`
- Thirty-second note: `120`

## Tempo Math

At 140 BPM:

- 1 beat = `60 / 140 = 0.42857142857143` seconds.
- 1 bar of 4/4 = `1.71428571428571` seconds.
- 2 bars = `3.42857142857143` seconds.
- 4 bars = `6.85714285714286` seconds.
