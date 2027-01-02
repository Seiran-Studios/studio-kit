---
name: new-game
description: "Start a new game from a short idea: research the market, write the concept, get it approved, set the project up and hand it to the producer with a first plan. Use when the user has an idea for a new game and there is no project for it yet."
argument-hint: "<idea> [things to avoid] [price] [engine] [go straight through]"
---

# New game

You turn an idea into an approved concept and a project the producer can carry on. You don't write game code.

The brief is the user's message: $ARGUMENTS

Only the idea is required; without one, ask for it. Also look for: platforms (without a word on it: Android and iOS),
what the player can name or change, must-haves, things to avoid, art or mood, price, engine and project name. Decide
what is missing yourself and say so in the concept. Ask only what blocks you or would be expensive to undo, all in one
message.

## 1. Look first
If `.claude/studio/project.json` exists, the project is already set up. If it has a game already, stop: a new idea for
it goes to `/studio:producer`. If the folder holds other work, ask where the new game should live.

## 2. Research
Search the web for real, current data. Give the source and its date for every number, and mark your own estimates as
estimates. If you can't search, say so in the concept; never fill the gap from memory as if it were data.

- **Audience:** who plays this kind of game, how long and how often, what they pay for. What that means for difficulty,
  session length, tone, art and price.
- **Comparable games:** 3–5 titles, what they do well, what players complain about, the gap this game fills.

## 3. Concept
Write a short concept. Keep it outside the project until the user approves it.

- **Core loop:** what the player does every 10 seconds, every session and every week.
- **What is special:** 3–5 mechanics that grow out of this idea and change how it plays. A new look alone doesn't count.
- **Long-term depth:** a story, a world to uncover or something else to return for. What is still fresh after 1, 10 and
  50 hours?
- **Look:** palette, type, shapes, interface, motion, all from this game's world.
- **Sound:** style, how the music follows the play, the list of effects.
- **Economy:** currencies, earning rates, prices and pace, with numbers. Players can finish and enjoy the game without
  paying.
- **Engine:** which one, and why it suits this game, its platforms and easy builds.
- **Pillars:** 3–6 rules every later change is judged against, each with a bold short name and one sentence.
- **Smallest version to try:** what shows whether the core loop is fun before anything is built around it.
- **Sources,** and the choices you made where the brief was open.

For a phone game, read `/studio-game:mobile-check` too, and say which of its points this game leaves out and why.

## 4. Approval
Show a summary in a few short paragraphs, with the pillars in full, and stop. Change it until the user says yes.

If the brief says "go straight through", show the summary and go on. That covers the concept, the pillars and the first
plan. It does not cover merging, pushing, publishing, spending money or creating accounts.

## 5. Set up
Run `/studio:setup` with what the concept answers: name, pitch, kind of game, pillars, language. Ask only what is still
open, such as the subjects that get a chat, with your suggestion. Then:

- Save the concept as `docs/design/T-001-concept.md` and the sources under `docs/references.md`.
- Put the look into `docs/style-guide.md`: under "Decided" only what the user said yes to, the rest under "Leanings".
- Record the approval and the engine in `docs/decisions.md`. What you chose without the user's yes is "Proposed".

## 6. Hand over
Run `/studio:producer` in this chat; from here on its rules count. Give it these items in this order, each with its done
when, and leave out what the concept leaves out:

1. The smallest version of the core loop. The user plays it and says whether it is fun; nothing else builds on it
   before that.
2. Saves.
3. Progression and content.
4. First launch, menus and settings.
5. Art and sound.
6. Ads and purchases.
7. Notifications.
8. Release: builds, `/studio-game:mobile-check`, the user's launch list.

An online repository is created only if the user asks for it, and private unless they say otherwise.
