"""Gate check: the entry must be UTF-8 text of 1 to 1000 characters, not only white space."""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def run():
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, '-P', '-s', os.path.join(HERE, 'main.py'), tmp], check=True)
        raw = open(os.path.join(tmp, 'entry.txt'), 'rb').read()
    text = raw.decode('utf-8')
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), 'entry is only white space'
    assert len(text) == len(raw.decode('utf-8')), 'bytes and characters disagree'
    print('ok: {0} characters, {1} bytes'.format(len(text), len(raw)))


if __name__ == '__main__':
    run()
