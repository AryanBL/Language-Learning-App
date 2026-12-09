# Homepage and reading assessment

| View | Earlier interface | Redesigned interface |
| --- | --- | --- |
| Homepage | [Desktop](../sprint01-final/assets/landing-desktop.png) | [Desktop](landing-desktop.png) · [Mobile](landing-mobile.png) · [Persian mobile, dark](landing-persian-dark.png) |
| French reading with Persian instructions | [Earlier reading screen](../sprint01-final/assets/reading-rtl.png) | [390px, light](reading-rtl.png) · [390px, dark with a selected answer](reading-fa-fr-mobile-dark.png) |
| Public French reading sample | | [Persian feedback, dark](sample-fr-fa-dark.png) |

The homepage sample runs locally. Selecting an answer gives immediate feedback, and changing the exercise language clears the sample answer. The authenticated reading screen uses the existing assessment service. Its Persian instructions and controls follow RTL reading order. French and English passages, prompts and answers retain their own LTR direction.

## Verification

The browser runner starts the production frontend and a fixture-backed API using a disposable PostgreSQL schema. The captured learner records and speech are test fixtures.

- The homepage and authenticated French reading screen fit 360, 390, 768, 1024 and 1440px viewports.
- At 390px, Chromium verified the Persian document direction and the French language and LTR direction of the passage, question and answers. The test selected and submitted a French answer and reopened saved work after refresh.
- The journeys exercised English and French diagnostics, listening playback, retry, placement, roadmap generation, practice and sign-in restoration.
- Automated axe checks covered the desktop homepage, dark Persian sample, mobile onboarding, dark French reading with Persian controls, and Persian mobile listening.
- The profile tests covered English/English, English/French, French/English and French/French learning/support pairs.
- Local font coverage checks included French accented letters, ligatures and guillemets, plus Persian letters and digits.

See the [design system](../../DESIGN.md) for typography, theme, component and motion rules. Browser verification used Chromium and the fixture provider.
