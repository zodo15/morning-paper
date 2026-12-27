#!/usr/bin/env python3
"""Run align_audio.py's silence-anchored path.

transcribe_clips() shells out to `tools read` per 30-second clip, which is not
available in this box; the retry ladder then stalls the run for minutes. The
aligner already has a documented fallback for exactly that case, so force it
and keep the rest of the pipeline unchanged (pause-anchored DP + block match).
"""
import sys, importlib.util
spec = importlib.util.spec_from_file_location('aa', 'scripts/align_audio.py')
aa = importlib.util.module_from_spec(spec); spec.loader.exec_module(aa)
aa.transcribe_clips = lambda audio, tmpdir: None
aa.main()
