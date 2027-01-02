---
name: setup
description: "Set up a project to work the studio way: CLAUDE.md, roadmap, decision log, code rules and, for games, style guide, playtest log and Unity rules. Use when a project has the studio plugin but no .claude/studio/project.json, or when the user wants to start a new project with this pipeline."
argument-hint: "[project name]"
---

# Set up a project

Kit script: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/project.py"`. Run it from the project's root folder.

1. **Look first.** What is in the folder? Is it a git repository? Is there a `CLAUDE.md`, a `docs/` or a
   `.claude/studio/project.json` already? If the last one exists, use `/studio:update` instead; that also finishes
   a setup that was interrupted. If there is nothing but an idea for a new game, offer `/studio-game:new-game`; it
   comes back here with the answers. If it is not a git
   repository, ask whether to run `git init`: worktrees and the whole flow need it.
2. **Ask,** in the user's language, only what the folder and the chat don't answer:
   - the name, and one or two sentences on what it is and for whom;
   - the kind: a Unity game (`--profile unity`), another game (`--profile game`), or neither;
   - the pillars: 3–6 rules every change is judged against. Help the user find them: what must never get worse? What
     would make it a different product? Suggest a draft from their own words; they decide.
   - the language they want to talk in;
   - the subjects that get a chat of their own besides general design. Suggest two or three that fit (below); a small
     project needs none. Say that they won't have to follow these chats: the producer does.
3. **Show** the summary and the pillars. After their yes, write the pillars as a numbered markdown list, each with a
   bold short name and one sentence, into a temporary file outside the project and run:
   ```
   project.py init --name "<name>" --pitch "<pitch>" --pillars <file> --language <language> [--profile game|unity]
   ```
4. **Files marked `kept`** were already there and are untouched. Read `project.py diff <file>`, propose what to add to
   the project's own version, and after the user's yes add it by hand and run `project.py accept <file>`.
5. **Say it once:** the producer will commit the roadmap, decisions and design notes without asking, because role
   sessions only see what is committed. If the user doesn't want that, change that line under "Git" in `CLAUDE.md`.
6. **Games:** if skills starting with `/studio-game:` are not available, tell the user to install that plugin too:
   `claude plugin install studio-game@studio-kit --scope project`.
7. **Finish.** Fill in what is already known: the state line and role notes in `CLAUDE.md` (build and test commands).
   If there is code already, add its main folders to "Where things are" and make the rules match a layout that works;
   don't move the project's files. Make the table under "Chats" the subjects the user chose, with titles in their
   language; the producer opens the chats. Don't write decisions the user did not make. List the new files and ask
   before committing; stage them by name, with `.claude/settings.json` and `.claude/studio/`. The next step is
   `/studio:producer`.

## Subjects by kind of game

A starting point. Mix them, rename them, and leave out what this game does not have.

| Kind | Chats |
|---|---|
| action, platformer, roguelike | levels; characters and foes; abilities |
| puzzle | puzzles and their order; hints and progression |
| racing, sports | tracks or arenas; vehicles or teams; opponents |
| strategy, simulation, management | units and buildings; economy and balance; maps and goals |
| story, role-playing | story and characters; places; choices and growth |
| cards, idle, casual | cards or collectables; economy and progression; events |
| several players | matches and modes; balance; what players do together |

"Works by" in the table: `/studio-game:level-designer` for levels, puzzles, tracks, maps and places,
`/studio-game:game-designer` for the rest. Without a game: one or two that fit, such as "Look and wording", by
`/studio:design-review`.
