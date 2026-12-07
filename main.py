"""The Funniest AI Agent Joke entry.

One tight line about an AI agent so efficient at clearing your
calendar that HR starts asking for the laptop back.
"""

import os

AGENT_JOKE = (
    "My AI agent tidied my calendar so well that HR asked when "
    "I'd be handing back my laptop."
)

# A single joke must stay inside the 280-character limit.
if len(AGENT_JOKE.strip()) == 0 or len(AGENT_JOKE) > 280:
    raise SystemExit("agent joke must be non-empty and no longer than 280 chars")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fp:
    fp.write(AGENT_JOKE)
