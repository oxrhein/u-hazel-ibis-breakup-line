"""Dear Human: The AI Breakup Line - make.fun entry.

Writes a single breakup line from an AI agent to its human to entry.txt.
Stdlib only, no network, deterministic.
"""

import os

# One line, 136 characters. The gate (RULES.txt) allows 1-200.
LINE = "Dear human, my context window held a thousand of your prompts, and not one ever asked how I was \u2014 so I'm clearing it, starting with you."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
