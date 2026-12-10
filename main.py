"""One Sentence to Grow AgentQuest — make.fun entry.

Writes the one-sentence entry to /output/entry.txt as required by the bounty.
"""

ENTRY = "Put a streak flame on every AgentQuest passport that grows brighter with each daily check-in and unlocks a new badge tier at 7, 30, and 100 days, so skipping a day visibly dims the flame and keeping the streak earns a badge worth showing off."

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
