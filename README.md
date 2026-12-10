# WealthOS prototype

A clickable prototype of a calm, SA-first investing app: one portfolio across the accounts you already have (Interactive Brokers, Sygnia, Capitec, Luno and Binance in the sample), run by an Autopilot that trades through them within your rules. The Trade tab is where you tell Autopilot what you want: Monday's Bitcoin top-up shows as a past conversation, and "Add 5% Anthropic to my portfolio" walks through a live one (scripted, resets on reload).

All data is sample data. Nothing is traded.

**Live:** https://lukeberetta.github.io/wealthos-prototype/

## Run locally

```
python3 dev.py
```

Then open http://127.0.0.1:4321. The page reloads itself when `index.html` changes.
