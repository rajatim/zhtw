"""Experimental Python text profiles with caller-supplied custom rules."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .converter import _validate_sources, convert_text
from .dictionary import load_profile_rules
from .explain import ExplainResult, _load_explain_dictionary, explain_text
from .matcher import Matcher
from .rules import RULE_DOMAINS, RuleCatalogError, RuleRecord


@dataclass(frozen=True, slots=True, repr=False)
class TextProfile:
    """A reusable snapshot of the dictionaries and rules selected by load_profile."""

    _matcher: Matcher
    _char_table: dict[int, str] | None

    def _mode(self, ambiguity_mode: str) -> str:
        if self._char_table is None and ambiguity_mode == "balanced":
            return "strict"
        return ambiguity_mode

    def convert(self, text: str, ambiguity_mode: str = "strict") -> str:
        """Convert text using this profile."""
        result, _ = convert_text(
            text,
            self._matcher,
            fix=True,
            char_table=self._char_table,
            ambiguity_mode=self._mode(ambiguity_mode),
        )
        return result

    def explain(self, text: str, ambiguity_mode: str = "strict") -> ExplainResult:
        """Explain the same conversion, including the selected rule IDs."""
        return explain_text(text, self._matcher, self._char_table, self._mode(ambiguity_mode))


def load_profile(
    domain: str = "general",
    *,
    rules_path: Path | str | None = None,
    sources: list[str] | None = None,
) -> TextProfile:
    """Prepare a general profile or apply matching rules from a local schema-v2 file."""
    _validate_sources(sources)
    if domain not in RULE_DOMAINS:
        raise RuleCatalogError(f"unknown profile domain: {domain!r}")
    if domain == "general" and rules_path is not None:
        raise RuleCatalogError("the general profile does not accept a rules file")
    if domain != "general" and rules_path is None:
        raise RuleCatalogError(f"profile {domain!r} requires a rules file")
    path = Path(rules_path) if rules_path is not None else None
    selected = load_profile_rules(path, domain, sources) if path is not None else ()
    base, char_table = _load_explain_dictionary(sources)
    records = list(base.catalog)
    if path is not None and selected:
        builtin_ids = {record.id for record in records}
        overrides: dict[str, RuleRecord] = {}
        for record in selected:
            if record.id in builtin_ids:
                raise RuleCatalogError(f"profile ID collides with a built-in rule: {record.id!r}")
            previous = overrides.get(record.source)
            if previous is not None and previous.target != record.target:
                raise RuleCatalogError(
                    f"conflicting profile targets for {record.source!r} in {path.name!r}: "
                    f"{previous.id!r} -> {previous.target!r}, {record.id!r} -> {record.target!r}"
                )
            overrides[record.source] = record
            if base.terms.get(record.source) != record.source:
                records.append(record)
        base.terms.update(
            {
                source: record.target
                for source, record in overrides.items()
                if base.terms.get(source) != source
            }
        )
    return TextProfile(Matcher(base.terms, records), char_table)
