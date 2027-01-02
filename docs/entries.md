# The dictionary entries

`entries/BOOK.jsonl` holds the entries of one book, one entry on each line, in the order of the book. So far there are four books: `07` (6,774 entries), `08` (6,366 entries), `09` (6,535 entries) and `10` (7,084 entries).

The entries are made by a program from the page text in `text/` and the corrections in `corrections/`. Do not edit them by hand. To change something, add a correction.

**No person has proofread them.** See "Known limits" at the end.

## An example

```json
{"id": "07-141-06",
 "headword": "စတုပရိသန္တရ", "iast": "catuparisantara", "homonym": null,
 "pos": "န",
 "etymology": [{"t": "pi", "s": "စတုပရိသာ+အန္တရ"}],
 "body": [
  {"kind": "sense", "senses": [""], "parts": [{"t": "my", "s": "ပရိသတ် ၄-ပါး အလယ်။"}]},
  {"kind": "example", "senses": [""], "parts": [
    {"t": "pi", "s": "စတုပရိသန္တရေ ပတ္ထတဂုဏံ ဝေဇ္ဇံ ဒိသွာ။"},
    {"t": "cite", "s": "ဝိ၊ဋ္ဌ၊၃။၃၉၆။", "abbr": "ဝိ၊ဋ္ဌ", "vol": 3, "pages": "၃၉၆", "check": "found"},
    {"t": "punct", "s": "(–"},
    {"t": "cite", "s": "မ၊ဋ္ဌ၊၁။၉၅။", "abbr": "မ၊ဋ္ဌ", "vol": 1, "pages": "၉၅", "check": "word found"},
    {"t": "punct", "s": ")"}]}],
 "printed_page": 141,
 "start": {"page": 201, "strip": "R1", "line": 8}, "end": {"page": 201, "strip": "R1", "line": 11}}
```

## Fields of an entry

| Field | Contents |
|---|---|
| `id` | book, printed page, number of the entry on that page. Ids will not change once translation starts |
| `headword`, `iast` | the headword in Myanmar letters and in roman letters. `iast` is null where the printed form cannot be a Pāḷi word |
| `homonym` | 1, 2, 3 … if the book numbers words of the same spelling, otherwise null |
| `forms` | only if the book prints more than one form in the headword: each form in both scripts |
| `pos` | grammar sign, as in the book's table (see `abbreviations.csv`) |
| `headword_printed` | what stands in the place of the headword, where the book has lost it (12-938-03) |
| `pos_printed` | the sign as printed, if that differs from `pos` |
| `etymology` | the text in square brackets after the headword, in parts |
| `etymology_brackets` | only if a square bracket is missing or wrong in the print: what stands there |
| `body` | the rest of the entry, in blocks |
| `printed_page` | page number in the book |
| `start`, `end` | first and last line: scan page, strip, line, as in `text/` |
| `appendix` | `true` if the entry stands in the additions at the end of the book (in book 08 from printed page 779), not in the main part. A word can stand in both |
| `corrected` | the corrections used in this entry |
| `notes` | mistakes and odd spellings that are really in the print |
| `flags` | anything else unusual about the entry |

A field that would be empty is left out, except `homonym` and `iast`.

## Blocks

Each block of `body` has a `kind`, the `senses` it belongs to, and its text in `parts`.

| `kind` | Contents |
|---|---|
| `sense` | a meaning in Burmese |
| `example` | a quotation with its citations, or citations alone |
| `xref` | "see the word …" |
| `note` | a remark by the compilers, often in brackets |

- `senses` is a list. `"၁"` is meaning 1 and `"၁က"` is part က of meaning 1. `""` means that the entry has only one meaning, without a number.
- The book gives all meanings first and then the examples, which repeat the numbers. In long entries it repeats the meaning too. The repeated text is kept in the example.
- Remarks can stand in `( )` or `[ ]`. The numbered points of a remark are `note` blocks, not meanings.
- `"numbered": false` means the book prints no number there. The block then belongs to all meanings listed in `senses`.
- `pos` in a block: a grammar sign printed inside the entry. It belongs to that meaning.

## Parts

Each part has a type `t` and the text `s`. All the parts of an entry together give the whole printed text.

| `t` | Contents |
|---|---|
| `my` | Burmese |
| `pi` | Pāḷi |
| `sa` | Sanskrit |
| `cite` | citation, or the sign of a printed edition before မူကွဲ, "variant reading" (သီ, သျာ, ကံ, ဣ, က) |
| `xref` | cross reference |
| `variant` | another reading, given in brackets |
| `mark` | number of a meaning, such as (၁) or (က), or number of a point inside a remark |
| `pos` | grammar sign |
| `punct` | brackets, dashes and other signs between parts |
| `unparsed` | text that did not fit. `t2` is the likely type and `why` the reason |

A word split at the end of a line is joined again. Hyphens that belong to the text are kept.

### Citations

| Field | Contents |
|---|---|
| `s` | as printed |
| `abbr` | the book cited, as in `abbreviations.csv` |
| `abbr_printed` | the sign as printed, if it has a misprint |
| `vol`, `pages` | volume (null if none) and pages. `pages` is empty if the book names a work without a page |
| `short` | true if the book prints only the page and leaves the rest to the citation before |
| `check` | result of a comparison with a computer text of the Tipiṭaka that has the page numbers of the Burmese edition |

Values of `check`:

| Value | Meaning |
|---|---|
| `found`, `partly found`, `not found` | the quotation was looked for on that page |
| `found on page N` | the quotation is on page N, not on the page cited |
| `word found`, `word partly found`, `word not found` | there is no quotation, so the headword was looked for |
| `found, cited by verse`; `cited by verse, not compared` | the work is cited by verse number |
| `no such page`, `no such volume`, `no page given` | the page could not be opened |
| `text not in our copy` | the work was not available for comparison |

"Not found" does not mean that the citation is wrong. The two editions differ in places, the dictionary shortens quotations, and the word may stand there in another form.

### Cross references

`to` lists the entries meant. `id` is the entry in this book. It is missing if the word is in another volume or was not found. `senses` and `homonym` are given if the book names them. `rel` is `entry before` or `entry after` where the book says only "see the word above" or "below".

## The other files

| File | Contents |
|---|---|
| `corrections/BOOK.csv` | `misread`: our text differed from the scan. `book`: corrections printed at the end of the book itself. `old` and `new` are pieces of one line |
| `notes/BOOK.csv` | mistakes in the print. The text keeps what is printed; `probably_meant` is our opinion |
| `doubts/BOOK.csv` | places still undecided, with the other possible reading |
| `docs/abbreviations.csv` | the signs from the book's own tables. Signs in the group "not in a table" are used in the book but not explained there |

`misread` rows were made only after looking at the scan at that place. Word lists and the Tipiṭaka text were used only to find places to look at.

## Known limits (volume 7)

- The title page says 6,775 headwords. There are 6,774 entries. No missing entry was found.
- The Pāḷi quotations and the citations were compared with the Tipiṭaka text and the differences looked at in the scan. If the text shows a correct Pāḷi word where the print has a mistake, this check does not notice it.
- Volume 12 prints plain ဌ for ဋ္ဌ (aṭṭhakathā) in about 137 citations, and plain ဂ, ပ, ဟ or ဇ for the Sanskrit letters ၐ and ၑ in about 65 etymologies. This was looked at in the scan. The text keeps it, without a note at each place.
- Volume 14 part 1: printed page 427 is missing in the scan. The end of 14-426-10, about 8 headwords and the beginning of 14-428-01 are lost.
- Volume 14 part 1: scan page 448 is a second scan of printed page 399 and is left out. The book itself prints two entries twice: 14-452-05 and 14-452-06 stand again as 14-453-01 and 14-453-02. Both are kept.
- Volume 14 part 1: in about 50 entries a bracket has no partner. In two of them, 14-547-05 and 14-717-07, the etymology therefore stands in the body, as a note. In a headword the second spelling in brackets can stand before the syllable it replaces: ပထ(ဝိ)ဝီ is ပထဝီ or ပထဝိ.
- Volume 14 part 2: in about 70 entries a bracket has no partner in the print. In 14b-332-05 the book prints the meanings (၃) and (၄) with their examples twice; both are kept.
- Volume 14 part 3: in about 100 entries a bracket has no partner. The book prints three entries twice: 14c-628-06 stands again as 14c-628-11, 14c-655-02 as 14c-655-10, and 14c-813-07 as 14c-813-09. All are kept. Whether a hyphen at a line end divides a word or is a real dash between two meanings was decided by the context; a few may be wrong.
- Volume 19: the title page says 9,112 headwords. There are 9,097 entries, and every headword of the index at the end of the book was found. In Sanskrit words the book prints plain ဂ for the letter ၐ and plain ပ for ၑ, and leaves out the r above a letter (repha). This was looked at in the scan. The text keeps it, without a note at each place. In about 50 entries a bracket has no partner. Hyphens at line ends were decided by the context, as in volume 14 part 3.
- Volume 20: the title page says 7,199 headwords. There are 7,270 entries, and every headword of the index at the end of the book was found. In entry 20-025-05 and the next one, two printed lines stand in the wrong order; the text keeps them as printed, with a note. In about 75 entries a bracket has no partner. Hyphens at line ends were decided by the context, as in volume 14 part 3.
- Volume 21: the title page says 7,885 headwords. There are 8,039 entries, and every headword of the index at the end of the book was found. In many Sanskrit words of the later part the book prints plain ဂ for the letter ၐ and plain ပ for ၑ, as in volume 19; the text keeps it, without a note at each place. In 21-028-03 and 21-631-03 a few Burmese words are printed as Latin letters, because the Burmese font was not set; it is kept as printed. In about 60 entries a bracket has no partner. Hyphens at line ends were decided by the context, as in volume 14 part 3.
- The Burmese text has no such check. It was compared with the scan only in samples and at unusual spellings.
- Whether a short word is Burmese or Pāḷi was decided by a program, which is sometimes wrong.
- Kind, sense number and limits of the blocks were set by a program. In 45 entries they were wrong and were put right by hand, mostly where the book puts a long remark between meanings and examples. There may be more. The text itself is complete.
