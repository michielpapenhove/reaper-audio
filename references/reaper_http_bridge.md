# REAPER HTTP Bridge

REAPER's built-in web control server can accept ordered command batches:

```bash
curl 'http://127.0.0.1:8080/_/COMMAND;COMMAND;COMMAND'
```

Useful built-in commands and queries:

- `1007`: transport play.
- `1008`: transport pause.
- `40667`: transport stop.
- `TRANSPORT`: query play state, position, repeat, and timeline strings.
- `TRACK`: query track list, flags, volume/pan, sends/receives, meters, and colors.
- `MARKER`: query marker list.
- `NTRACK`: query track count.
- `GET/EXTSTATE/section/key`: query normal REAPER extstate.
- `SET/EXTSTATE/section/key/value`: set normal REAPER extstate.

## Codex Bridge

The local bridge script currently used in REAPER:

- Lua script: `/home/michiel/.config/REAPER/Scripts/codex_bridge.lua`
- Action ID: `_RS311088e2c8239f4632c8408b58e5894a0f7447dd`
- Protocol: set `ExtState` key `Codex/cmd` to a JSON object, trigger the bridge action in the same ordered web batch, then read `Codex/result`.
- Result format: `ok:{...}` or `error:{...}` with a JSON object payload.

Project-independent CLI:

```bash
reaper-bridge --help
reaper-bridge marker "hello"
reaper-bridge cursor 1.71428571428571
reaper-bridge four-floor --track "Drums MIDI" --start 3.42857142857143 --beats 4 --note 36 --velocity 112
reaper-bridge human-four-floor --track "Drums MIDI" --start 5.14285714285714 --seed 20260503
reaper-bridge --json '{"cmd":"marker","text":"raw JSON marker"}'
reaper-bridge --transport file --json '{"cmd":"midi_notes","track":"Synth","start_seconds":0,"beats":16,"notes":[]}'
```

The CLI defaults to `--transport auto`. Small commands are sent directly through `SET/EXTSTATE`; larger JSON payloads are written to a temporary command file and REAPER receives only `{"cmd_file":"/tmp/..."}`. The Lua bridge reads, parses, and removes that file. This avoids URL/ExtState size trouble for dense MIDI, slice edits, automation curves, and generated arrangements.

Known bridge commands:

- `{"cmd":"marker","text":"..."}` creates a marker at the edit cursor.
- `{"cmd":"cursor","seconds":1.25}` moves the edit cursor.
- `{"cmd":"four_floor","track":"Drums MIDI","start_seconds":0,"beats":4,"note":36,"velocity":112}` creates a MIDI item with one note per beat.
- `{"cmd":"midi_notes","track":"Drums MIDI","start_seconds":0,"beats":4,"notes":[...]}` creates arbitrary note events. Each note supports `beat`, `delay_ms`, `dur_qn`, `note`, `velocity`, and `channel`.
- `{"cmd":"cmin_four_chords","track":"Synth","start_seconds":6.85714285714286}` creates a four-bar C minor progression: `Cm`, `Ab`, `Eb`, `Bb`.
- `{"cmd":"space_opera_melody","track":"Synth","start_seconds":0}` creates a four-bar heroic space-opera fanfare-style melody without needing a large note-array payload.

## Safety Checks

Before mutating a live project, check which project/session REAPER is likely controlling:

```bash
curl -sS --max-time 2 'http://127.0.0.1:8080/_/NTRACK;TRANSPORT;MARKER'
```

When richer Lua bridge commands exist, prefer explicit project identity checks such as `get_project_path`, `get_track_list`, and `snapshot`.

## Payload Notes

Large raw arrays previously exposed weakness in the direct URL/ExtState path. Prefer `reaper-bridge` with `--transport auto` or `--transport file` for arbitrary note arrays and future bulk-edit commands.
