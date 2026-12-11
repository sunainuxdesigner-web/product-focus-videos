#!/usr/bin/env bash
# Product Focus Videos: one-command installer for Claude Code, Codex and other Agent Skills tools.
#
#   From a clone:   ./install.sh
#   One line:       curl -fsSL https://raw.githubusercontent.com/sunainuxdesigner-web/product-focus-videos/main/install.sh | bash
#
# Options:
#   --claude            install for Claude Code only   (~/.claude/skills)
#   --codex             install for Codex only         (~/.codex/skills)
#   --agents            install for Agent Skills tools (~/.agents/skills)
#   --project [DIR]     install into one project instead (DIR/.claude/skills and DIR/.agents/skills; DIR defaults to .)
#   --start TOOL        after installing, start TOOL (claude | codex | none). Default: ask.
#   --yes               don't ask anything (implies --start none unless --start is given)
#   --uninstall         remove the skills from every place this script installs to
#   -h, --help          show this help
set -euo pipefail

REPO_URL="${PFV_REPO_URL:-https://github.com/sunainuxdesigner-web/product-focus-videos.git}"
SKILLS=(product-focus-videos product-focus-reel product-focus-linkedin-x product-focus-pitch product-focus-product-video product-focus-founder-edit product-focus-strategy product-focus-cast product-focus-avatar product-focus-ugc)

say()  { printf '%s\n' "$*"; }
ok()   { printf '  \033[32m✓\033[0m %s\n' "$*"; }
warn() { printf '  \033[33m!\033[0m %s\n' "$*"; }
die()  { printf '\033[31mError:\033[0m %s\n' "$*" >&2; exit 1; }

WANT_CLAUDE=0 WANT_CODEX=0 WANT_AGENTS=0 PROJECT="" START="ask" YES=0 UNINSTALL=0 EXPLICIT=0
while [ $# -gt 0 ]; do
  case "$1" in
    --claude) WANT_CLAUDE=1; EXPLICIT=1 ;;
    --codex)  WANT_CODEX=1;  EXPLICIT=1 ;;
    --agents) WANT_AGENTS=1; EXPLICIT=1 ;;
    --project) EXPLICIT=1; if [ $# -gt 1 ] && [ "${2#-}" = "$2" ]; then PROJECT="$2"; shift; else PROJECT="."; fi ;;
    --start) [ $# -gt 1 ] || die "--start needs claude, codex or none"; START="$2"; shift ;;
    --yes|-y) YES=1 ;;
    --uninstall) UNINSTALL=1 ;;
    -h|--help) sed -n '2,17p' "$0" 2>/dev/null | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) die "unknown option: $1 (try --help)" ;;
  esac
  shift
done
[ $YES = 1 ] && [ "$START" = ask ] && START=none

# Where the skills come from: this checkout, or a fresh clone when piped from curl.
SRC=""
if [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "${BASH_SOURCE[0]}" ]; then
  HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  [ -d "$HERE/skills/product-focus-videos" ] && SRC="$HERE/skills"
fi
TMP=""
cleanup() { [ -n "$TMP" ] && rm -rf "$TMP"; }
trap cleanup EXIT
if [ -z "$SRC" ] && [ $UNINSTALL = 0 ]; then
  command -v git >/dev/null || die "git is needed to download the skills"
  TMP="$(mktemp -d)"
  say "Downloading Product Focus Videos from $REPO_URL ..."
  # Fetch only skills/ (smaller and faster). Falls back to a plain shallow clone on old git.
  if git clone --depth 1 --filter=blob:none --sparse --quiet "$REPO_URL" "$TMP/pfv" 2>/dev/null \
     && git -C "$TMP/pfv" sparse-checkout set skills >/dev/null 2>&1; then :
  else
    rm -rf "$TMP/pfv"
    git clone --depth 1 --quiet "$REPO_URL" "$TMP/pfv" || die "couldn't clone $REPO_URL (check your connection, or clone it yourself and run ./install.sh)"
  fi
  SRC="$TMP/pfv/skills"
fi

# Pick the targets.
TARGETS=()
if [ -n "$PROJECT" ]; then
  P="$(cd "$PROJECT" 2>/dev/null && pwd)" || die "no such folder: $PROJECT"
  TARGETS+=("$P/.claude/skills|Claude Code (project)" "$P/.agents/skills|Codex and Agent Skills tools (project)")
fi
if [ $EXPLICIT = 0 ]; then
  # Auto: every tool found on this machine. Claude Code is the fallback if nothing is found.
  { [ -d "$HOME/.claude" ] || command -v claude >/dev/null; } && WANT_CLAUDE=1
  { [ -d "$HOME/.codex" ] || command -v codex >/dev/null; } && WANT_CODEX=1
  [ -d "$HOME/.agents" ] && WANT_AGENTS=1
  [ $WANT_CLAUDE$WANT_CODEX$WANT_AGENTS = 000 ] && WANT_CLAUDE=1
fi
[ $WANT_CLAUDE = 1 ] && TARGETS+=("$HOME/.claude/skills|Claude Code")
[ $WANT_CODEX = 1 ]  && TARGETS+=("${CODEX_HOME:-$HOME/.codex}/skills|Codex")
[ $WANT_AGENTS = 1 ] && TARGETS+=("$HOME/.agents/skills|Agent Skills tools")

if [ $UNINSTALL = 1 ]; then
  say "Removing Product Focus Videos ..."
  for T in "${TARGETS[@]}"; do
    DIR="${T%%|*}"
    for S in "${SKILLS[@]}"; do [ -e "$DIR/$S" ] && rm -rf "${DIR:?}/$S" && ok "removed $DIR/$S"; done
  done
  say "Done."; exit 0
fi

for S in "${SKILLS[@]}"; do [ -f "$SRC/$S/SKILL.md" ] || die "missing skill in the download: $S"; done

say ""
say "Installing Product Focus Videos (${#SKILLS[@]} skills) ..."
STAMP="$(date +%Y%m%d-%H%M%S)"
for T in "${TARGETS[@]}"; do
  DIR="${T%%|*}"; NAME="${T#*|}"
  mkdir -p "$DIR"
  for S in "${SKILLS[@]}"; do
    if [ -e "$DIR/$S" ] || [ -L "$DIR/$S" ]; then
      if [ -f "$DIR/$S/.product-focus-videos" ]; then rm -rf "${DIR:?}/$S"   # our own older copy: replace it
      else mv "$DIR/$S" "$DIR/$S.backup-$STAMP"; warn "kept your existing $S as $S.backup-$STAMP"; fi
    fi
    cp -R "$SRC/$S" "$DIR/$S"
    printf 'installed %s\n' "$STAMP" > "$DIR/$S/.product-focus-videos"
    chmod +x "$DIR/$S"/references/shared/tools/*.sh 2>/dev/null || true
  done
  ok "$NAME  →  $DIR"
done

say ""
say "Checking the video tools (nothing is installed without you) ..."
MISSING=()
need() { if command -v "$1" >/dev/null; then ok "$1"; else warn "$1 not found: $2"; MISSING+=("$1"); fi; }
need ffmpeg  "brew install ffmpeg  |  sudo apt install ffmpeg"
need node    "https://nodejs.org (v18+)"
need python3 "https://www.python.org"
if command -v ffmpeg >/dev/null; then FILTERS="$(ffmpeg -hide_banner -filters 2>/dev/null || true)"; case "$FILTERS" in *loudnorm*) ;; *) warn "your ffmpeg has no loudnorm filter; install a full build" ;; esac; fi
if command -v python3 >/dev/null && ! python3 -c "import numpy, scipy, soundfile" 2>/dev/null; then warn "Python packages for music, checks and the avatar tools: pip install numpy scipy soundfile"; fi
command -v rhubarb >/dev/null || warn "Rhubarb Lip Sync (only for talking avatars): https://github.com/DanielSWolf/rhubarb-lip-sync/releases (put rhubarb on your PATH)"
if command -v node >/dev/null && ! (cd "$HOME" && node -e "require.resolve('playwright')" 2>/dev/null) && ! command -v playwright >/dev/null; then warn "Playwright (renders the frames): npm i -g playwright && npx playwright install chromium"; fi

say ""
say "✅ Everything is done. Product Focus Videos is installed."
say ""
say "   Skills: ${SKILLS[*]}"
say "   Start with: product-focus-videos (it picks the right format for you)"
[ ${#MISSING[@]} -gt 0 ] && say "   Before rendering, install: ${MISSING[*]}"
say ""

KICKOFF='Use the product-focus-videos skill. Get ready to make videos for the product in this folder: read the skill and all its references (rules, workflow, cast, craft, pipeline, sound, voices, skill map, templates), build the brand brain from this repo and its live site, load video-brain/CAST.md and video-brain/STYLE-LOCK.md if they exist, find where the real product can be captured, and check the tools and voice options. Then ask me the kickoff questions you cannot answer yourself in one message with a suggested answer for each (including whether I have characters or want you to create one, which voice, how much you should do on your own, and my credit budget), reply "done", and ask which video to make first: an Instagram reel, a product video, an investor video, a LinkedIn/X founder video, a founder edit, a new character, your own cartoon avatar from a photo, or a UGC video. Always ask me a few questions before making anything.'

if [ "$START" = ask ]; then
  if [ -r /dev/tty ] && { command -v claude >/dev/null || command -v codex >/dev/null; }; then
    DEF=claude; command -v claude >/dev/null || DEF=codex
    printf 'Start making videos now in %s with %s? [Y/n/codex/claude] ' "$PWD" "$DEF"
    read -r ANS </dev/tty || ANS=n
    case "${ANS:-y}" in y|Y|yes) START=$DEF ;; codex|claude) START=$ANS ;; *) START=none ;; esac
  else START=none; fi
fi
case "$START" in
  claude) command -v claude >/dev/null || die "claude isn't installed"; say "Starting Claude Code ..."; exec claude "$KICKOFF" ;;
  codex)  command -v codex  >/dev/null || die "codex isn't installed";  say "Starting Codex ...";       exec codex "$KICKOFF" ;;
  none)   say "To start: open Claude Code or Codex in your product's folder and say:"
          say ""; say "   $KICKOFF"; say "" ;;
  *) die "--start must be claude, codex or none" ;;
esac
