# English translation: rules and signs

`en/BOOK.jsonl` holds the English of the Burmese parts of `entries/BOOK.jsonl`.

**Everything in it is an AI draft. No person has reviewed it.** Check the Burmese, or the scan, before you rely on it.

It translates what this dictionary says. It is not a new Pāḷi-English dictionary: where the compilers explain a word in an unusual way, the English says the same.

## The file

One line for each entry:

```json
{"id": "07-101-05",
 "en": {"0.1": "a fierce, cruel, harsh woman.", "3.1": "see {xref:စဏ္ဍ} (1a)."},
 "state": "draft",
 "made_by": "AI, not reviewed by a person",
 "notes": [{"part": "0.1", "kind": "unsure", "text": "…"}],
 "source": "a1b2c3d4e5"}
```

| Field | Contents |
|---|---|
| `id` | the entry in `entries/BOOK.jsonl` |
| `en` | English by position. `e0`, `e1` … are the parts of `etymology`. `0.0`, `0.1`, `1.0` … are block and part of `body`. All count from 0 |
| `state` | `draft`: made by AI, not reviewed by a person |
| `notes` | remarks of the translator, see below |
| `source` | a check sum of the types and texts of all parts. If it no longer fits, the entry was corrected after it was translated |

Parts without Burmese (Pāḷi, Sanskrit, citations, numbers of meanings, signs) are not in `en`. They stay as they are and are taken from `entries/`.

| Note `kind` | Meaning |
|---|---|
| `unsure` | the meaning is not certain. The doubtful word in the English has `[?]` after it |
| `print` | the scan was looked at: the book prints a likely mistake here. The English follows the likely meaning. The note can also stand at a part without Burmese, such as a citation |
| `moved` | the part is empty in English, because its words stand in another part. The text of the note is the position of that part |
| `remark` | anything else a reader should know |

## Signs

| In the book | In English |
|---|---|
| `။` ends a statement | full stop |
| `၊` between meanings | semicolon: the next words give the same meaning in another way |
| `,` between words | the book uses it for a list, or for several separate meanings that share the rest of the phrase. In English a comma with "and" or "or". Where that could be misread, the shared words are repeated: စက္ခုဝိညာဉ်, သောတဝိညာဉ်ဖြင့် သိအပ်သော "to be known by eye-consciousness, to be known by ear-consciousness" |
| `-` between words (the book calls it "dakto") | the words are alternatives in the same place of the phrase. In English a slash: ပြု-ဖြစ်စေ-အပ်သော "made / brought about". Only the alternatives are divided by slashes, so that the phrase can be read with each of them |
| `-` after a number: ၄-ပါး | not an alternative. "four …" or "4 …"; the Burmese counting word is left out |
| `-` before a reference word: စက္က-ကြည့် | left out |
| `( )` round an explanation | the same brackets. They are parts of their own, so the English of the part before, inside and after makes one phrase |
| `(၁) (၂)`, `(က) (ခ)` numbers of meanings | not changed in the data. In references inside the English: 1, 2 and a, b, c, d, e, f, g … for က ခ ဂ ဃ င စ ဆ … So စဏ္ဍ(၁-က) is "{xref:စဏ္ဍ} (1a)" |
| `⟨၁⟩` number of a word of the same spelling | ⟨1⟩ |
| `“ ” ‘ ’` | the same quotation marks |
| `=` | = |
| `?` in square brackets | the compilers' own sign of doubt about the origin of a word. Kept |
| `....` | words left out by the compilers. Kept |
| `။ပ။` | "… pe …" of the texts. Kept inside Pāḷi |
| `▢` | a letter that cannot be read. Kept as ▢ or marked `unsure` |
| `{pi:…}` | **only in the English**: Pāḷi taken over letter by letter from the book, in Myanmar script |
| `{sa:…}` | **only in the English**: Sanskrit, in the same way |
| `{cite:…}` | **only in the English**: a citation, or the sign of a book, in the same way |
| `{xref:…}` | **only in the English**: a word of this dictionary that the reader is sent to |
| `{my:…}` | **only in `notes`**: a Burmese word that the note speaks about |
| `[?]` | **only in the English**: the translation of the word before it is not certain |
| `[ ]` with words | **only in the English**: a word added so that the sentence can be understood |

The pieces in `{ }` are fixed: a program puts them into Roman or another script (`tools/roman.py`), and a translation into a further language takes them over without change. A citation is matched with `abbreviations.csv`.

Before "variant reading" (မူကွဲ) the book names printed editions by a sign: သီ Sri Lankan, သျာ Thai, ကံ Cambodian, ဣ English (Pali Text Society), က "some". These signs follow the usage of the Sixth Council edition; we did not find them explained in the dictionary's own tables. သီ၊ဋီ is something else: the subcommentary on the Sīlakkhandhavagga.

Round and square brackets `( )` `[ ]` pair in the English exactly as in the source, in each part, each block and the whole entry. Where the book itself never closes a bracket, the program adds a `print` note.

Grammar signs are not changed in the data. They mean: ပု m., န n., ထီ f., တိ adj. (all three genders), ကြိ v., ကမ္မ၊ကြိ v. passive, ကာ၊ကြိ v. causative, ကြိ၊ဝိ adverb or absolutive, ဗျ indeclinable.

"See the word below" and "see the word above" are made by a program from အောက်ပုဒ်ကြည့် and အထက်ပုဒ်ကြည့်, and so are all plain references to other words.

## Rules for translating

**What stays**
1. Pāḷi and Sanskrit inside a Burmese part (quoted words, sentences, letters of a grammar note) stays in Myanmar script inside `{pi: }` or `{sa: }`, copied exactly, at its place in the sentence: `the word {pi:စက္က}`. A word that the reader is told to look up is `{xref: }`. Do not translate Pāḷi that the book leaves untranslated.
2. Citations inside a Burmese part (`ဇာတ်၊ဋီ၊သစ်။`, `ဝိ၊ဓာန်၊သျ`, `၊၇၁`, `-၃၄၆`) stay inside `{cite: }`.
3. If a part marked `>` is nothing but Pāḷi or a citation, give all of it inside the right `{ }`.
4. Pāḷi words that Burmese has made its own (စိတ်, သမာဓိ, ဈာန်, စက္ခုပသာဒ, သုတ်) are Burmese text: translate them, as in the glossary. If such a word is quoted as a term, often in ‘ ’, write it in roman letters with the Pāḷi spelling: ‘ပစ္စုပဋ္ဌာန်’ is ‘paccupaṭṭhāna’, not `{pi:ပစ္စုပဋ္ဌာန်}`, because the Burmese ending is not Pāḷi.
5. Names of persons, places and texts are written in roman letters with the Pāḷi spelling: "the elder Cakkhupāla", "the city of Campā", "Suttanipāta".

**How to translate**
6. Give every gloss. The book often gives three or four near-synonyms. Give a different English word for each as far as English has them. If two would be the same word, choose the nearest second word; do not drop one.
7. Keep the order of the glosses and of the senses.
8. The word class of the headword decides the form: verb "gives up" (third person, without "he"); plural "(they) give up"; optative "would give up"; absolutive "having given up"; infinitive "to give up"; adjective "that gives up …"; noun "giving up".
9. "…သော၊သူ" is an adjective and a person: "having a mind; one who has a mind".
10. "အပ်သော" follows the Pāḷi form in the headword or, if that does not show it, in the example: "known" for -ta, -na and passive verbs; "to be known" only for -tabba, -anīya, -ya.
11. Use the English of `glossary.csv`. In long explanations a term in brackets, such as "(paṭisandhi)", is needed only the first time in an entry, also where short meanings are repeated under the examples. Inside a round bracket of the book use a comma: "(palatal, tāluja)". If the glossary word is wrong in one place, use a better one and say so in a `remark`.
12. Small letters at the start of a meaning, full stop at the end if the Burmese has ။. In explanations, normal sentences.
13. Numbers as in the source: digits, or words up to twelve.
14. A sentence can run over several parts with Pāḷi or citations between them. Translate each part so that the whole reads well in the given order. Only if that is impossible, put the words into the neighbouring part, leave this part empty and add a note `moved`.
15. Explanations are translated in full. No summary, nothing added.
16. Plain, exact English. No old-fashioned words.
17. If a phrase has two groups of alternatives, one after the other, slashes alone do not show where the first group ends. Put "and" or "or" words, or repeat a shared word, so that the groups can be told apart.
18. In long explanations ၊ is often only a comma or the end of a sentence. Use the English sign that fits.
19. After "that" or "which" it must be clear which word is meant. "Concentration that is liberated", not "concentration in the mind that is liberated".
20. A first or second person ending is given as "(we) would …", "you …". If the Burmese does not show the person, add a `remark`.
21. "-ကြည့်" after a citation: "see" before it, or "see there" after it. "ဥပမာအားဖြင့်" before a comparison: "to give a simile"; before an instance: "for example".
22. "၄-ပါးသော X၊ X ၄-ပါး" gives the same meaning in two orders: "four X; a set of four X".

**What is unclear**
23. If the Burmese can mean two things, look at the Pāḷi quotation of the same sense and at the etymology. If it is still open: `[?]` after the word and a note `unsure` that gives the other meaning. Never guess silently.
24. Do not take a meaning from other dictionaries or from memory if the Burmese says something else. If the Burmese seems wrong as Pāḷi, translate the Burmese and add a `remark`.
25. If the Burmese looks misread or misprinted, translate what was very probably meant and report the place.

## Reports of errors

A translator reports a place and does not change the source. Someone else then looks at the scan:

- our text differs from the scan: a row in `corrections/BOOK.csv`, the entries are made again, and the part is translated again
- the book prints it that way: the text is kept, and a `print` note is put into the English file
- not clear: a row in `doubts/BOOK.csv`
