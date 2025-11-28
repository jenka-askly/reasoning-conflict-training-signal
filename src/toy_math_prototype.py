    """Toy math prototype scaffold.

    This is *not* a full implementation. It sketches how you might structure
    a small experiment that:

    - prompts a model for REASONING / CONFLICTS / ANSWER,
    - auto‑evaluates correctness,
    - logs results for later analysis or fine‑tuning.

    Fill in the TODOs with your preferred LLM API / client.
    """

    from dataclasses import dataclass
    from typing import List, Dict, Any, Optional
    import json

    @dataclass
    class Sample:
        problem: str
        reasoning: str
        conflicts: str
        answer: str
        correct: bool

    def call_model(prompt: str) -> str:
        """Call your model here and return raw text.

        TODO: replace with actual model call (OpenAI, local LLM, etc.).
        """
        raise NotImplementedError("Hook this up to your model")

    def parse_sections(raw: str) -> Dict[str, str]:
        """Very simple parser for REASONING / CONFLICTS / ANSWER blocks.

        Assumes the model follows the exact header format.
        In practice you may want something more robust.
        """
        sections = {"REASONING": "", "CONFLICTS": "", "ANSWER": ""}
        current = None
        for line in raw.splitlines():
            line_stripped = line.strip()
            if line_stripped.upper().startswith("REASONING:"):
                current = "REASONING"
                sections[current] = line_stripped[len("REASONING:"):].strip()
            elif line_stripped.upper().startswith("CONFLICTS:"):
                current = "CONFLICTS"
                sections[current] = line_stripped[len("CONFLICTS:"):].strip()
            elif line_stripped.upper().startswith("ANSWER:"):
                current = "ANSWER"
                sections[current] = line_stripped[len("ANSWER:"):].strip()
            elif current is not None:
                sections[current] += ("\n" + line)
        return sections

    def check_answer(problem: str, answer: str) -> bool:
        """Placeholder correctness check.

        TODO: tie this to your dataset's ground truth.
        For now, always returns False.
        """
        return False

    def build_prompt(problem: str) -> str:
        return f"""You are solving math word problems.

Problem:
{problem}

Respond in this format:

REASONING:
<step by step reasoning>

CONFLICTS:
<bullet list of any contradictions, suspicious assumptions, or possible errors you notice>
(write "none" if you do not see any)

ANSWER:
<final numeric answer>
"""  # noqa: E501

    def generate_sample(problem: str) -> Sample:
        prompt = build_prompt(problem)
        raw = call_model(prompt)
        sections = parse_sections(raw)
        correct = check_answer(problem, sections.get("ANSWER", ""))
        return Sample(
            problem=problem,
            reasoning=sections.get("REASONING", ""),
            conflicts=sections.get("CONFLICTS", ""),
            answer=sections.get("ANSWER", ""),
            correct=correct,
        )

    def main():
        # TODO: load a small list of problems from a JSON or text file
        problems = [
            "A car travels 60 km at 30 km/h. How long does the trip take?",
        ]
        samples: List[Sample] = []
        for p in problems:
            try:
                s = generate_sample(p)
                samples.append(s)
            except NotImplementedError:
                print("call_model is not implemented; skipping actual model call.")
                break

        # Example of how you might serialize results
        out = [s.__dict__ for s in samples]
        with open("samples.json", "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2, ensure_ascii=False)

    if __name__ == "__main__":
        main()
