# Tipiṭaka Pāḷi-Myanmar Abhidhān: computer text

တိပိဋက ပါဠိ-မြန်မာ အဘိဓာန်

The text of the large Pāḷi-Burmese dictionary of the Tipiṭaka, 25 volumes in 29 books, typed page by page from scans of the printed books. The dictionary was compiled by Burmese monks and published in Yangon by the Buddha Sāsana organisation of Burma, later the Department of Religious Affairs.

**The text was read from the scans by an AI model and has not been proofread by a person.** Check the scan before you rely on a reading.

## State

| Part | State |
|---|---|
| Page text, all 29 books | done: 25,661 pages. The other 39 scan pages are blank |
| List of missing, cut and unreadable pages | done |
| Corrections | not started |
| Dictionary entries (headword, grammar, meanings, citations) | not started |
| English translation | not started |

Three dictionary pages are missing from the scans: volume 11 page 398, volume 14 part 1 page 427, volume 22 page 879. Some front pages are missing too: see [docs/PHOTO_LIST.md](docs/PHOTO_LIST.md).

## What is here

| Path | Contents |
|---|---|
| `text/BOOK/NNNN.txt` | the text, one file for each scan page, one line for each printed line |
| `pages/BOOK.csv` | for each scan page: printed page number, layout, number of lines, what is wrong with it |
| `sources.csv` | the 29 scan files: size, SHA-256, web address |
| [docs/format.md](docs/format.md) | book names, page numbers, signs used in the text |
| [docs/how-made.md](docs/how-made.md) | how the text was made and checked, known weak points |
| [docs/PHOTO_LIST.md](docs/PHOTO_LIST.md) | pages for which a photograph from another copy is needed |
| `tools/` | get the scans, cut them into strips, check the text |

The scans are not in this repository. They are offered at [bthar-mx/tipitaka-abhidhana](https://github.com/bthar-mx/tipitaka-abhidhana), and `sources.csv` identifies the exact files.

## How to use it

To find printed page 45 of volume 7, look for 45 under `printed_page` in `pages/07.csv`. The scan page is 105, so the text is in `text/07/0105.txt`.

```
python3 tools/check_text.py          # check all text files, a few seconds, needs only Python 3
python3 tools/get_scans.py 07        # fetch the scan of volume 7 and check it
```

To read a book again from the scan, see "Doing it again" in [docs/how-made.md](docs/how-made.md).

## Rules for this repository

- Files in `text/` show what was read from the page. They are not edited. Corrections will be kept in separate files (page, line, old, new, reason) and applied when the entries are made.
- Printed mistakes and old spellings are kept as printed.

To report an error, give the book, the scan page, the strip and line (for example 07, 105, L2 line 4), and what the scan shows.

## Licence

See [LICENSE.md](LICENSE.md). Our own part is under CC BY-ND 4.0. The dictionary itself belongs to its makers.
