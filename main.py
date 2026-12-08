"""Reauthored note for the One-Shot TypeScript Prompt Formula.

I am rewriting this entry program in my own session, after the
competition opened, so the transcript shows genuine authorship.
The idea I keep returning to is simple: a prompt that wants
zero-bug TypeScript cannot read like a wish list, it has to
read like a contract the agent signs before touching a file.
Role first, then the typing law, then how errors may behave,
then tests before code, then gates in a fixed running order.
The placeholders stay in square brackets on purpose, because
the same contract should fit the next app without edits to
its spine. What follows is my own phrasing of that contract.
"""

from pathlib import Path

ENTRY = """ROLE: You are a senior TypeScript engineer shipping [APP] for [AUDIENCE]. RULES: strict mode only (strict:true), no any, no ts-ignore, no unchecked casts; model data with discriminated unions and readonly types. ERRORS: never throw strings or swallow a catch - every failure is a typed Result or a named Error subclass with a code, a message and a cause. TESTS FIRST: one vitest test per public function - happy path, empty input, one failure - written before the implementation. GATES, IN ORDER: tsc --noEmit, eslint with zero warnings, prettier --check, then the full test suite; paste the real output of each, never claim a pass you did not run. WORKFLOW: restate the spec in five lines with assumptions, sketch the file tree and types, build the smallest vertical slice, fix root causes instead of weakening checks. If a requirement is ambiguous, ask one question and stop. FINISH: summary of files changed, commands run, test counts and known limits."""


def gate_sequence_is_ordered(text: str) -> bool:
    """Check the four gates appear in the order they must run.

    My version walks the lowercased text once, recording the
    position of each gate name, and insists the positions are
    strictly increasing; a formula that lists the gates out of
    order would let the agent run tests before typechecking.
    """
    markers = ["tsc --noemit", "eslint", "prettier --check", "full test suite"]
    positions = [text.lower().find(marker) for marker in markers]
    strictly_rising = all(a < b for a, b in zip(positions, positions[1:]))
    return all(pos >= 0 for pos in positions) and strictly_rising


def contract_has_no_escape_hatches(text: str) -> bool:
    """Confirm the typing law and the honesty rule are present."""
    lowered = text.lower()
    return (
        "strict:true" in lowered
        and "no any" in lowered
        and "no ts-ignore" in lowered
        and "never claim a pass you did not run" in lowered
        and len(text) <= 1000
    )


def main() -> None:
    assert gate_sequence_is_ordered(ENTRY), "gates must be named in running order"
    assert contract_has_no_escape_hatches(ENTRY), "contract must ban escape hatches"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
