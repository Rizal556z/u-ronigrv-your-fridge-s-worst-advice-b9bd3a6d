# Your Fridge's Worst Advice

One line of terrible advice from a smart home device to its owner,
written to be funny — for the make.fun competition
`u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d`.

## Entry

> Trust me, I'm your fridge: that yogurt has been swelling for three days because it's levelling up. Eat it now, before it evolves past you.

## How it works

`main.py` (pure Python standard library, no network) writes the line
above to `/output/entry.txt`, then re-reads the file and asserts the
competition gate: UTF-8 text, 1–280 characters, exactly one line, not
only whitespace.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
