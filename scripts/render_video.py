"""Encode a timed slide video from a Markdown script and numbered PNG frames.

Usage: python3 render.py script.md frames_folder output_folder
Requires ffmpeg on PATH or in FFMPEG. The scratch narration uses the macOS
Samantha voice. Each timed heading starts a new slide. Each following line
of narration produces one text cue and can contain one or two short sentences.
"""
from array import array
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import wave

SAMPLE_RATE = 44100
FFMPEG = os.environ.get('FFMPEG') or shutil.which('ffmpeg')
HEADING = re.compile(r'^## (\d+):(\d\d)\s*[–-]\s*(\d+):(\d\d)\s+[·|—]\s+(.+)$')
PRONUNCIATIONS = {'QMCPy': 'Q M C pie', 'SURE': 'Sure', 'Sobol’': 'SOH boll'}


def run_ffmpeg(*args, capture=False):
    return subprocess.run([FFMPEG, '-nostdin', '-hide_banner', '-loglevel', 'error',
                           '-y', *map(str, args)], check=True, capture_output=capture)


def parse_script(path):
    groups = []
    for line in path.read_text().splitlines():
        line = line.strip()
        heading = HEADING.match(line)
        if heading:
            a, b, c, d, title = heading.groups()
            start = 60 * int(a) + int(b)
            stop = 60 * int(c) + int(d)
            if start != (groups[-1][1] if groups else 0) or start >= stop:
                raise ValueError(f'Check timing on {line}')
            groups.append((start, stop, title, []))
        elif line and groups and not line.startswith(('#', '<!--')):
            groups[-1][3].append(line)
    if not groups or any(not g[3] for g in groups):
        raise ValueError('Each timed section needs at least one line of narration.')
    return groups


def voiceover(text, rate, work):
    speech = text
    for term, phonetic in PRONUNCIATIONS.items():
        speech = speech.replace(term, phonetic)
    aiff = work / 'cue.aiff'
    subprocess.run(['say', '-v', 'Samantha', '-r', str(rate), '-o', str(aiff), speech],
                   check=True)
    raw = run_ffmpeg('-i', aiff, '-ar', SAMPLE_RATE, '-ac', 1, '-f', 's16le',
                     'pipe:1', capture=True).stdout
    samples = array('h')
    samples.frombytes(raw)
    audible = [i for i, sample in enumerate(samples) if abs(sample) > 70]
    if not audible:
        raise ValueError('No audio samples returned from say.')
    first = max(0, audible[0] - SAMPLE_RATE // 20)
    last = min(len(samples), audible[-1] + SAMPLE_RATE // 10)
    return samples[first:last].tobytes()


def stamp(seconds):
    millis = round(seconds * 1000)
    return f'{millis // 3600000:02}:{millis // 60000 % 60:02}:{millis // 1000 % 60:02}.{millis % 1000:03}'


def encode(script, frames, out):
    groups = parse_script(script)
    out.mkdir(exist_ok=True, parents=True)
    captions = ['WEBVTT', '']
    with tempfile.TemporaryDirectory(prefix='sure-video-') as temporary:
        work = Path(temporary)
        audio = bytearray(groups[-1][1] * SAMPLE_RATE * 2)
        frame_list = ['ffconcat version 1.0']
        for i, (start, stop, title, lines) in enumerate(groups, start=1):
            frame = frames / f'frame-{i}.png'
            if not frame.is_file():
                raise FileNotFoundError(frame)
            local_frame = work / f'slide-{i}.png'
            local_frame.symlink_to(frame.resolve())
            frame_list += [f"file '{local_frame.name}'", 'option framerate 24', f'duration {stop-start}']
            target = stop - start
            # Start at conversational pace, adjusting only if the words will not fit.
            rate = 151
            voices = [voiceover(line, rate, work) for line in lines]
            required = sum(map(len, voices)) / (2 * SAMPLE_RATE) + .16 * (len(lines)-1)
            if required + .6 > target:
                rate = math.ceil(rate * (required + .2) / (target - .5)) + 2
                if rate > 178:
                    raise ValueError(f'Shorten narration on slide {i}. Required {rate} words/minute.')
                voices = [voiceover(line, rate, work) for line in lines]
            speech_time = sum(map(len, voices)) / (2 * SAMPLE_RATE)
            room = target - speech_time
            if room < .35:
                raise ValueError(f'Shorten slide {i} or extend its allotted time; cue exceeds this slide.')
            lead = min(.45, room / 4)
            tail = min(.25, room / 4)
            between = min(.7, (room - lead - tail) / max(1, len(lines)-1))
            position = round((start + lead) * SAMPLE_RATE) * 2
            for line, voice in zip(lines, voices):
                end = position + len(voice)
                if end > stop * SAMPLE_RATE * 2:
                    raise ValueError(f'Audio clipped at end of slide {i}')
                audio[position:end] = voice
                captions += [f'{stamp(position / (2*SAMPLE_RATE))} --> {stamp(end / (2*SAMPLE_RATE))}', line, '']
                position = end + round(between * SAMPLE_RATE) * 2
            print(f'Slide {i}: {title} | {start}–{stop}s | speech {speech_time:.2f}s | {rate} wpm', flush=True)
        frame_list += [f"file '{local_frame.name}'", 'option framerate 24']
        (work/'frames.txt').write_text('\n'.join(frame_list)+'\n')
        vtt = out/'captions.vtt'
        vtt.write_text('\n'.join(captions).rstrip()+'\n')
        with wave.open(str(work/'speech.wav'), 'wb') as wav:
            wav.setparams((1, 2, SAMPLE_RATE, 0, 'NONE', 'not compressed'))
            wav.writeframes(audio)
        run_ffmpeg('-f','concat','-safe','0','-i',work/'frames.txt','-i',work/'speech.wav','-i',vtt,
                   '-map','0:v:0','-map','1:a:0','-map','2:s:0','-r','24',
                   '-vf','scale=1280:720:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709',
                   '-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast',
                   '-tune','stillimage','-crf','18','-c:a','aac','-b:a','96k','-c:s','mov_text',
                   '-metadata:s:s:0','language=eng','-metadata:s:a:0','language=eng',
                   '-metadata','title=SURE 2027 project preview','-movflags','+faststart',
                   '-t',groups[-1][1],out/'smarter-sampling.mp4')


if __name__ == '__main__':
    if not FFMPEG:
        raise SystemExit('Install ffmpeg or set FFMPEG to its executable path.')
    encode(*(Path(arg) for arg in sys.argv[1:]))
