#!/usr/bin/env python3
"""Run align_audio.py's silence-anchored path (see README: allowed when transcription is unavailable in-box)."""
import sys, importlib.util
spec = importlib.util.spec_from_file_location('aa', 'scripts/align_audio.py')
aa = importlib.util.module_from_spec(spec); spec.loader.exec_module(aa)
aa.transcribe_clips = lambda audio, tmpdir: None
aa.main()
