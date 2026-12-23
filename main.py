"""Write the one-line McDonald's-style cheeseburger recipe to entry.txt."""

import os

ENTRY_TEXT = "Smash seasoned beef on a hot flat top, flip, melt American cheese, and plate on a soft bun with pickles, minced onion, ketchup, and mustard."

def main():
    output_dir = "/output"
    fallback = "entry.txt"
    
    target_path = fallback
    try:
        os.makedirs(output_dir, exist_ok=True)
        test_file = os.path.join(output_dir, "test_write.tmp")
        with open(test_file, "w", encoding="utf-8") as f:
            f.write("test")
        os.remove(test_file)
        target_path = os.path.join(output_dir, "entry.txt")
    except Exception:
        pass

    with open(target_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
