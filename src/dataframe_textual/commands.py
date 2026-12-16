"""Command registry for all available actions in the application.

Each command has:
- A unique ID (used as a stable reference for key bindings and dispatch).
- A human-readable description (shown in help and commands sheet).
- A ``cmd`` method name (the ``cmd_*`` method to call on the dispatch target).
- A scope where it is available.
- A category for grouping in help and commands sheets.

The ``cmd`` field is the method name (e.g. ``"cmd_close"``) that will be called
on the appropriate widget/app when dispatched via the key binding registry.
All dispatchable methods use the ``cmd_`` prefix so they are easily identifiable
and can be introspected for dynamic registration.

Commands support fluent binding registration:
    _reg("cmd-id", "description", Scope.APP, Category.VIEW).bind("q").bind("ctrl+c", leader="z")
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from enum import Enum

log = logging.getLogger(__name__)


class Scope(str, Enum):
    """Scopes where commands can be active."""

    APP = "App"
    MAIN_TABLE = "MainTable"
    FREQUENCY_SCREEN = "FrequencyScreen"
    ROW_DETAIL_SCREEN = "RowDetailScreen"
    META_COLUMN_SCREEN = "MetaColumnScreen"
    CELL_DETAIL_SCREEN = "CellDetailScreen"
    TABLE_SCREEN = "TableScreen"
    SHEET_SCREEN = "SheetScreen"
    PLOT_SCREEN = "PlotScreen"
    BAR_PLOT_SCREEN = "BarPlotScreen"
    HISTOGRAM_PLOT_SCREEN = "HistogramPlotScreen"
    CONFUSION_MATRIX_SCREEN = "ConfusionMatrixScreen"


class Category(str, Enum):
    """Categories for grouping commands in help and commands sheet."""

    FILE_TAB = "File & Tab Management"
    NAVIGATION = "Navigation"
    UNDO_REDO = "Undo/Redo/Reset"
    DISPLAY = "Display"
    EDITING = "Editing"
    SELECTION = "Row/Column Selection"
    FIND_REPLACE = "Find & Replace"
    FILTER_COLLECT = "Filter & Collect"
    SORTING = "Sorting"
    REORDER = "Reorder"
    TYPE_CASTING = "Type Casting"
    COPY = "Copy"
    ADVANCED = "Advanced Interfaces"
    VIEW_SETTINGS = "View & Settings"
    JOIN_TABLE = "Join Tables"
    PLOT = "Plot"


@dataclass(frozen=False, eq=False)
class Command:
    """A registered command in the application.

    Attributes:
        cmd: Unique command identifier using hyphens (e.g., ``"toggle-rid"``).
            The corresponding ``cmd_*`` method name is derived automatically.
        description: Human-readable description of what the command does.
        scope: Scope where this command is available.
        category: Category for grouping in help displays.
        emoji: Optional emoji icon for display in help text.
        bindings: List of (key, leader) tuples for this command. Built via .bind() calls.
    """

    cmd: str
    description: str
    scope: Scope
    category: Category
    emoji: str = ""
    bindings: list[tuple[str, str | None]] = field(default_factory=list, init=False, repr=False)

    def __eq__(self, other: object) -> bool:
        """Compare commands by command identifier and scope."""
        if not isinstance(other, Command):
            return NotImplemented
        return (self.cmd, self.scope) == (other.cmd, other.scope)

    def __hash__(self) -> int:
        """Hash commands by command identifier and scope."""
        return hash((self.cmd, self.scope))

    @property
    def method_name(self) -> str:
        """Derive the ``cmd_*`` method name from the command identifier.

        Returns:
            The Python method name (e.g., ``"cmd_toggle_rid"`` for ``"toggle-rid"``).
        """
        return f"cmd_{self.cmd.replace('-', '_')}"

    def bind(self, key: str, leader: str | None = None) -> Command:
        """Bind this command to a key combination for chainable registration.

        Args:
            key: The Textual key name (e.g., "q", "ctrl+g", "/").
            leader: Optional leader key prefix (e.g., "g" or "z"). None for no leader.

        Returns:
            This Command object for method chaining.

        Raises:
            KeyError: If the binding conflicts with an existing binding in the same scope.
        """
        for command in COMMANDS.values():
            if command is self or command.scope != self.scope:
                continue
            for bound_key, bound_leader in command.bindings:
                if bound_key == key and bound_leader == leader:
                    log.warning(
                        f"Key '{leader or ''}{key}' (scope={self.scope.value}) is already bound to '{command.cmd}'"
                    )

        self.bindings.append((key, leader))
        return self


# fmt: off
# ─── Global registry ─────────────────────────────────────────────────────────

COMMANDS: dict[str, Command] = {}


def _reg(cmd: str, description: str, scope: Scope, category: Category, emoji: str = "") -> Command:
    """Register a command and return it for chaining bindings.

    Args:
        cmd: Unique command ID (hyphen-separated).
        description: Human-readable description of the command.
        scope: Scope where this command is available.
        category: Category for grouping in help displays.
        emoji: Optional emoji for visual identification.

    Returns:
        The registered Command object, which supports .bind() for key binding registration.

    Example:
        _reg("show-bar", "Toggle bar", Scope.MAIN_TABLE, Category.DISPLAY, "📊").bind("m", leader="z")
    """
    command = Command(cmd=cmd, description=description, scope=scope, category=category, emoji=emoji)
    if cmd in COMMANDS:
        raise ValueError(f"Command '{cmd}' is already registered in scope '{scope}'.")
    COMMANDS[cmd] = command
    return command



# ═══════════════════════════════════════════════════════════════════════════════
# File & Tab Management (App scope)
# ═══════════════════════════════════════════════════════════════════════════════

_reg("close",                   "Quit tab (prompts to save unsaved changes) or view",  Scope.APP, Category.FILE_TAB, "✖️").bind("q")
_reg("close-all",               "Quit all tabs (prompts to save unsaved changes)",     Scope.APP, Category.FILE_TAB, "✖️").bind("q", leader="g")
_reg("force-quit",              "Force quit app (discards unsaved changes)",           Scope.APP, Category.FILE_TAB, "⚠️").bind("ctrl+q")
_reg("toggle-tab-bar",          "Toggle tab bar visibility",                           Scope.APP, Category.FILE_TAB, "👁️").bind("B", leader="g")
_reg("prev-tab",                "Previous Tab",                                        Scope.APP, Category.FILE_TAB, "⏮️").bind("B")
_reg("last-tab",                "Jump to last focused tab",                            Scope.APP, Category.FILE_TAB, "🔙").bind("B", leader="z")
_reg("next-tab",                "Next Tab",                                            Scope.APP, Category.FILE_TAB, "⏭️").bind("b")
_reg("move-tab-left",           "Move current tab left (wrap to last)",                Scope.APP, Category.FILE_TAB, "◀️").bind("b", leader="g")
_reg("move-tab-right",          "Move current tab right (wrap to first)",              Scope.APP, Category.FILE_TAB, "▶️").bind("b", leader="z")
_reg("save-current-tab",        "Save current tab (or current view) to file",          Scope.APP, Category.FILE_TAB, "💾").bind("ctrl+t")
_reg("save-all-tabs",           "Save all tabs to file",                               Scope.APP, Category.FILE_TAB, "💾").bind("ctrl+s")
_reg("save-tab-overwrite",      "Save current tab to file (overwrite without prompt)", Scope.APP, Category.FILE_TAB, "💾").bind("w")
_reg("save-all-tabs-overwrite", "Save all tabs to file (overwrite without prompt)",    Scope.APP, Category.FILE_TAB, "💾").bind("w", leader="g")
_reg("duplicate-tab",           "Duplicate current tab",                               Scope.APP, Category.FILE_TAB, "📋").bind("ctrl+d")
_reg("open-file",               "Open a file",                                         Scope.APP, Category.FILE_TAB, "📁").bind("ctrl+o")
_reg("new-tab",                 "Create new tab from Polars expression",               Scope.APP, Category.FILE_TAB, "📋").bind("ctrl+n")

# ═══════════════════════════════════════════════════════════════════════════════
# View & Settings (App scope)
# ═══════════════════════════════════════════════════════════════════════════════

_reg("show-sheets",           "Show all open sheets/tabs",          Scope.APP, Category.VIEW_SETTINGS, "📋").bind("S")
_reg("toggle-help-panel",     "Toggle help panel",                  Scope.APP, Category.VIEW_SETTINGS, "❓").bind("F1")
_reg("select-theme",          "Select theme",                       Scope.APP, Category.VIEW_SETTINGS, "🎨").bind("T", leader="g")
_reg("show-commands",         "Show all commands and key bindings", Scope.APP, Category.VIEW_SETTINGS, "⌨️").bind("Backspace", leader="z").bind("ctrl+h", leader="z")

# ═══════════════════════════════════════════════════════════════════════════════
# Navigation (MainTable scope)
# ═══════════════════════════════════════════════════════════════════════════════

_reg("cursor-left",   "Move cursor left",           Scope.MAIN_TABLE, Category.NAVIGATION, "🎯").bind("h")
_reg("cursor-down",   "Move cursor down",           Scope.MAIN_TABLE, Category.NAVIGATION, "🎯").bind("j").bind("down")
_reg("cursor-up",     "Move cursor up",             Scope.MAIN_TABLE, Category.NAVIGATION, "🎯").bind("k").bind("up")
_reg("cursor-right",  "Move cursor right",          Scope.MAIN_TABLE, Category.NAVIGATION, "🎯").bind("l")
_reg("go-top",        "Go to first row",            Scope.MAIN_TABLE, Category.NAVIGATION, "⬆️").bind("g", leader="g")
_reg("go-bottom",     "Go to last row",             Scope.MAIN_TABLE, Category.NAVIGATION, "⬇️").bind("G")
_reg("go-to-row",     "Go to row",                  Scope.MAIN_TABLE, Category.NAVIGATION, "🎯").bind("ctrl+g")
_reg("page-backward", "Page backward",              Scope.MAIN_TABLE, Category.NAVIGATION, "📜").bind("ctrl+b").bind("PageUp")
_reg("page-forward",  "Page forward",               Scope.MAIN_TABLE, Category.NAVIGATION, "📜").bind("ctrl+f").bind("PageDown")
_reg("scroll-home",   "Scroll to leftmost column",  Scope.MAIN_TABLE, Category.NAVIGATION, "⬅️").bind("h", leader="g").bind("Left", leader="g")
_reg("scroll-end",    "Scroll to rightmost column", Scope.MAIN_TABLE, Category.NAVIGATION, "➡️").bind("l", leader="g").bind("Right", leader="g")
_reg("scroll-top",    "Scroll to first row",        Scope.MAIN_TABLE, Category.NAVIGATION, "⬆️").bind("k", leader="g").bind("Up", leader="g")
_reg("scroll-bottom", "Scroll to last row",         Scope.MAIN_TABLE, Category.NAVIGATION, "⬇️").bind("j", leader="g").bind("Down", leader="g")

# ═══════════════════════════════════════════════════════════════════════════════
# Undo/Redo/Reset (MainTable scope)
# ═══════════════════════════════════════════════════════════════════════════════

_reg("undo",  "Undo last action",        Scope.MAIN_TABLE, Category.UNDO_REDO, "↩️").bind("U").bind("u")
_reg("redo",  "Redo last undone action", Scope.MAIN_TABLE, Category.UNDO_REDO, "🔄").bind("R")
_reg("reset", "Reset to initial state",  Scope.MAIN_TABLE, Category.UNDO_REDO, "🔁").bind("U", leader="g")

# ═══════════════════════════════════════════════════════════════════════════════
# Display (MainTable scope)
# ═══════════════════════════════════════════════════════════════════════════════

_reg("view-row-detail",           "Show row details (open member in directory/archive listings)",                          Scope.MAIN_TABLE, Category.DISPLAY, "📋").bind("Enter")
_reg("open-listing-member",       "Open directory/archive member as a new tab (no schema inference, utf8-lossy encoding)", Scope.MAIN_TABLE, Category.DISPLAY, "📋").bind("Enter", "z")
_reg("view-cell-detail",          "Show current cell details in modal",                                                    Scope.MAIN_TABLE, Category.DISPLAY, "🔍").bind("Tab")
_reg("show-frequency",            "Show frequency distribution for current/selected columns",                              Scope.MAIN_TABLE, Category.DISPLAY, "📊").bind("F")
_reg("show-histogram",            "Show histogram for current column",                                                     Scope.MAIN_TABLE, Category.DISPLAY, "📊").bind("=")
_reg("show-histogram-custom",     "Show histogram for current column with custom bins",                                    Scope.MAIN_TABLE, Category.DISPLAY, "📊").bind("=", leader="g")
_reg("show-statistics",           "Show statistics for current column",                                                    Scope.MAIN_TABLE, Category.DISPLAY, "📈").bind("I")
_reg("show-statistics-all",       "Show statistics for entire dataframe",                                                  Scope.MAIN_TABLE, Category.DISPLAY, "📊").bind("I", leader="g")
_reg("cycle-cursor-type",         "Cycle cursor type (cell → row → column)",                                               Scope.MAIN_TABLE, Category.DISPLAY, "🔀").bind("Shift+Tab")
_reg("show-bar",                  "Toggle inline bar chart display for current column",                                    Scope.MAIN_TABLE, Category.DISPLAY, "📶").bind("=", leader="z")
_reg("metadata-column",           "Show column metadata (ID, name, type)",                                                 Scope.MAIN_TABLE, Category.DISPLAY, "📋").bind("C")
_reg("hide-column",               "Hide selected columns or current column",                                               Scope.MAIN_TABLE, Category.DISPLAY, "👁️").bind("-")
_reg("hide-column-before",        "Hide current column and those before",                                                  Scope.MAIN_TABLE, Category.DISPLAY, "👁️").bind("-", leader="g")
_reg("hide-column-after",         "Hide current column and those after",                                                   Scope.MAIN_TABLE, Category.DISPLAY, "👁️").bind("-", leader="z")
_reg("show-hidden-columns",       "Show all hidden columns",                                                               Scope.MAIN_TABLE, Category.DISPLAY, "👀").bind("v", leader="g")
_reg("expand-column",             "Toggle column full width for current column",                                           Scope.MAIN_TABLE, Category.DISPLAY, "📏").bind("_")
_reg("expand-all-columns",        "Toggle column full width for all string/list columns",                                  Scope.MAIN_TABLE, Category.DISPLAY, "📏").bind("_", leader="g")
_reg("resize-column",             "Resize current column",                                                                 Scope.MAIN_TABLE, Category.DISPLAY, "📏").bind("_", leader="z")
_reg("toggle-freeze",             "Freeze rows and/or columns",                                                            Scope.MAIN_TABLE, Category.DISPLAY, "📌").bind("!", leader="z")
_reg("toggle-column-index",       "Toggle column index prefix",                                                            Scope.MAIN_TABLE, Category.DISPLAY, "🏷️").bind("$")
_reg("set-row-as-header",         "Mark current row as header",                                                            Scope.MAIN_TABLE, Category.DISPLAY, "🔖").bind("^", leader="g")
_reg("toggle-rid",                "Toggle internal row index (RID)",                                                       Scope.MAIN_TABLE, Category.DISPLAY, "🆔").bind("^", leader="z")
_reg("toggle-thousand-separator", "Toggle thousand separator for current column",                                          Scope.MAIN_TABLE, Category.DISPLAY, "🔢").bind(",", leader="z")
_reg("decrease-float-precision",  "Decrease float precision for current column",                                           Scope.MAIN_TABLE, Category.DISPLAY, "🔢").bind("<")
_reg("increase-float-precision",  "Increase float precision for current column",                                           Scope.MAIN_TABLE, Category.DISPLAY, "🔢").bind(">")

# ═══════════════════════════════════════════════════════════════════════════════
# Editing (MainTable scope)
# ═══════════════════════════════════════════════════════════════════════════════

_reg("edit-cell",            "Edit current cell",                                          Scope.MAIN_TABLE, Category.EDITING, "✏️").bind("e")
_reg("edit-column",          "Edit entire column with expression",                         Scope.MAIN_TABLE, Category.EDITING, "✏️").bind("E")
_reg("add-column",           "Add column with string template after current",              Scope.MAIN_TABLE, Category.EDITING, "➕").bind("a")
_reg("add-column-expr",      "Add column with name and optional expression",               Scope.MAIN_TABLE, Category.EDITING, "➕").bind("A")
_reg("add-index-column",     "Add an index column after current",                          Scope.MAIN_TABLE, Category.EDITING, "➕").bind("i")
_reg("add-column-hyperlink", "Add hyperlink from a URL template or clear an existing one", Scope.MAIN_TABLE, Category.EDITING, "🔗").bind("@", leader="z")
_reg("rename-column",        "Rename current column",                                      Scope.MAIN_TABLE, Category.EDITING, "✏️").bind("^")
_reg("delete-row",           "Delete current row",                                         Scope.MAIN_TABLE, Category.EDITING, "🗑️").bind("d")
_reg("delete-row-above",     "Delete row and those above",                                 Scope.MAIN_TABLE, Category.EDITING, "🗑️").bind("d", leader="g")
_reg("delete-row-below",     "Delete row and those below",                                 Scope.MAIN_TABLE, Category.EDITING, "🗑️").bind("d", leader="z")
_reg("clear-cell",           "Clear current cell (set to NULL)",                           Scope.MAIN_TABLE, Category.EDITING, "🧹").bind("Delete")
_reg("clear-column",         "Clear current column (set matching cells to NULL)",          Scope.MAIN_TABLE, Category.EDITING, "🧹").bind("Shift+Delete")
_reg("delete-column",        "Delete selected columns or current column",                  Scope.MAIN_TABLE, Category.EDITING, "🗑️").bind("*")
_reg("delete-column-before", "Delete column and those before current column",              Scope.MAIN_TABLE, Category.EDITING, "🗑️").bind("*", leader="g")
_reg("delete-column-after",  "Delete column and those after current column",               Scope.MAIN_TABLE, Category.EDITING, "🗑️").bind("*", leader="z")
_reg("duplicate-row",        "Duplicate current row",                                      Scope.MAIN_TABLE, Category.EDITING, "📋").bind("D")
_reg("duplicate-column",     "Duplicate current column",                                   Scope.MAIN_TABLE, Category.EDITING, "📋").bind("D", leader="z")
_reg("remove-duplicates",    "Remove duplicate rows (keep first occurrence)",              Scope.MAIN_TABLE, Category.EDITING, "🧹").bind("U", leader="z")
_reg("transpose",            "Transpose table (swap rows/columns)",                        Scope.MAIN_TABLE, Category.EDITING, "🔃").bind("T", leader="z")
_reg("expand-list-column",   "Expand current list column into indexed columns",            Scope.MAIN_TABLE, Category.EDITING, "🧩").bind("(")
_reg("contract-list-column", "Contract indexed sibling columns back into a list column",   Scope.MAIN_TABLE, Category.EDITING, "🧩").bind(")")
_reg("explode-column",       "Explode current list column into rows",                      Scope.MAIN_TABLE, Category.EDITING, "💥").bind("(", leader="z")
_reg("implode-column",       "Implode current column into a list column",                  Scope.MAIN_TABLE, Category.EDITING, "🧲").bind(")", leader="z")
_reg("split-column",         "Split current column into a new column by delimiter",        Scope.MAIN_TABLE, Category.EDITING, "✂️").bind(":")
_reg("join-columns",         "Join all selected columns into a new column",                Scope.MAIN_TABLE, Category.EDITING, "🔗").bind(":", leader="z")
_reg("glue-list-column",     "Glue list column values with separator",                     Scope.MAIN_TABLE, Category.EDITING, "🔗").bind(":", leader="g")
_reg("upper-case-column",    "Convert current or selected column(s) to uppercase",         Scope.MAIN_TABLE, Category.EDITING, "🔠").bind("ctrl+u")
_reg("lower-case-column",    "Convert current or selected column(s) to lowercase",         Scope.MAIN_TABLE, Category.EDITING, "🔡").bind("ctrl+l")
_reg("strip-whitespace",     "Strip leading and trailing whitespaces in current column",   Scope.MAIN_TABLE, Category.EDITING, "🧼").bind("Space", leader="z")
_reg("fill-null",            "Fill null values in current column",                         Scope.MAIN_TABLE, Category.EDITING, "🩹").bind("f", leader="z")
_reg("fill-null-all",        "Fill null values in all columns",                            Scope.MAIN_TABLE, Category.EDITING, "🩹").bind("f", leader="g")

# ═══════════════════════════════════════════════════════════════════════════════
# Row/Column Selection (MainTable scope)
# ═══════════════════════════════════════════════════════════════════════════════

_reg("select-rows",             "Select rows matching cursor value in current column",      Scope.MAIN_TABLE, Category.SELECTION, "✅").bind(",")
_reg("select-rows-all",         "Select rows matching cursor value in all columns",         Scope.MAIN_TABLE, Category.SELECTION, "✅").bind(",", leader="g")
_reg("select-rows-expr",        "Select rows where expression matches in current column",   Scope.MAIN_TABLE, Category.SELECTION, "✅").bind("|")
_reg("select-rows-expr-all",    "Select rows where expression matches in all columns",      Scope.MAIN_TABLE, Category.SELECTION, "✅").bind("|", leader="g")
_reg("unselect-rows-expr",      "Unselect rows where expression matches in current column", Scope.MAIN_TABLE, Category.SELECTION, "➖").bind("\\")
_reg("unselect-rows-expr-all",  "Unselect rows where expression matches in all columns",    Scope.MAIN_TABLE, Category.SELECTION, "➖").bind("\\", leader="g")
_reg("toggle-selection-row",    "Select/deselect current row",                              Scope.MAIN_TABLE, Category.SELECTION, "✅").bind("s")
_reg("select-row-above",        "Select current row and rows above",                        Scope.MAIN_TABLE, Category.SELECTION, "✅").bind("s", leader="g")
_reg("select-row-below",        "Select current row and rows below",                        Scope.MAIN_TABLE, Category.SELECTION, "✅").bind("s", leader="z")
_reg("toggle-selection-column", "Select/deselect current column",                           Scope.MAIN_TABLE, Category.SELECTION, "✅").bind("'")
_reg("select-column-left",      "Select current column and left",                           Scope.MAIN_TABLE, Category.SELECTION, "✅").bind("'", leader="g")
_reg("select-column-right",     "Select current column and right",                          Scope.MAIN_TABLE, Category.SELECTION, "✅").bind("'", leader="z")
_reg("toggle-selections",       "Toggle row selection (invert all)",                        Scope.MAIN_TABLE, Category.SELECTION, "💡").bind("t")
_reg("clear-selections",        "Clear all row/column selections and cell matches",         Scope.MAIN_TABLE, Category.SELECTION, "🧹").bind("T")
_reg("prev-selected-row",       "Go to previous selected row",                              Scope.MAIN_TABLE, Category.SELECTION, "⬆️").bind("{")
_reg("next-selected-row",       "Go to next selected row",                                  Scope.MAIN_TABLE, Category.SELECTION, "⬇️").bind("}")
_reg("unselect-current-row",    "Unselect the current row",                                 Scope.MAIN_TABLE, Category.SELECTION, "➖")
_reg("unselect-all-rows",       "Unselect all rows",                                        Scope.MAIN_TABLE, Category.SELECTION, "➖").bind("u", leader="g")

# ═══════════════════════════════════════════════════════════════════════════════
# Find & Replace (MainTable scope)
# ═══════════════════════════════════════════════════════════════════════════════

_reg("find-forward",         "Search forward in current column with expression",    Scope.MAIN_TABLE, Category.FIND_REPLACE, "🔎").bind("/")
_reg("find-forward-all",     "Search forward in all columns with expression",       Scope.MAIN_TABLE, Category.FIND_REPLACE, "🌐").bind("/", leader="g")
_reg("find-forward-cursor",  "Search forward in current column with cursor value",  Scope.MAIN_TABLE, Category.FIND_REPLACE, "🔎").bind("/", leader="z")
_reg("find-backward",        "Search backward in current column with expression",   Scope.MAIN_TABLE, Category.FIND_REPLACE, "🔎").bind("?")
_reg("find-backward-all",    "Search backward in all columns with expression",      Scope.MAIN_TABLE, Category.FIND_REPLACE, "🌐").bind("?", leader="g")
_reg("find-backward-cursor", "Search backward in current column with cursor value", Scope.MAIN_TABLE, Category.FIND_REPLACE, "🔎").bind("?", leader="z")
_reg("find-cursor-all",      "Search in all columns with cursor value",             Scope.MAIN_TABLE, Category.FIND_REPLACE, "🔎").bind(";")
_reg("next-match",           "Go to next match",                                    Scope.MAIN_TABLE, Category.FIND_REPLACE, "⬇️").bind("n")
_reg("prev-match",           "Go to previous match",                                Scope.MAIN_TABLE, Category.FIND_REPLACE, "⬆️").bind("N")
_reg("replace-column",       "Replace in current column (interactive or all)",      Scope.MAIN_TABLE, Category.FIND_REPLACE, "🔄").bind("r")
_reg("replace-all-columns",  "Replace across all columns (interactive or all)",     Scope.MAIN_TABLE, Category.FIND_REPLACE, "🔄").bind("r", leader="g")

# ═══════════════════════════════════════════════════════════════════════════════
# Filter & Collect (MainTable scope)
# ═══════════════════════════════════════════════════════════════════════════════

_reg("filter-rows",         "Filter rows with cursor value in current column",    Scope.MAIN_TABLE, Category.FILTER_COLLECT, "⏬").bind("v")
_reg("filter-rows-expr",    "Filter rows with expression",                        Scope.MAIN_TABLE, Category.FILTER_COLLECT, "⏬").bind("V")
_reg("filter-rows-nonnull", "Filter rows with non-null values in current column", Scope.MAIN_TABLE, Category.FILTER_COLLECT, "⏬").bind(".")
_reg("filter-rows-null",    "Filter rows with null values in current column",     Scope.MAIN_TABLE, Category.FILTER_COLLECT, "⏬").bind(".", leader="z")
_reg("filter-rows-value",   "Filter rows by column value",                        Scope.MAIN_TABLE, Category.FILTER_COLLECT, "⏬").bind("f")
_reg("collect-rows",        "Collect rows to a new tab",                          Scope.MAIN_TABLE, Category.FILTER_COLLECT, "📤").bind('"')

# ═══════════════════════════════════════════════════════════════════════════════
# Sorting (MainTable scope)
# ═══════════════════════════════════════════════════════════════════════════════

_reg("sort-ascending",  "Sort column ascending",  Scope.MAIN_TABLE, Category.SORTING, "🔼").bind("[")
_reg("sort-descending", "Sort column descending", Scope.MAIN_TABLE, Category.SORTING, "🔽").bind("]")

# ═══════════════════════════════════════════════════════════════════════════════
# Reorder (MainTable scope)
# ═══════════════════════════════════════════════════════════════════════════════

_reg("move-row-up",       "Move row to up",       Scope.MAIN_TABLE, Category.REORDER, "⬆️").bind("Shift+Up").bind("K")
_reg("move-row-down",     "Move row to down",     Scope.MAIN_TABLE, Category.REORDER, "⬇️").bind("Shift+Down").bind("J")
_reg("move-row-top",      "Move row to top",      Scope.MAIN_TABLE, Category.REORDER, "⏫").bind("Shift+Up", leader="g").bind("K", leader="g")
_reg("move-row-bottom",   "Move row to bottom",   Scope.MAIN_TABLE, Category.REORDER, "⏬").bind("Shift+Down", leader="g").bind("J", leader="g")
_reg("move-column-left",  "Move column to left",  Scope.MAIN_TABLE, Category.REORDER, "⬅️").bind("Shift+Left").bind("H")
_reg("move-column-right", "Move column to right", Scope.MAIN_TABLE, Category.REORDER, "➡️").bind("Shift+Right").bind("L")
_reg("move-column-start", "Move column to start", Scope.MAIN_TABLE, Category.REORDER, "⏮️").bind("Shift+Left", leader="g").bind("H", leader="g")
_reg("move-column-end",   "Move column to end",   Scope.MAIN_TABLE, Category.REORDER, "⏭️").bind("Shift+Right", leader="g").bind("L", leader="g")
_reg("pin-column",        "Pin column to start",  Scope.MAIN_TABLE, Category.REORDER, "📌").bind("!")


# ═══════════════════════════════════════════════════════════════════════════════
# Type Casting (MainTable scope)
# ═══════════════════════════════════════════════════════════════════════════════

_reg("cast-integer", "Cast column to integer", Scope.MAIN_TABLE, Category.TYPE_CASTING, "🔢").bind("#")
_reg("cast-float",   "Cast column to float",   Scope.MAIN_TABLE, Category.TYPE_CASTING, "🔢").bind("%")
_reg("cast-string",  "Cast column to string",  Scope.MAIN_TABLE, Category.TYPE_CASTING, "📝").bind("~")
_reg("cast-date",    "Cast column to date",    Scope.MAIN_TABLE, Category.TYPE_CASTING, "📅").bind("@")
_reg("cast-boolean", "Cast column to boolean", Scope.MAIN_TABLE, Category.TYPE_CASTING, "🔘").bind("#", leader="z")

# ═══════════════════════════════════════════════════════════════════════════════
# Copy (MainTable scope)
# ═══════════════════════════════════════════════════════════════════════════════

_reg("copy-cell",   "Copy cell to clipboard",                Scope.MAIN_TABLE, Category.COPY, "📋").bind("c")
_reg("copy-column", "Copy column to clipboard",              Scope.MAIN_TABLE, Category.COPY, "📊").bind("ctrl+c")
_reg("copy-row",    "Copy row to clipboard (tab-separated)", Scope.MAIN_TABLE, Category.COPY, "📝").bind("ctrl+r")

# ═══════════════════════════════════════════════════════════════════════════════
# Advanced Interfaces (MainTable scope)
# ═══════════════════════════════════════════════════════════════════════════════

_reg("sql-advanced", "Open advanced SQL interface (full SQL queries)",            Scope.MAIN_TABLE, Category.ADVANCED, "🔎").bind("Q")
_reg("sql-simple",   "Open simple SQL interface (select columns & where clause)", Scope.MAIN_TABLE, Category.ADVANCED, "💬").bind("Q", leader="z")
_reg("toggle-python-console", "Toggle Python console",                            Scope.MAIN_TABLE, Category.ADVANCED, "🐍").bind("Space")
_reg("run-command",  "Run a command by name with optional arguments",             Scope.MAIN_TABLE, Category.ADVANCED, "▶️").bind("Space", leader="g")

# ═══════════════════════════════════════════════════════════════════════════════
# Table Modal Screen
# ═══════════════════════════════════════════════════════════════════════════════

_reg("table-close",                     "Close modal table",             Scope.TABLE_SCREEN, Category.FILE_TAB,   "✖️").bind("q").bind("Escape")
_reg("table-toggle-thousand-separator", "Toggle thousand separator",     Scope.TABLE_SCREEN, Category.DISPLAY,    "🔢").bind(",")
_reg("table-scroll-top",                "Scroll modal table to top",     Scope.TABLE_SCREEN, Category.NAVIGATION, "⬆️").bind("g", leader="g")
_reg("table-scroll-bottom",             "Scroll modal table to bottom",  Scope.TABLE_SCREEN, Category.NAVIGATION, "⬇️").bind("G")
_reg("table-sort-ascending",            "Sort modal table ascending",    Scope.TABLE_SCREEN, Category.SORTING,    "🔼").bind("[")
_reg("table-sort-descending",           "Sort modal table descending",   Scope.TABLE_SCREEN, Category.SORTING,    "🔽").bind("]")
_reg("table-cycle-cursor-type",         "Cycle modal table cursor type", Scope.TABLE_SCREEN, Category.DISPLAY,    "🔀").bind("Shift+Tab")
_reg("table-open-as-tab",               "Open modal table as a new tab", Scope.TABLE_SCREEN, Category.FILE_TAB,   "📋").bind("T")
_reg("table-save",                      "Save modal table to file",      Scope.TABLE_SCREEN, Category.FILE_TAB,   "💾").bind("Ctrl+S")

# ═══════════════════════════════════════════════════════════════════════════════
# Row Detail Screen
# ═══════════════════════════════════════════════════════════════════════════════

_reg("row-detail-filter-value",     "Filter main table by selected row-detail value",  Scope.ROW_DETAIL_SCREEN, Category.FILTER_COLLECT, "⏬").bind("v")
_reg("row-detail-collect-value",    "Collect selected row-detail value to a new tab",  Scope.ROW_DETAIL_SCREEN, Category.FILTER_COLLECT, "📤").bind('"')
_reg("row-detail-previous-row",     "Show previous row in row detail",                 Scope.ROW_DETAIL_SCREEN, Category.NAVIGATION,     "⬆️").bind("{")
_reg("row-detail-next-row",         "Show next row in row detail",                     Scope.ROW_DETAIL_SCREEN, Category.NAVIGATION,     "⬇️").bind("}")
_reg("row-detail-show-frequency",   "Show frequency for selected row-detail value",    Scope.ROW_DETAIL_SCREEN, Category.DISPLAY,        "📊").bind("F")
_reg("row-detail-show-statistics",  "Show statistics for selected row-detail value",   Scope.ROW_DETAIL_SCREEN, Category.DISPLAY,        "📈").bind("I")
_reg("row-detail-drill-down",       "Drill into selected row-detail value",            Scope.ROW_DETAIL_SCREEN, Category.DISPLAY,        "🔍").bind("Tab")

# ═══════════════════════════════════════════════════════════════════════════════
# Frequency Screen
# ═══════════════════════════════════════════════════════════════════════════════

_reg("frequency-filter-value",      "Filter main table by selected frequency value", Scope.FREQUENCY_SCREEN, Category.FILTER_COLLECT, "⏬").bind("v")
_reg("frequency-collect-value",     "Collect selected frequency value to a new tab", Scope.FREQUENCY_SCREEN, Category.FILTER_COLLECT, "📤").bind('"')
_reg("frequency-toggle-selection",  "Select or deselect current frequency row",      Scope.FREQUENCY_SCREEN, Category.SELECTION,      "✅").bind("s")

# ═══════════════════════════════════════════════════════════════════════════════
# Meta Column Screen
# ═══════════════════════════════════════════════════════════════════════════════

_reg("meta-column-jump",             "Jump to selected column in main table",   Scope.META_COLUMN_SCREEN, Category.NAVIGATION,     "🎯").bind("Enter")
_reg("meta-column-show-frequency",   "Show frequency for selected column",      Scope.META_COLUMN_SCREEN, Category.DISPLAY,        "📊").bind("F")
_reg("meta-column-show-statistics",  "Show statistics for selected column",     Scope.META_COLUMN_SCREEN, Category.DISPLAY,        "📈").bind("I")
_reg("meta-column-move-right",       "Move selected column right",              Scope.META_COLUMN_SCREEN, Category.REORDER,        "➡️").bind("J").bind("Shift+Down")
_reg("meta-column-move-left",        "Move selected column left",               Scope.META_COLUMN_SCREEN, Category.REORDER,        "⬅️").bind("K").bind("Shift+Up")
_reg("meta-column-edit",             "Rename, resize, or cast selected column", Scope.META_COLUMN_SCREEN, Category.EDITING,        "✏️").bind("e")
_reg("meta-column-delete",           "Delete selected column",                  Scope.META_COLUMN_SCREEN, Category.EDITING,        "🗑️").bind("d")
_reg("meta-column-toggle-selection", "Select or deselect current column",       Scope.META_COLUMN_SCREEN, Category.SELECTION,      "✅").bind("s")
_reg("meta-column-collect",          "Collect selected column(s) to a new tab", Scope.META_COLUMN_SCREEN, Category.FILTER_COLLECT, "📤").bind('"')

# ═══════════════════════════════════════════════════════════════════════════════
# Cell Detail Screen
# ═══════════════════════════════════════════════════════════════════════════════

_reg("cell-detail-drill-down", "Drill into selected cell-detail value", Scope.CELL_DETAIL_SCREEN, Category.DISPLAY, "🔍").bind("Tab")

# ═══════════════════════════════════════════════════════════════════════════════
# Sheet Screen
# ═══════════════════════════════════════════════════════════════════════════════

_reg("sheet-switch-tab",            "Switch to selected tab",                               Scope.SHEET_SCREEN, Category.NAVIGATION, "🎯").bind("Enter")
_reg("sheet-close-tab",             "Close selected tab",                                   Scope.SHEET_SCREEN, Category.FILE_TAB,   "✖️").bind("d")
_reg("sheet-rename-tab",            "Rename selected tab",                                  Scope.SHEET_SCREEN, Category.FILE_TAB,   "✏️").bind("e")
_reg("sheet-toggle-selection",      "Select or deselect current sheet row",                 Scope.SHEET_SCREEN, Category.SELECTION,  "✅").bind("s")
_reg("sheet-join-selected-tabs",    "Join the two selected tabs",                           Scope.SHEET_SCREEN, Category.JOIN_TABLE, "🔗").bind("&")

# ═══════════════════════════════════════════════════════════════════════════════
# Plot (MainTable scope)
# ═══════════════════════════════════════════════════════════════════════════════
_reg("plot-lineplot",    "Plot one numeric column or two selected columns as x/y",                Scope.MAIN_TABLE, Category.PLOT, "📊").bind("l", leader="p")
_reg("plot-scatterplot", "Scatter one numeric column or two selected columns as x/y",             Scope.MAIN_TABLE, Category.PLOT, "📊").bind("s", leader="p")
_reg("plot-boxplot",     "Box plot selected numeric columns, or the cursor column",               Scope.MAIN_TABLE, Category.PLOT, "📊").bind("o", leader="p")
_reg("plot-barplot",     "Bar plot numeric columns with an optional first column for categories", Scope.MAIN_TABLE, Category.PLOT, "📊").bind("b", leader="p")
_reg("plot-histogram",   "Histogram selected numeric columns, or the cursor column",              Scope.MAIN_TABLE, Category.PLOT, "📊").bind("h", leader="p")
_reg("plot-cmatrix",     "Confusion matrix for two selected string columns (actual, predicted)",  Scope.MAIN_TABLE, Category.PLOT, "📊").bind("c", leader="p")
_reg("plot-heatmap",     "Heatmap for selected numeric columns",                                  Scope.MAIN_TABLE, Category.PLOT, "📊").bind("m", leader="p")

# ═══════════════════════════════════════════════════════════════════════════════
# Plot Screen
# ═══════════════════════════════════════════════════════════════════════════════
_reg("close-plot",                   "Close the plot modal",                                   Scope.PLOT_SCREEN,             Category.PLOT, "📊").bind("q").bind("Escape")
_reg("toggle-scale-x",               "Toggle the x-axis scale between linear and logarithmic", Scope.PLOT_SCREEN,             Category.PLOT, "📊").bind("x")
_reg("toggle-scale-y",               "Toggle the y-axis scale between linear and logarithmic", Scope.PLOT_SCREEN,             Category.PLOT, "📊").bind("y")
_reg("toggle-orientation",           "Toggle between vertical and horizontal orientation",     Scope.PLOT_SCREEN,             Category.PLOT, "📊").bind("o")
_reg("barplot-cycle-label",          "Cycle labels: none, count, percent, count and percent",  Scope.BAR_PLOT_SCREEN,         Category.PLOT, "📊").bind("c")
_reg("barplot-toggle-stacked",       "Toggle between grouped and stacked bars",                Scope.BAR_PLOT_SCREEN,         Category.PLOT, "📊").bind("s")
_reg("histogram-set-bins",           "Set the histogram bin count (default: 10)",              Scope.HISTOGRAM_PLOT_SCREEN,   Category.PLOT, "📊").bind("#")
_reg("histogram-toggle-norm",        "Toggle normalization to proportions",                    Scope.HISTOGRAM_PLOT_SCREEN,   Category.PLOT, "📊").bind("n")
_reg("cmatrix-toggle-norm",          "Toggle normalization of the confusion matrix",           Scope.CONFUSION_MATRIX_SCREEN, Category.PLOT, "📊").bind("n")

# ═══════════════════════════════════════════════════════════════════════════════
# Join Tables (App scope)
# ═══════════════════════════════════════════════════════════════════════════════
_reg("join-table",  "Join two tables", Scope.APP, Category.JOIN_TABLE, "🔗").bind("&")
# fmt: on


def get_commands_by_scope(scope: Scope) -> list[Command]:
    """Get all commands available in a given scope."""
    return [cmd for cmd in COMMANDS.values() if cmd.scope == scope]


def get_commands_by_category(category: Category) -> list[Command]:
    """Get all commands in a given category."""
    return [cmd for cmd in COMMANDS.values() if cmd.category == category]
