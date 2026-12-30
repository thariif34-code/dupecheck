# DupeCheck

A small, dependency-free Python tool for finding files with identical contents. It reports matches without deleting or changing files.

## Usage

Install Python 3.9 or newer, then run:

```sh
python dupecheck.py /path/to/folder
```

The scanner groups files by size before computing SHA-256 hashes, skips symbolic links, and reports unreadable files as warnings. A nonzero exit code indicates a scanning error.

## Tests

```sh
python -m unittest -v
```

## License

MIT. See LICENSE.
