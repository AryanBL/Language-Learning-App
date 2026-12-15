# Generate a module

Fill each passage and question slot exactly once. Use its specified genre, topic, purpose, band, family and competency. Write two independent original passages in the target language and keep within each blueprint word range. Submit paragraph text in reading order with short letter-based references unique within the passage. Group heading questions by a shared bank within their passage.

Select answers from the same question's options, or from the named heading group. Extractive keys use an array of normalized exact extracts with the permitted normalization policy. Reference items supply an exact expression and referent excerpt in named paragraphs. The selected option text must equal the referent excerpt. Add separate excerpts for synthesis when needed.

Each slot fixes its `family`; emit exactly that family and never substitute another. `MULTIPLE_CHOICE` always carries exactly four `options` with references `a`–`d` and an `answer` that is one of those references, while `TRUE_FALSE_NOT_GIVEN` always carries `judgment` with `TRUE`, `FALSE` or `NOT_GIVEN` and never carries `options` or `answer`. A `MULTIPLE_CHOICE` item with an empty `options` array or with a `TRUE`/`FALSE`/`NOT_GIVEN` answer is rejected before any educational check runs.

Use text evidence for support or contradiction. Each excerpt must occur exactly once in its named paragraph. Use a longer exact excerpt if necessary. Only NOT_GIVEN uses absence evidence, with all paragraph references in order and separate absence explanations. Use nearby exact excerpts where relevant. Apply the blueprint's coverage, independence and separated-span requirements. Solve every item before returning one draft.
