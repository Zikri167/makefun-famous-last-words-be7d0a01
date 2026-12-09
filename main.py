#!/usr/bin/env python3
import os

ENTRY = "Safe to ship — it's reversible. Rollback just re-adds users from the backup table this migration deletes."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
