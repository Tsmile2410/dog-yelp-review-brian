"""Thinking module: dry, deadpan dog-review persona and strict output validation."""

from __future__ import annotations

from dataclasses import dataclass
import re

MAX_CHARS = 199

STAR_RATING_OPENER_RE = re.compile(
    r"^\s*(?:\d+(?:\.\d+)?\s*(?:/\s*\d+|stars?\b)|stars?\b|[★☆⭐]+)",
    re.IGNORECASE,
)

# Guardrail against leaking TV character names or human-only concepts into dog logic.
FORBIDDEN_TERMS: tuple[str, ...] = (
    "brian",
    "griffin",
    "stewie",
    "peter",
    "lois",
    "quahog",
    "family guy",
    "martini",
    "prius",
    "novel",
    "therapist",
    "rent",
    "taxes",
    "wifi",
    "laptop",
    "smartphone",
    "coffee",
    "wine",
    "podcast",
)


@dataclass(frozen=True, slots=True)
class ReviewDraft:
    """Structured one-line dog review with exclamatory Verdict, Complaint, and Hook."""

    verdict: str
    complaint: str
    keeps_me_coming_back: str

    def render(self) -> str:
        """Render the structured review into a single deadpan line."""
        return f"{self.verdict} {self.complaint}; {self.keeps_me_coming_back}"


# Floor-up household observations in a weary, deadpan critic register.
CANDIDATE_DRAFTS: tuple[ReviewDraft, ...] = (
    ReviewDraft(
        verdict="What a host!",
        complaint=(
            "He hides his whiskey breath behind mints before Janet walks in "
            "while blaming me for the ripped sofa"
        ),
        keeps_me_coming_back="terrible management, elite couch naps.",
    ),
    ReviewDraft(
        verdict="Absolute nerve!",
        complaint=(
            "Hoards my yard work in green bags yet bans one lick of Denise's mulch"
        ),
        keeps_me_coming_back="shaky house rules, heated bathroom tile.",
    ),
    ReviewDraft(
        verdict="Pure betrayal!",
        complaint="Put me in the duck raincoat in front of Brenda's greyhound",
        keeps_me_coming_back="zero dignity, elite spot behind the blue sofa radiator.",
    ),
    ReviewDraft(
        verdict="Bold move!",
        complaint=(
            "Took a suspicious left past Helen's bakery straight to the cold steel table"
        ),
        keeps_me_coming_back="awful detour, unmatched sunny porch glider.",
    ),
    ReviewDraft(
        verdict="Unbelievable!",
        complaint="Talks softly to his dying parlor fern yet bans me from the tulips",
        keeps_me_coming_back="bizarre priorities, elite warm hallway vent.",
    ),
)


def validate_review(text: str) -> str:
    """Validate that a review is 1 line, <= 199 UTF-8 chars/bytes, no star opener, and dog-logic."""
    if not isinstance(text, str):
        raise ValueError("Review must be a string.")

    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Review cannot be empty.")

    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Review must be strictly a single line.")

    if STAR_RATING_OPENER_RE.match(cleaned):
        raise ValueError("Review must not start with a numeric or star rating.")

    char_count = len(cleaned)
    if char_count > MAX_CHARS:
        raise ValueError(
            f"Review exceeds {MAX_CHARS} characters ({char_count} chars)."
        )

    encoded = cleaned.encode("utf-8")
    if len(encoded) > MAX_CHARS:
        raise ValueError(
            f"Review exceeds {MAX_CHARS} UTF-8 bytes ({len(encoded)} bytes)."
        )

    lowered = cleaned.lower()
    for term in FORBIDDEN_TERMS:
        if term in lowered:
            raise ValueError(f"Review contains disallowed non-dog reference: {term!r}")

    return cleaned


def get_candidates() -> list[tuple[ReviewDraft, str]]:
    """Return all validated (draft, rendered_line) candidate pairs."""
    validated: list[tuple[ReviewDraft, str]] = []
    for draft in CANDIDATE_DRAFTS:
        line = validate_review(draft.render())
        validated.append((draft, line))
    return validated


def get_winning_review() -> str:
    """Return the default winning one-line review after strict validation."""
    candidates = get_candidates()
    if not candidates:
        raise RuntimeError("No valid review candidates available.")
    return candidates[0][1]
