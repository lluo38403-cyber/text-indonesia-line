"""Indonesia in one line: islands, volcanoes, and one sunset."""
import os

# Four fragments, one breath: islands, temples, sunset, flight.
PARTS = [
    "Indonesia is 17,000 islands where the coffee grows on volcanoes,",
    "the temples outnumber the traffic lights,",
    "and one sunset in Bali will ruin every other beach for you forever —",
    "book the flight before the secret gets out.",
]

ENTRY = " ".join(PARTS)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
