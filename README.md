# Tipiṭaka Pāḷi-Myanmar Abhidhān: computer text

တိပိဋက ပါဠိ-မြန်မာ အဘိဓာန်

The text of the large Pāḷi-Burmese dictionary of the Tipiṭaka, 25 volumes in 29 books, typed page by page from scans of the printed books. The dictionary was compiled by Burmese monks and published in Yangon by the Buddha Sāsana organisation of Burma, later the Department of Religious Affairs.

**The text was read from the scans by an AI model and has not been proofread by a person.** Check the scan before you rely on a reading.

## State

| Part | State |
|---|---|
| Page text, all 29 books | done: 25,661 pages. The other 39 scan pages are blank |
| List of missing, cut and unreadable pages | done |
| Corrections | volume 7: 157 misreadings and the book's own printed corrections; volume 8: 735 corrections; volume 9: 234 corrections; volume 10: 218 corrections; volume 12: 166 corrections; volume 14 part 1: 57 corrections; volume 14 part 2: 81 corrections; volume 14 part 3: 61 corrections; volume 19: 113 corrections; volume 20: 47 corrections; volume 21: 60 corrections. Other books not started |
| Dictionary entries (headword, grammar, meanings, citations) | volume 7: 6,774 entries, volume 8: 6,366, volume 9: 6,535, volume 10: 7,084, volume 12: 6,866, volume 14 part 1: 5,627, volume 14 part 2: 6,866, volume 14 part 3: 9,815, volume 19: 9,097, volume 20: 7,270, volume 21: 8,039 entries, not proofread by a person. Other books not started |
| English translation | volume 7: all 6,774 entries, volume 8: all 6,366, volume 9: all 6,535, volume 10: all 7,084, volume 12: all 6,866, volume 14 part 1: all 5,627, volume 14 part 2: all 6,866, volume 14 part 3: all 9,815, volume 19: all 9,097, volume 20: all 7,270, volume 21: all 8,039 entries, **AI draft, not reviewed by a person**. Other books not started |

Three dictionary pages are missing from the scans: volume 11 page 398, volume 14 part 1 page 427, volume 22 page 879. Some front pages are missing too: see [docs/PHOTO_LIST.md](docs/PHOTO_LIST.md).

## What is here

| Path | Contents |
|---|---|
| `text/BOOK/NNNN.txt` | the text, one file for each scan page, one line for each printed line |
| `pages/BOOK.csv` | for each scan page: printed page number, layout, number of lines, what is wrong with it |
| `entries/BOOK.jsonl` | the dictionary entries, one on each line |
| `corrections/BOOK.csv` | corrections to the page text, used when the entries are made |
| `notes/BOOK.csv` | mistakes that are in the printed book and are kept |
| `doubts/BOOK.csv` | places still undecided |
| `en/BOOK.jsonl` | English of the Burmese parts of the entries, AI draft |
| `sources.csv` | the 29 scan files: size, SHA-256, web address |
| [docs/format.md](docs/format.md) | book names, page numbers, signs used in the text |
| [docs/entries.md](docs/entries.md) | format of the entries, corrections, notes and doubts |
| [docs/translation.md](docs/translation.md) | format of the English file, signs and rules |
| [docs/glossary.csv](docs/glossary.csv) | English for the terms that come back often |
| [docs/abbreviations.csv](docs/abbreviations.csv) | the dictionary's signs for books and grammar |
| [docs/how-made.md](docs/how-made.md) | how the text was made and checked, known weak points |
| [docs/PHOTO_LIST.md](docs/PHOTO_LIST.md) | pages for which a photograph from another copy is needed |
| `tools/` | get the scans, cut them into strips, check the text; `roman.py` writes Myanmar-script Pāḷi and the citations in roman letters |

The scans are not in this repository. They are offered at [bthar-mx/tipitaka-abhidhana](https://github.com/bthar-mx/tipitaka-abhidhana), and `sources.csv` identifies the exact files.

## How to use it

To find printed page 45 of volume 7, look for 45 under `printed_page` in `pages/07.csv`. The scan page is 105, so the text is in `text/07/0105.txt`.

```
python3 tools/check_text.py          # check all text files, a few seconds, needs only Python 3
python3 tools/get_scans.py 07        # fetch the scan of volume 7 and check it
```

To read a book again from the scan, see "Doing it again" in [docs/how-made.md](docs/how-made.md).

## Rules for this repository

- Files in `text/` show what was read from the page. They are not edited. Corrections are kept in `corrections/` (page, strip, line, old, new, reason) and applied when the entries are made.
- Files in `entries/` are made by a program. To change the text of an entry, add a correction.
- Printed mistakes and old spellings are kept as printed.

To report an error, give the book, the scan page, the strip and line (for example 07, 105, L2 line 4), and what the scan shows.

## Licence

See [LICENSE.md](LICENSE.md). Our own part is under CC BY-ND 4.0. The dictionary itself belongs to its makers.
