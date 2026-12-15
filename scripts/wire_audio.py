#!/usr/bin/env python3
"""Wire one edition's audio into editions-src/day-N.json and longreads.json.

One script for every edition, so the audio block is never hand-written short.
Edition 71 shipped with the full read and all eight chapter players dead
because a hand-written block left out "full" and the segment URLs while the
files sat on the host. This writes the complete block every time: quick, full,
segment1..segment8 URLs, their durations, the chapter labels and the times
reference.

Inputs are the two files the audio step already produces:
  durations  {"full": 1801.7, "quick": 233.5, "segment1": 389.6, ...,
              "lr-full": 1187.0}          ("lr-full" optional)
  labels     [{"key": "segment1", "label": "..."}, ... eight entries]

  python3 scripts/wire_audio.py --day 72 --durations /downloads/ed72units/durations.json \
      --labels /downloads/ed72audio/labels.json
  python3 scripts/wire_audio.py --day 72 ... --check    # show, change nothing

Refuses to write unless every duration is present and every audio file it is
about to reference exists in --audio-dir (default /downloads/morning-paper/audio),
so a missing or misnamed file fails here rather than on the live page.
"""
import argparse, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEGMENTS = ['segment%d' % i for i in range(1, 9)]


def load_json(path):
    with open(path) as f:
        return json.load(f)


def detect_indent(path, data):
    """Match the file's existing formatting so the diff stays readable."""
    try:
        with open(path) as f:
            original = f.read()
    except OSError:
        return 1
    for indent in (1, 2):
        if json.dumps(data, indent=indent, ensure_ascii=False) in (original, original.rstrip('\n')):
            return indent
    return 1


def write_json(path, data, indent):
    with open(path, 'w') as f:
        f.write(json.dumps(data, indent=indent, ensure_ascii=False))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--day', type=int, required=True)
    ap.add_argument('--durations', required=True, help='durations JSON from the audio step')
    ap.add_argument('--labels', required=True, help='chapter labels JSON, eight entries')
    ap.add_argument('--audio-dir', default='/downloads/morning-paper/audio',
                    help='where the audio files live (default /downloads/morning-paper/audio)')
    ap.add_argument('--ext', default='mp3', choices=['mp3', 'm4a'], help='file extension to reference')
    ap.add_argument('--check', action='store_true', help='print the block, write nothing')
    a = ap.parse_args()

    dur_all = load_json(a.durations)
    labels = load_json(a.labels)

    missing = [k for k in ['full', 'quick'] + SEGMENTS if k not in dur_all]
    if missing:
        sys.exit('durations file is missing %s - the audio step did not finish' % ', '.join(missing))
    if [x.get('key') for x in labels] != SEGMENTS:
        sys.exit('labels must be the eight segments in order, got %r'
                 % [x.get('key') for x in labels])

    day = a.day
    urls = {'full': 'audio/d%d-full.%s' % (day, a.ext),
            'quick': 'audio/d%d-quick.%s' % (day, a.ext)}
    for k in SEGMENTS:
        urls[k] = 'audio/d%d-%s.%s' % (day, k, a.ext)

    absent = [u for u in urls.values() if not os.path.exists(os.path.join(a.audio_dir, os.path.basename(u)))]
    if absent:
        sys.exit('audio file(s) not found in %s: %s' % (a.audio_dir, ', '.join(os.path.basename(u) for u in absent)))

    audio = {
        'quick': urls['quick'],
        'full': urls['full'],
        'durations': {k: dur_all[k] for k in ['full', 'quick'] + SEGMENTS},
        'segments': [{'key': x['key'], 'label': x['label']} for x in labels],
        'times': {'full': 'audio/d%d-full.times.json' % day},
    }
    for k in SEGMENTS:
        audio[k] = urls[k]

    day_path = os.path.join(ROOT, 'editions-src', 'day-%d.json' % day)
    src = load_json(day_path)
    indent = detect_indent(day_path, src)
    src['audio'] = audio

    lr_path = os.path.join(ROOT, 'editions-src', 'longreads.json')
    longreads = load_json(lr_path)
    lr = None
    if 'lr-full' in dur_all and str(day) in longreads:
        lr = {'full': 'audio/lr%d-full.%s' % (day, a.ext),
              'durations': {'full': dur_all['lr-full']},
              'times': {'full': 'audio/lr%d-full.times.json' % day}}

    print(json.dumps({'day': day, 'audio': audio, 'longread_audio': lr}, indent=1)[:2000])
    if a.check:
        print('check only: nothing written')
        return

    write_json(day_path, src, indent)
    print('wrote %s' % day_path)
    if lr:
        longreads[str(day)]['audio'] = lr
        write_json(lr_path, longreads, 1)
        print('wrote longread audio for %d in %s' % (day, lr_path))


if __name__ == '__main__':
    main()
