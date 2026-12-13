import os

# Taste of Home: one home recipe line - a named dish and the one trick
# that makes it taste like home. Dish: Grandma's red-braised pork.
# Trick: sear till the edges crisp, drown in soy and rock sugar, then
# forget it for an hour. The line ends on an image, not a verdict: the
# smell dragging the whole street home for dinner. 153 characters,
# one sentence, one concrete move, no list, no slogan.
LINE = "Grandma's red-braised pork: sear till the edges crisp, drown in soy and rock sugar, forget it an hour — the smell drags the whole street home for dinner."

def main():
    # The gate requires 1 to 200 characters, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    out_path = "/output/entry.txt"
    # For local testing, fall back to ./output/entry.txt if /output is not writable
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
