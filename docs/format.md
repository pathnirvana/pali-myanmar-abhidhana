# Format

## Books

There are 25 volumes in 29 books. Volume 4 has three parts (`4a`, `4b`, `4c`) and so has volume 14 (`14`, `14b`, `14c`). The other books are named by volume number with two digits (`01` ... `25`).

## Text files

`text/BOOK/NNNN.txt`, where NNNN is the page of the scan file, not the printed page. UTF-8, Myanmar Unicode. One line of text for one printed line; a hyphen at the end of a line is kept.

Each page was read in strips. A line with a marker stands before each strip:

| Marker | Part of the page |
|---|---|
| `#L1` `#L2` `#L3` | left column: top, middle, bottom |
| `#R1` `#R2` `#R3` | right column: top, middle, bottom |
| `#F1` `#F2` `#F3` | page printed over the full width: top, middle, bottom |

On the first page of the dictionary part the title over both columns is `#F1`, followed by L1 to R3. The markers do not stand at the borders of entries: an entry often goes on in the next strip, column or page. The running head and page number are normally left out, but on some pages they stand as the first line of L1 or R1.

| Sign | Meaning |
|---|---|
| ▢ | one letter or sign that could not be read |
| ⟨၁⟩ | small raised number, as after headwords that are spelled alike |

All other brackets and signs are as printed.

Tables printed in two halves side by side are often written as the left half, then the right half.

## Spellings to expect

The same printed form is sometimes written in different ways. Allow for this when searching:

- ဈ and စျ; ဉာ and ညာ; ဥ် and ဉ်
- ဍ္ဎ and ဎ (a joined form in the print)
- ၐ and ၑ in Sanskrit words
- dashes: - – —
- signs for r above a letter in Sanskrit words

## Page lists

`pages/BOOK.csv`, one row for each scan page:

| Column | Meaning |
|---|---|
| `scan_page` | page of the scan file |
| `printed_page` | number printed in the book. Empty for front pages, blank pages, and pages after the dictionary part |
| `layout` | `columns`, `full`, `banner` (title over two columns), `blank` |
| `lines` | lines counted in the image for each strip, by program, a few by hand. Used by the check; may be off by one or two |
| `latin` | `yes` if the page really prints much Latin script |
| `problem`, `place`, `detail` | what is wrong with the page in the scan. In `detail`, "L2 line 4: ..." gives the text around an unreadable sign |

Printed page numbers were worked out from the distance between scan and printed numbers in each book, and checked against page heads in the scans of 19 books.

## Abbreviations

The books print their own tables of abbreviations for the texts they cite. Volume 9 has one that starts at `text/09/0039.txt`, and volume 4 part 3 has one that starts at `text/4c/0020.txt`.
