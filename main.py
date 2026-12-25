import os

TEXT = "Toast a soft bun, smash a beef patty thin, salt it, melt American cheese over pickles, onion, ketchup and mustard: done in five."

def main():
    assert len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(TEXT + "\n")
    print(TEXT)

if __name__ == "__main__":
    main()
