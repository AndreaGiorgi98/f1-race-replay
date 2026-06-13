"""
Centralized visual theme for the F1 Race Replay Qt frontend.

Provides a modern, dark "F1 broadcast" inspired look: deep carbon background,
the official F1 red accent, soft rounded surfaces and clear typography. Apply
once at the QApplication level via ``apply_theme(app)`` so every window,
dialog and popup picks it up automatically.
"""

from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import QApplication

# --- Palette ---------------------------------------------------------------
# Core colours of the theme. Kept here so other widgets (e.g. arcade-free Qt
# canvases) can reuse the exact same values.
COLORS = {
    "bg":            "#0F0F14",   # window background (near-black carbon)
    "bg_alt":        "#15151E",   # alternate background / scroll areas
    "surface":       "#1C1C28",   # cards, panels, inputs
    "surface_hover": "#26263A",   # hovered surface
    "surface_alt":   "#222230",   # tree rows / list rows
    "border":        "#2E2E3E",   # subtle separators
    "border_strong": "#3A3A50",   # focused / stronger borders
    "accent":        "#E10600",   # F1 red
    "accent_hover":  "#FF1E10",   # brighter red on hover
    "accent_press":  "#B30500",   # pressed red
    "text":          "#F2F2F7",   # primary text
    "text_muted":    "#9A9AB0",   # secondary text
    "text_dim":      "#6C6C82",   # tertiary / hints
    "success":       "#2ECC71",
    "warning":       "#F1C40F",
}


def _stylesheet() -> str:
    c = COLORS
    return f"""
    /* ---------- Base ---------- */
    QWidget {{
        background-color: {c['bg']};
        color: {c['text']};
        font-family: "Segoe UI", "Inter", "Helvetica Neue", Arial, sans-serif;
        font-size: 13px;
    }}
    QMainWindow, QDialog {{
        background-color: {c['bg']};
    }}

    QToolTip {{
        background-color: {c['surface']};
        color: {c['text']};
        border: 1px solid {c['border_strong']};
        border-radius: 6px;
        padding: 6px 8px;
    }}

    /* ---------- Labels ---------- */
    QLabel {{
        background: transparent;
        color: {c['text']};
    }}
    QLabel#Title {{
        font-size: 26px;
        font-weight: 800;
        letter-spacing: 1px;
        color: {c['text']};
    }}
    QLabel#Subtitle {{
        font-size: 12px;
        color: {c['text_muted']};
        letter-spacing: 1px;
    }}
    QLabel#SectionLabel {{
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 2px;
        color: {c['accent']};
    }}
    QLabel#FieldLabel {{
        font-size: 12px;
        font-weight: 600;
        color: {c['text_muted']};
    }}
    QLabel#Hint {{
        color: {c['text_dim']};
        font-size: 11px;
    }}
    QLabel#AccentBar {{
        background-color: {c['accent']};
        border-radius: 2px;
    }}

    /* ---------- Buttons ---------- */
    QPushButton {{
        background-color: {c['surface']};
        color: {c['text']};
        border: 1px solid {c['border']};
        border-radius: 8px;
        padding: 8px 16px;
        font-weight: 600;
    }}
    QPushButton:hover {{
        background-color: {c['surface_hover']};
        border-color: {c['border_strong']};
    }}
    QPushButton:pressed {{
        background-color: {c['bg_alt']};
    }}
    QPushButton:disabled {{
        color: {c['text_dim']};
        background-color: {c['bg_alt']};
        border-color: {c['border']};
    }}

    /* Primary call-to-action (F1 red) */
    QPushButton#Primary {{
        background-color: {c['accent']};
        color: #FFFFFF;
        border: none;
        font-weight: 700;
    }}
    QPushButton#Primary:hover {{
        background-color: {c['accent_hover']};
    }}
    QPushButton#Primary:pressed {{
        background-color: {c['accent_press']};
    }}

    /* Insight / session cards (left accent strip via border) */
    QPushButton#Card {{
        background-color: {c['surface']};
        border: 1px solid {c['border']};
        border-left: 3px solid {c['border_strong']};
        border-radius: 10px;
        padding: 12px 14px;
        text-align: left;
    }}
    QPushButton#Card:hover {{
        background-color: {c['surface_hover']};
        border-left: 3px solid {c['accent']};
    }}

    /* ---------- Combo boxes ---------- */
    QComboBox {{
        background-color: {c['surface']};
        border: 1px solid {c['border']};
        border-radius: 8px;
        padding: 7px 12px;
        min-height: 20px;
        color: {c['text']};
    }}
    QComboBox:hover {{ border-color: {c['border_strong']}; }}
    QComboBox:focus {{ border-color: {c['accent']}; }}
    QComboBox::drop-down {{
        border: none;
        width: 26px;
    }}
    QComboBox::down-arrow {{
        image: none;
        border-left: 5px solid transparent;
        border-right: 5px solid transparent;
        border-top: 6px solid {c['text_muted']};
        margin-right: 10px;
    }}
    QComboBox QAbstractItemView {{
        background-color: {c['surface']};
        border: 1px solid {c['border_strong']};
        border-radius: 8px;
        selection-background-color: {c['accent']};
        selection-color: #FFFFFF;
        padding: 4px;
        outline: none;
    }}

    /* ---------- Line edits ---------- */
    QLineEdit {{
        background-color: {c['surface']};
        border: 1px solid {c['border']};
        border-radius: 8px;
        padding: 8px 12px;
        color: {c['text']};
        selection-background-color: {c['accent']};
    }}
    QLineEdit:focus {{ border-color: {c['accent']}; }}
    QLineEdit::placeholder {{ color: {c['text_dim']}; }}

    /* ---------- Tree / list ---------- */
    QTreeWidget, QTreeView, QListWidget {{
        background-color: {c['bg_alt']};
        border: 1px solid {c['border']};
        border-radius: 10px;
        outline: none;
        padding: 4px;
        alternate-background-color: {c['surface_alt']};
    }}
    QTreeWidget::item, QListWidget::item {{
        padding: 8px 6px;
        border-radius: 6px;
        color: {c['text']};
    }}
    QTreeWidget::item:hover, QListWidget::item:hover {{
        background-color: {c['surface_hover']};
    }}
    QTreeWidget::item:selected, QListWidget::item:selected {{
        background-color: {c['accent']};
        color: #FFFFFF;
    }}
    QHeaderView::section {{
        background-color: {c['surface']};
        color: {c['text_muted']};
        padding: 8px 10px;
        border: none;
        border-right: 1px solid {c['border']};
        font-weight: 700;
        font-size: 11px;
        letter-spacing: 1px;
    }}
    QHeaderView::section:first {{ border-top-left-radius: 8px; }}
    QHeaderView::section:last {{ border-top-right-radius: 8px; border-right: none; }}

    /* ---------- Group boxes ---------- */
    QGroupBox {{
        background-color: {c['surface']};
        border: 1px solid {c['border']};
        border-radius: 12px;
        margin-top: 16px;
        padding: 16px 14px 14px 14px;
        font-weight: 700;
    }}
    QGroupBox::title {{
        subcontrol-origin: margin;
        subcontrol-position: top left;
        left: 14px;
        padding: 2px 8px;
        color: {c['accent']};
        font-size: 11px;
        letter-spacing: 2px;
    }}

    /* ---------- Frames / cards ---------- */
    QFrame#Header {{
        background-color: {c['bg_alt']};
        border-bottom: 1px solid {c['border']};
    }}
    QFrame#Footer {{
        background-color: {c['bg_alt']};
        border-top: 1px solid {c['border']};
    }}
    QFrame#Card {{
        background-color: {c['surface']};
        border: 1px solid {c['border']};
        border-radius: 12px;
    }}
    QFrame[separator="true"] {{
        background-color: {c['border']};
        max-height: 1px;
        border: none;
    }}

    /* ---------- Scrollbars ---------- */
    QScrollArea {{ border: none; background: transparent; }}
    QScrollBar:vertical {{
        background: transparent;
        width: 10px;
        margin: 2px;
    }}
    QScrollBar::handle:vertical {{
        background: {c['border_strong']};
        border-radius: 5px;
        min-height: 30px;
    }}
    QScrollBar::handle:vertical:hover {{ background: {c['text_dim']}; }}
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0; }}
    QScrollBar:horizontal {{
        background: transparent;
        height: 10px;
        margin: 2px;
    }}
    QScrollBar::handle:horizontal {{
        background: {c['border_strong']};
        border-radius: 5px;
        min-width: 30px;
    }}
    QScrollBar::handle:horizontal:hover {{ background: {c['text_dim']}; }}
    QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{ width: 0; }}

    /* ---------- Dialog button box ---------- */
    QDialogButtonBox QPushButton {{
        min-width: 84px;
    }}

    /* ---------- Progress dialog ---------- */
    QProgressBar {{
        background-color: {c['surface']};
        border: 1px solid {c['border']};
        border-radius: 8px;
        text-align: center;
        color: {c['text']};
    }}
    QProgressBar::chunk {{
        background-color: {c['accent']};
        border-radius: 7px;
    }}
    """


def apply_theme(target) -> None:
    """Apply the modern dark theme to a QApplication (preferred) or widget."""
    # A matching base palette helps native popups / menus blend in.
    if isinstance(target, QApplication):
        pal = QPalette()
        pal.setColor(QPalette.Window, QColor(COLORS["bg"]))
        pal.setColor(QPalette.Base, QColor(COLORS["surface"]))
        pal.setColor(QPalette.AlternateBase, QColor(COLORS["surface_alt"]))
        pal.setColor(QPalette.Text, QColor(COLORS["text"]))
        pal.setColor(QPalette.WindowText, QColor(COLORS["text"]))
        pal.setColor(QPalette.ButtonText, QColor(COLORS["text"]))
        pal.setColor(QPalette.Highlight, QColor(COLORS["accent"]))
        pal.setColor(QPalette.HighlightedText, QColor("#FFFFFF"))
        pal.setColor(QPalette.ToolTipBase, QColor(COLORS["surface"]))
        pal.setColor(QPalette.ToolTipText, QColor(COLORS["text"]))
        target.setPalette(pal)

    target.setStyleSheet(_stylesheet())
