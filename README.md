# duplicate-file-finder

Find duplicate files by content hash, grouped by size first for speed.

## Features
- Groups by size before hashing (fast on big folders)
- SHA-256 content comparison
- Reports reclaimable bytes per group
- No external dependencies (Python 3.9+ standard library only)

## Usage

```bash
python3 duplicate_file_finder.py ~/Downloads
python3 duplicate_file_finder.py --help
```

## Tests

```bash
python3 -m unittest test_duplicate_file_finder -v
```

## License

MIT
