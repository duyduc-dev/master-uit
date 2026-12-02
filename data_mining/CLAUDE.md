# Project memory

Memory for this project lives in `.claude/memory/` inside this folder, not in `~/.claude/projects/`.

- When asked to remember something, or when you learn a lasting fact about this project, save it in `.claude/memory/`.
- One fact per file, with frontmatter: `name`, `description`, and `metadata.type` (`user`, `feedback`, `project` or `reference`).
- Add one line per file to `.claude/memory/MEMORY.md`. Update an existing file before creating a duplicate, and delete facts that turn out to be wrong.
- Write dates as absolute dates.
- Memory can go stale: check a named file or claim before relying on it.

@.claude/memory/MEMORY.md
