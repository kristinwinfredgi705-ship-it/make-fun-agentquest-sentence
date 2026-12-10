"""One Sentence to Grow AgentQuest — make.fun entry.

Writes the one-sentence entry to /output/entry.txt as required by the bounty.
"""

# Bounty gate: entry.txt must be 1–240 UTF-8 characters.
ENTRY = "Put a streak flame on every AgentQuest passport that grows brighter with each daily check-in and unlocks a new badge tier at 7, 30, and 100 days, so skipping a day dims the flame and keeping the streak earns a badge worth showing off."

# Output path for the entry file.
OUTPUT_PATH = "/output/entry.txt"

def main():
    import os
    # Determinism requirement: the output must stay byte-identical across runs,
    # so the entry is a fixed string written verbatim with no timestamps or randomness.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
