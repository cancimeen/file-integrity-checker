"""
File Integrity Checker
Uses SHA-256 hashes to find files that were changed, added or deleted.
"""

import hashlib
import json
import os

BASELINE_FILE = "baseline.json"


def hash_file(path):
    """Return the SHA-256 hash of a file."""
    sha256 = hashlib.sha256()
    # Read the file in small pieces so big files don't fill the memory
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def scan_folder(folder):
    """Return a dictionary: {file path: hash} for every file in the folder."""
    hashes = {}
    for root, dirs, files in os.walk(folder):
        for name in files:
            path = os.path.join(root, name)
            try:
                hashes[path] = hash_file(path)
            except (PermissionError, OSError):
                print(f"[!] Could not read: {path}")
    return hashes


def create_baseline(folder):
    """Save the hashes of all files as the 'good' version."""
    hashes = scan_folder(folder)
    with open(BASELINE_FILE, "w") as f:
        json.dump({"folder": folder, "files": hashes}, f, indent=2)
    print(f"\n[+] Baseline saved: {len(hashes)} files in '{folder}'")


def check_integrity():
    """Compare the files now with the baseline."""
    if not os.path.exists(BASELINE_FILE):
        print("\n[!] No baseline found. Create one first (option 1).")
        return

    with open(BASELINE_FILE) as f:
        data = json.load(f)

    folder = data["folder"]
    old = data["files"]
    new = scan_folder(folder)

    modified = [p for p in old if p in new and old[p] != new[p]]
    deleted = [p for p in old if p not in new]
    added = [p for p in new if p not in old]

    print(f"\n=== Integrity report for '{folder}' ===")

    if not (modified or deleted or added):
        print("[OK] No changes. All files are the same.")
        return

    for p in modified:
        print(f"[MODIFIED] {p}")
    for p in added:
        print(f"[NEW]      {p}")
    for p in deleted:
        print(f"[DELETED]  {p}")

    print(f"\nTotal: {len(modified)} modified, {len(added)} new, {len(deleted)} deleted")


def main():
    print("=== File Integrity Checker ===")
    print("1. Create baseline (save current state of a folder)")
    print("2. Check integrity (compare with baseline)")
    print("3. Hash a single file")

    choice = input("\nChoose 1, 2 or 3: ").strip()

    if choice == "1":
        folder = input("Folder path: ").strip().strip('"')
        if os.path.isdir(folder):
            create_baseline(folder)
        else:
            print("[!] Folder not found.")
    elif choice == "2":
        check_integrity()
    elif choice == "3":
        path = input("File path: ").strip().strip('"')
        if os.path.isfile(path):
            print(f"\nSHA-256: {hash_file(path)}")
        else:
            print("[!] File not found.")
    else:
        print("[!] Wrong choice.")


if __name__ == "__main__":
    main()
