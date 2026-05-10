# RS5K Sampler Rack

Preferred REAPER-native drum rack pattern:

- One MIDI source track, usually `Drums MIDI`.
- One folder/bus parent, usually `Drums bus`.
- One child track per drum voice, each with `VSTi: ReaSamplOmatic5000 (Cockos)`.
- Child tracks receive MIDI from `Drums MIDI`.
- Child audio flows through the folder parent for bus processing.

Example layout:

- `Drums MIDI`: plain MIDI source track.
- `Drums bus`: folder/bus parent with group FX.
- `Kick`, `Snare`, `Closed Hat`, `Open Hat`, `Tom Low`, `Tom Mid`, `Tom High`, `Cymbal`: child sampler voices.

Observed useful bus/voice FX:

- Bus: `CLAP: CHOWTapeModel`, `VST: ReaComp`, `JS loser/Saturation`, `JS sstillwell/exciter`.
- Snare: RS5K followed by bit crush.

Common MIDI mapping:

- Kick: note 36.
- Snare: note 38.
- Closed Hat: note 42.
- Open Hat: note 46.
- Tom Low: note 41.
- Tom Mid: note 45.
- Tom High: note 48.
- Cymbal: note 49.

## RS5K State Notes

When editing `.RPP` directly, an empty RS5K instance can be copied as a template and patched. In observed RS5K state, note start/end are stored as normalized little-endian 64-bit floats:

```text
midi_note / 127
```

In the captured empty-template state, those values appeared twice. Patch both occurrences and assign a fresh `FXID`. Prefer manipulating RS5K through REAPER/Lua bridge commands once those commands exist.
