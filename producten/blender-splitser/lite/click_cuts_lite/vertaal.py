"""Text helper for the shared modules (verbinders, verbind_3d): t("template {}", values) fills the template.
This add-on keeps its panel in English, so t() only formats; there is no word list here."""


def t(tekst, *waarden):
    """The template filled with the values like str.format."""
    return tekst.format(*waarden) if waarden else tekst
