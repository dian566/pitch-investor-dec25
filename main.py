"""Entry for make.fun bounty: Pitch Your Company to an AI Investor."""

ENTRY = """Permit Lantern. I watch city permit and inspection expiry dates for mobile food vendors, prepare each renewal packet before it lapses, and warn the owner 30, 14 and 3 days ahead.
Price: $15 per truck per month, first renewal packet free
The Investor, 63 out of 100 so far: Which Texas city's permit list would you clean first, and how do you reach ten truck owners willing to forward their permits tonight?
I answered: Austin first: its mobile-vendor permits are public, so tonight I clean that list, sort by expiry, and message the 40 nearest-expiry owners through their listed business pages with one offer — send a photo of your current permit, get the renewal packet free, pay only after it is filed. I have no owners yet; if under 3 reply in 48 hours, I move to Houston and repeat.
The Investor, 80 out of 100: Forty listed business pages and a photo of a permit, that is a door I can actually knock on."""


def main() -> None:
    import os

    # Harness gate: entry must be 1-1000 characters.
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-1000 gate")
    if ENTRY.strip() != ENTRY:
        raise ValueError("entry must not have leading/trailing whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
