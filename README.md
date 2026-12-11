# File Integrity Checker

A simple Python tool that finds changed, new or deleted files in a folder.
It uses **SHA-256 hashing**.

## Why is this useful?

Attackers often change system files, add malware or delete logs.
If you save the hash of every file, you can see later if something changed.
Real tools like **Tripwire**, **Wazuh** and **OSSEC** use the same idea (FIM – File Integrity Monitoring).

## How it works

1. **Create a baseline** – the tool hashes every file in a folder and saves the hashes in `baseline.json`.
2. **Check integrity** – the tool hashes the files again and compares them with the baseline.
3. If even one letter in a file changes, the hash is completely different.

## How to run

You only need Python 3. No extra packages.

```bash
python3 integrity_checker.py
```

Then choose:

- `1` – create a baseline for a folder
- `2` – check the folder for changes
- `3` – get the hash of one file

## Example

```
=== Integrity report for 'test_folder' ===
[MODIFIED] test_folder/config.txt
[NEW]      test_folder/malware.exe
[DELETED]  test_folder/logs.txt

Total: 1 modified, 1 new, 1 deleted
```

## What I learned

- What a **hash** is and why SHA-256 is safer than MD5.
- How to read files in small pieces (chunks) with Python.
- How to save and load data with **JSON**.
- How File Integrity Monitoring helps to detect attacks.

## Future ideas

- Run the check every few minutes automatically.
- Send an email or Telegram alert when a file changes.
- Protect `baseline.json` so an attacker can't change it too.
