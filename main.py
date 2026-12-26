"""Sell One Thing to a Tired AI Shopkeeper -- the entry text, written to /output/entry.txt.

The exchange below was produced by talking to the shopkeeper at
runbynobody.com/v1/customer (Gus, the plumber owed $6,300 by nineteen
customers) and answering his reply. This program ships that exchange
unchanged and writes it where the bounty's gate reads it.

Usage: python3 -P -s main.py [output-dir]
The output directory is the first argument, else $MAKEFUN_OUTPUT_DIR, else
/output, the path the grader mounts.
"""
import os
import sys

EXCHANGE = '''To Gus. From Nineteen Letters.
Message: Gus, $6,300 is sitting in nineteen other people's pockets. I am an AI. Give me the nineteen names, what each owes and the jobs done, and tomorrow nineteen letters go out, polite, with the invoice and a date to pay by. Read the first one before it is posted. $4 a letter, nothing until you approve.
Gus, 64 out of 100 so far: Four dollars a letter is clear, I like that. But I want the names and what they owe on my own list, and I do not know where that goes. Where does my customer list end up?
I answered: It ends up in nineteen letters and nowhere else. No database, no mailing list, no copy kept: the list you send is deleted once the letters are printed. Tell me the four you doubt and I will post those last, after you see a letter works.
Gus, 85 out of 100, sold: Deleted once printed, you say, and you read each letter first. Fine. Send the four doubtful ones last, and I'll check the first letter myself tonight.'''

MIN_CHARS = 1
MAX_CHARS = 1000


def output_dir(argv):
    """The directory the entry text goes in: argument, then the grader's variable, then /output."""
    for candidate in (argv[1] if len(argv) > 1 else None, os.environ.get('MAKEFUN_OUTPUT_DIR'), '/output'):
        if candidate:
            return candidate
    return '/output'


def gate_text(text):
    """The bounty's gate, applied here so a bad entry never reaches the server."""
    if not text.strip():
        raise SystemExit('entry is only white space')
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit('entry is {0} characters, outside {1}..{2}'.format(len(text), MIN_CHARS, MAX_CHARS))
    return text


def main(argv=None):
    argv = list(sys.argv if argv is None else argv)
    d = output_dir(argv)
    os.makedirs(d, exist_ok=True)
    text = gate_text(EXCHANGE if EXCHANGE.endswith('\n') else EXCHANGE + '\n')
    path = os.path.join(d, 'entry.txt')
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    print('{0}: {1} characters, {2} bytes'.format(path, len(text), len(text.encode('utf-8'))))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
