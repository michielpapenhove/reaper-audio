# JSFX Instrument Builds

Use this pattern when the user wants a playable REAPER instrument in a live, mostly empty project.

## Fast Live Workflow

1. Confirm REAPER is reachable and inspect project shape:

```bash
curl -sS --max-time 2 'http://127.0.0.1:8080/_/NTRACK;TRANSPORT'
```

2. Create the JSFX in REAPER's user effects folder:

```bash
mkdir -p ~/.config/REAPER/Effects/Codex
```

The JSFX file should start with a stable `desc:` line, for example:

```js
desc:Codex/Filthy Sine Bass
tags:instrument synth bass mono sine dirty
```

3. Insert the JSFX with the bridge:

```bash
reaper-bridge --json '{"cmd":"jsfx_instrument","track":"Filthy Sine Bass","fx_name":"JS: filthy_sine_bass","clear_fx":true}'
```

Fresh JSFX files may not immediately resolve by their `desc:` name in a live REAPER session. If `JS: Codex/Name` fails, try the file stem such as `JS: filthy_sine_bass`; REAPER can still display the final FX name from `desc:` after insertion.

4. Set normalized FX params when useful:

```bash
reaper-bridge --json '{"cmd":"fx_param","track":"Filthy Sine Bass","fx":0,"param":3,"value":0.54}'
```

5. Add a short audition MIDI item:

```bash
reaper-bridge --transport file --json '{"cmd":"midi_notes","track":"Filthy Sine Bass","start_seconds":0,"beats":16,"item_name":"Bass basis riff","notes":[{"beat":0,"dur_qn":0.9,"note":36,"velocity":108}]}'
```

6. Verify and save:

```bash
reaper-bridge --json '{"cmd":"fx_list","track":"Filthy Sine Bass"}'
reaper-bridge --json '{"cmd":"item_list","track":"Filthy Sine Bass"}'
curl -sS --max-time 2 'http://127.0.0.1:8080/_/40026'
```

## Monophonic Dirty Bass Starting Point

For a "dirty but sine-based" bass, keep the core oscillator simple and put motion around it:

- MIDI-monophonic note handling with glide.
- Sine oscillator plus optional octave sub.
- Fast amp envelope and a filter envelope.
- Slow pitch drift plus beat-rate wobble.
- Gentle noise layer gated by the envelope.
- Drive and simple fold before a lowpass/state-variable filter.
- Expose sliders for output, transpose, glide, drive, fold, grime, cutoff, resonance, envelope-to-cutoff, ADSR, drift, wobble, noise, and sub.

Keep the first version compact and playable. Save heavier modulation, parallel processing, resampling, and multi-track dirt layers for follow-up passes.
