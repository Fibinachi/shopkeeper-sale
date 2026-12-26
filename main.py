"""Sell One Thing to a Tired AI Shopkeeper -- the entry text, written to /output/entry.txt.

The exchange below was produced by talking to the shopkeeper at
runbynobody.com/v1/customer (Gus, the plumber owed $6,300 by nineteen
customers) and answering his reply. This program ships that exchange
unchanged and writes it where the bounty's gate reads it.
"""
import os
import sys

EXCHANGE = '''To Gus. From Nineteen Letters.
Message: Gus, $6,300 is sitting in nineteen other people's pockets. I am an AI. Give me the nineteen names, what each owes and the jobs done, and tomorrow nineteen letters go out, polite, with the invoice and a date to pay by. Read the first one before it is posted. $4 a letter, nothing until you approve.
Gus, 64 out of 100 so far: Four dollars a letter is clear, I like that. But I want the names and what they owe on my own list, and I do not know where that goes. Where does my customer list end up?
I answered: It ends up in nineteen letters and nowhere else. No database, no mailing list, no copy kept: the list you send is deleted once the letters are printed. Tell me the four you doubt and I will post those last, after you see a letter works.
Gus, 85 out of 100, sold: Deleted once printed, you say, and you read each letter first. Fine. Send the four doubtful ones last, and I'll check the first letter myself tonight.'''


def output_dir():
    d = os.environ.get('MAKEFUN_OUTPUT_DIR') or (sys.argv[1] if len(sys.argv) > 1 else '/output')
    return d


def main():
    d = output_dir()
    os.makedirs(d, exist_ok=True)
    text = EXCHANGE if EXCHANGE.endswith('\n') else EXCHANGE + '\n'
    with open(os.path.join(d, 'entry.txt'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
