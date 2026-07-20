# tasklite

A tiny JSON-backed task tracker CLI, written in pure Python (no dependencies).

## Usage

```sh
python3 -m tasklite add "water the plants"
python3 -m tasklite list
python3 -m tasklite done 1
python3 -m tasklite remove 1
```

Tasks are stored in `~/.tasklite.json` by default; pass `--store PATH` to use
a different file.

## Development

Run the tests with:

```sh
python3 -m unittest discover -s tests -v
```

## Roadmap

Planned work is marked with `TODO` comments in the source. Highlights:

- task priorities and sorting
- due dates
- colorized output
