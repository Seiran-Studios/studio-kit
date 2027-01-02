---
name: mobile-check
description: "Check a phone game against what players and the app stores expect: first launch, saves, screens, ads and purchases, privacy, performance, builds and the launch list. Use when planning a phone game's items, before a test build goes to others, or before a release on Google Play or the App Store."
argument-hint: "[plan | release]"
---

# Mobile check

Two uses. **Plan:** go through the list with the concept or the roadmap and name what is missing. **Release:** check one
exact build, with evidence for every point. You change nothing in the game.

## Start by reading
`CLAUDE.md` (pillars and role notes), `docs/decisions.md`, `docs/roadmap.md` and the concept in `docs/design/`, if there
is one. What the user decided beats this list: a game without ads has no ad points. A point that doesn't fit this game
is "left out" with the reason, not a fault.

## The list

**First launch**
- A short intro that can be skipped.
- A tutorial of about a minute that teaches by playing. It can be skipped, and replayed from the settings.
- A first win within a few minutes that feels earned.

**Play**
- The core loop is fun without rewards and upgrades. Only the user can answer this.
- Places differ in look, music, dangers and rules, not only in colour.
- Difficulty rises smoothly and adds new decisions.
- There is a near, a middle and a far goal, and the next one is always visible.

**Coming back**
- Achievements for different ways to play, some of them hidden.
- Daily rewards and tasks; a missed day takes nothing away.
- Notifications are optional, asked for at a sensible moment and not at first launch, and can be turned off in the
  settings.

**Saves**
- New, load and save, with several slots. Each shows its name, progress and when it was last played.
- The game saves by itself and survives being closed at any moment, a broken save, and a save from an older version.

**Screens**
- Main menu, pause, achievements, goals, save slots and shop, as far as the game has them.
- Settings: music, effects, vibration, notifications, accessibility, restore purchases. Texts are ready for
  translation.

**Ads and purchases**
- A banner never covers controls or play. Full-screen ads come only at natural breaks and have an upper limit.
- Ads for a reward are the player's choice and give something useful.
- Removing ads is one small purchase. It removes banners and full-screen ads; the optional rewards stay.
- The game can be finished and enjoyed without paying. Prices are clear: no false countdowns, no misleading buttons.
- Development uses the official test ad ids and sandbox purchases. Real ids stand in one settings file; passwords and
  signing keys are never in git.
- Purchases survive a reinstall and a lost connection.

**Privacy and store rules**
- Look up the current rules of each store and of the ad network; they change. Give the link and the date.
- Consent for ads and tracking, privacy policy, the stores' data forms, age rating. Stricter if children may play.

**Look and sound**
- It looks like one artist made it. Name what looks generic: stock fonts, emoji as icons, purple-blue gradients,
  everything evenly rounded.
- Music can be heard for an hour, and sounds that repeat often vary. The game works muted.
- Every font, picture and sound is licensed for commercial use and listed in `docs/references.md`.

**On the device**
- 60 frames per second on a mid-range Android phone. Say whether it is measured or estimated.
- Small and large screens, notches and safe areas.
- Everything but ads and purchases works offline.

**Under the hood**
- Balance, prices, levels and texts are in data files.
- Saves, economy, progression and purchases have automated tests.

**Release**
- An installable Android build from one documented command, or from CI if this computer can't build it.
- An iOS project with exact steps, and what needs a Mac or a paid developer account.
- The README says how to run and build, and where app name, icon, ad ids and product ids are set.

## How you check a release
Work as `/studio:qa` does: one exact commit, a worktree of your own, the build in use, a screenshot of every screen.
What you can't check here is "not tested" with the reason. Never touch real store or ad accounts.

## Report
```
Build: <commit, platform>   or   Plan: <concept or roadmap>
Ready: YES / YES WITH CONCERNS / NO   In one line: <why>
Missing or broken: <point: evidence, blocker or not>
Left out on purpose: <point: reason or decision>
For the user to judge: <...>
Not tested: <what and why>
Store rules looked up: <rule, link, date>
Launch list for the user: <accounts, signing keys, ad account, privacy policy, store page, prices, what else only they can do>
```
In a plan, leave out the lines that need a build. The producer turns what is missing into roadmap items.
