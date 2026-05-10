# SoX Glitch Workflows

Use `sox` as the primary audio manipulation tool and `soxi` / `sox --i` for inspection.

```bash
sox --help
sox --help-effect NAME
soxi path/to/file.wav
sox path/to/file.wav -n stats
```

Prefer WAV or FLAC for intermediate files. Use `--norm` or `gain -n` when a chain is likely to clip, unless clipping is intentional.

## One-Shot Patterns

Synthetic snare layer idea:

```bash
sox -n -r 48000 -b 24 samples/snare_body.wav synth 0.18 sine 185-95 vol 0.9 fade t 0 0.18 0.13 lowpass 800 gain -5
sox -n -r 48000 -b 24 samples/snare_wire_noise.wav synth 0.22 pinknoise highpass 1200 lowpass 12000 fade t 0 0.22 0.16 tremolo 80 35 gain -8
sox -n -r 48000 -b 24 samples/snare_click.wav synth 0.025 whitenoise vol 0.35 highpass 4500 lowpass 15000 fade t 0 0.025 0.018 gain -11
sox -m -v 0.8 samples/snare_body.wav -v 1.0 samples/snare_wire_noise.wav -v 0.45 samples/snare_click.wav samples/snare_dry_mix.wav
sox samples/snare_dry_mix.wav samples/basic_snare_01.wav pad 0 0.04 highpass 80 equalizer 200 0.7q 2 equalizer 3500 1.2q 3 compand 0.001,0.05 -70,-70,-18,-8,-6,-3 0 -90 0.001 gain -n -1 fade t 0 0.26 0.12 trim 0 0.26
```

Kick:

```bash
sox -n -r 48000 -b 24 samples/kick_punch_01.wav synth 0.36 sine 92-42 vol 0.95 fade t 0 0.36 0.22 lowpass 900 overdrive 8 18 gain -n -1
```

Closed and open hats:

```bash
sox -n -r 48000 -b 24 samples/hat_closed_01.wav synth 0.075 whitenoise vol 0.32 highpass 6500 lowpass 16000 fade t 0 0.075 0.055 gain -n -6
sox -n -r 48000 -b 24 samples/hat_open_01.wav synth 0.28 whitenoise vol 0.22 highpass 5200 lowpass 15000 fade t 0 0.28 0.22 tremolo 45 25 gain -n -7
```

## Loop Sequencing

For a dry loop, make a silent bed, create delayed event files with `pad`, then mix and trim to length:

```bash
make_event() {
  sox -v "$4" "$1" "tmp/loop_$2.wav" pad "$3"
}

sox -n -r 48000 -b 24 tmp/loop_silence_4s.wav trim 0 4.0
make_event samples/kick_punch_01.wav kick_00 0.000 1.00
make_event samples/basic_snare_01.wav snare_00 0.500 0.96
make_event samples/hat_closed_01.wav hat_00 0.000 0.48
sox -m tmp/loop_silence_4s.wav tmp/loop_*.wav loops/name.wav trim 0 4.0 highpass 35 compand 0.003,0.08 -70,-70,-16,-9,-5,-3 0 -90 0.003 gain -n -1
```

At 120 BPM, one beat is `0.5s`; a 16th is `0.125s`; a 2-bar 4/4 loop is `4.0s`.

## Taste Profile

For glitch experiments, favor controlled chaos:

- Tight edit-glitch rhythms.
- Audible slicing, stuttering, tiny repeats, sudden reverses, rearranged 16th-note fragments.
- Keep the groove legible and preserve punchy transients.
- Use bitcrushing, phasing, echo, and smear as seasoning unless the user asks for destruction.

Useful SoX ingredients:

- Reversal and micro-edits: `reverse`, `trim`, `splice`, `repeat`.
- Time changes: `tempo`, `stretch`, `speed`, `bend`.
- Aliasing and grit: `downsample`, `upsample`, `rate`, `overdrive`, `saturation`, `dither`.
- Comb/metal motion: `flanger`, `phaser`, `chorus`, `delay`, `echo`, `echos`.
- Spectral cuts: `sinc`, `bandpass`, `bandreject`, `equalizer`, `highpass`, `lowpass`.
- Stereo weirdness: `remix`, `swap`, `oops`, `earwax`.
- Diagnostics: `spectrogram`.
