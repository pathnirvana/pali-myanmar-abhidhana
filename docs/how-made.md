# How the text was made

December 2026.

1. **Scans.** The 29 PDF files listed in `sources.csv`.
2. **Cutting.** `tools/cut_pages.py` cuts each page into six strips (three for each column), or three strips for a page printed over the full width. A letter is never cut in two. The program also counts the lines in each strip.
3. **Reading.** An AI model (Claude Opus 5.6) looked at the strips and typed what it saw, following `tools/reader_instructions.txt`. It was told to use no other text of the dictionary and to correct nothing.
4. **Checking by program.** Each page was checked for missing strips, wrong number of lines, repeated lines, unreadable signs and foreign letters (the same tests as `tools/check_text.py`). A page that failed was read again, or compared with the image if the page itself is unusual.
5. **Checking by eye.** Three strips from each book were compared with the text by the same kind of AI model.

## Results of the checks

- All 25,661 pages that are not blank have a text file.
- For 23 books we compared the text with another computer reading of the same dictionary, 20,710 pages. No skipped or invented passage was found in this text.
- Of 216,799 headwords in a separate headword index, 98.5% were found on their page or the next one. The index has mistakes of its own.
- 46 random pages (two from each of the 23 books, 80,048 letters) were compared letter by letter with the other reading. The two differed in 642 places. For 249 of them an AI model looked at the scan without knowing which reading was which: this text was right in 215, the other in 19, and 15 could not be decided. By that sample, this text has roughly 50 errors in 80,000 letters (0.06%) that the other reading would show. **The true number of errors is higher**, because mistakes shared by both readings are not seen. No Burmese or Pāḷi scholar has checked the text.

## Weak points

- **Worn type.** In many books the metal type was worn. တ can look like ဘ, ဟ or က; ဝ like င, ာ or ပ; ဓ like ခ; ထ like ဆ. In some places the shape was typed, not the letter meant, and the result is not a word. A check against word lists finds many of these.
- **Pages with unreadable signs (▢)** are most common in volumes 18 (26% of pages), 17 (23%), 16 (16%), 11 (16%), 13 (14%), 4 part 1 (11%) and 15 (11%). All other books have 4% or less.
- **Similar signs:** ိ and ီ; ၈ and ဂ; ၀ and ဝ; ၊ and ။ where the print is broken.
- **Lists of donors** in the front pages are smeared in some scans, so names there are uncertain.
- **A divided footnote:** in volume 23, scan page 647, a footnote runs across both columns, so half of it stands in L3 and half in R3.

## Doing it again

1. Install Python 3.8 or later, poppler (for `pdftoppm` and `pdfinfo`), and the packages in `tools/requirements.txt`.
2. `python3 tools/get_scans.py 07`
3. `python3 tools/cut_pages.py 07` writes the strips to `work/strips/07/`. Some pages were cut again by hand settings, which the program describes at its top: `python3 tools/cut_pages.py 07 105 F` cuts one page as a full-width page. Compare the result with `layout` in `pages/07.csv`. A few covers and pages with sideways captions were cut by hand.
4. Give the strips to a reader, person or program, with `tools/reader_instructions.txt`.
5. `python3 tools/check_text.py --dir work/out 07`

## Volume 7: entries and translation

1. **Corrections.** Programs looked for places that might be misread: words in no word list, quotations and citations that do not fit the Tipiṭaka text, impossible letters. An AI model then looked at the scan at each place. Only what the scan shows was changed (157 misreadings). Mistakes of the print are kept and listed in `notes/07.csv`.
2. **Entries.** A program divides the corrected text into entries, meanings, examples and citations. Places where it went wrong were set by hand. After each run it compares all letters of the entries with the page text.
3. **Translation.** An AI model translated the Burmese parts by the rules in `docs/translation.md`. A second AI model read all long entries, the short ones with a doubt or warning, and 7% of the other short ones. Programs check brackets, numbers, terms taken over from the book, and that nothing is missing.

No person has reviewed the corrections, the entries or the translation.

## Planned next

The same three steps for the other volumes.
