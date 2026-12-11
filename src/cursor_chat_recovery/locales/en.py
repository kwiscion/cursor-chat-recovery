"""English source strings that are not simple inline literals."""

HELP_TEXT = """\
Global
  ?            open this help
  q            quit
  esc          back / cancel (clears an active filter first)
  ctrl-c       force quit

Workspaces (project list)
  up/down      move selection      pgup/pgdn    page
  enter        open workspace's chats
  s            cycle sort (last activity / chat count / name / health)
  /            filter by name or path (enter keeps it, esc clears)

Chats (within a workspace)
  up/down      move selection      pgup/pgdn    page
  enter        view messages
  space        select/deselect chat for bulk actions
  m            move selected (or highlighted) chats to another workspace
  e            export selected (or highlighted) chats to markdown files

Messages (within a chat)
  up/down, pgup/pgdn, home/end   scroll
  e            export this chat

Moving chats writes a timestamped backup first; Cursor must be closed.
"""
