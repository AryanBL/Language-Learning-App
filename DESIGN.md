---
name: Lingo Current
description: A bilingual study workspace organized around assessment evidence and the next practice task.
colors:
  primary: "#146454"
  ink: "#162e28"
  paper: "#f8f9f4"
  report: "#123d34"
  highlight: "#dcf49a"
typography:
  body:
    fontFamily: "Geist, Vazirmatn, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.65
rounded:
  control: "6px"
  panel: "12px"
spacing:
  small: "8px"
  medium: "16px"
  large: "32px"
---

## Overview

The public page opens with an interactive sample assessment report. Inside the workspace, each activity reads like a page in the same study notebook. A learner can identify the task, evidence and next action in reading order. Keep sample content confined to the public preview.

## Colors

Paper, charcoal-green text and white writing surfaces support long reading sessions. Spruce identifies actions. A deep forest report surface holds a citron band marker. In dark mode, charcoal surfaces, pale ink and mint actions preserve the same hierarchy. Error and success notices pair semantic colors with icons and text. The theme starts with the device preference and remembers an explicit choice on this device. The palette and theme mappings live in frontend/app/tokens.css.

## Typography

Use local variable Geist for English and French, tabular numerals for measurements and Vazirmatn for Persian. Check French diacritics, ligatures, guillemets and punctuation with « Écoutez le cœur de cette phrase. » Check Persian joining, half-spaces and digits with «تمرین‌های امروز، ۱۲۳». Latin display headings use a tight line height and slightly closed tracking. Persian uses normal tracking, taller headings and 1.85 body leading. English and French exercises explicitly carry their language and LTR direction inside the Persian RTL interface. Both languages can be selected independently for learning and feedback, including identical pairs. Set long passages in a moderate reading measure.

## Layout

Use an 8px spacing rhythm, with 4px for close labels. The frame tops out at 76rem. The public introduction and report sit side by side at wide widths and stack in reading order below 52rem. The workspace rail becomes compact navigation below 57rem. Below 39rem, forms and diagnostic steps flow in one column. Dividers group related information. Give a new section more space above its heading than below it.

## Elevation & Depth

Use surface contrast and thin rules for separation. Reserve elevation for dialogs. Keep the report chart on one uninterrupted dark surface.

## Shapes

Controls use a 6px radius. Reports and work panels use a 12px radius. A thin rectangular highlight, checkmark or native checked input identifies the current choice. Use simple Lucide line icons for actions, skills and navigation. Mirror navigation arrows in Persian. Keep brand marks and playback controls in their native direction.

## Components

Primary buttons advance a task. Secondary controls revisit, cancel or change a choice. Give controls a 44px target and a visible focus ring. Busy operations keep their accessible status and disable duplicate submission. Sample skill selectors expose their selection to assistive technology. Real result panels show provisional evidence, including missing estimates. The roadmap timeline represents planned work and completed activities.

Use short reversible transitions for selection and press feedback. New questions and results enter with a small translation and opacity change over 220ms. Avoid movement during typing. Reduced motion removes displacement, entrance animations and loading pulses. Native selects retain platform keyboard and touch behavior.

## Do's and Don'ts

Label demonstration data at its point of use. Keep the reading, writing and listening tasks central. Display speaking as unassessed. A diagnostic estimate and a saved practice activity have distinct labels and neither grants a completed CEFR level.
