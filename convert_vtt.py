import glob, html, os, re
files = sorted(glob.glob('sub*.hi.vtt')) or sorted(glob.glob('sub*.vtt'))
print('vtt files:', files)
assert files, 'No Hindi subtitle file was downloaded'
lines = open(files[0], encoding='utf-8', errors='ignore').read().splitlines()
out = []
for line in lines:
    m = re.match(r'^(\d+):(\d+):(\d+)\.\d+ -->', line)
    if m:
        h, mi, s = int(m.group(1)), int(m.group(2)), int(m.group(3))
        out.append(f'[{h*60+mi}:{s:02d}] ')
    elif line and not line.startswith('WEBVTT') and not line.startswith('Kind:') and not line.startswith('Language:') and '-->' not in line and not line.strip().isdigit():
        clean = html.unescape(re.sub(r'<[^>]+>', '', line)).strip()
        if clean:
            if out and out[-1].endswith('] '):
                out[-1] += clean
            else:
                out.append(clean)
part = os.environ.get('PART_NAME', 'part')
open(f'{part}-transcript.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('transcript lines:', len(out))
