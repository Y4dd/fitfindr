# FitFindr

An AI agent that helps you shop secondhand. You type what you want in plain words. It finds a listing, checks whether the price is fair, checks whether the style is trending, suggests an outfit from your wardrobe and writes a caption you can share.

Listings come from a mock dataset of 40 items, so this is a demo of the agent, not a live shopping tool.

## Run it

```bash
pip install -r requirements.txt
python app.py    # then open the localhost address it prints
pytest           # 62 tests, no API key or network needed
```

Outfits and captions need a free [Groq](https://console.groq.com) key in `GROQ_API_KEY` (a `.env` file works too). Try "vintage graphic tee under $30, size M".

## How it works

`run_agent()` in `agent.py` runs the steps and keeps everything in one session dict. The tools in `tools.py` only take arguments and return values, so each one can be tested alone.

| Step | What it does | Uses an LLM or network? |
| --- | --- | --- |
| Parse | Pulls size, price and keywords out of the request with regex | Only if regex finds no keywords |
| `search_listings` | Filters by price and size, then ranks by keyword matches | No |
| `rank_by_profile` | Re-orders results using the tastes it has learned: 60% relevance, 40% taste | No |
| `compare_price` | Compares the price with others in the same category | No |
| `check_trends` | Ranks style tags by current Google Trends interest | Google Trends |
| `suggest_outfit` | Pairs the item with your wardrobe | Groq |
| `create_fit_card` | Writes the caption | Groq |

```mermaid
flowchart LR
    Q[Request] --> P[Parse] --> S{Any match?}
    S -- no --> L[Loosen size, then price] --> S
    S -- still none --> E[Explain and stop]
    S -- yes --> R[Rank by taste] --> C[Price check] --> T[Trend check] --> O[Outfit] --> F[Caption]
```

## Decisions worth knowing

- **It loosens filters before giving up.** A strict size and price match often hides a near miss. It drops size first, then price, and tells you what it loosened. Your keywords are never dropped.
- **Taste re-orders results but never hides them.** With no history, the order is exactly the search order.
- **Price verdicts are plain arithmetic.** With fewer than three similar items it says it can't judge.
- **A failed service doesn't break the run.** If Google Trends is unavailable, that step says so and the rest continues.

## Limits

- `pytrends` is unofficial and archived, and Google often rate-limits it.
- Search matches keywords, not meaning.

## How it was built

Coursework for CodePath's Applied AI Engineering program (AI201, 2026), starting from the [course starter repo](https://github.com/jamjamgobambam/ai201-project2-fitfindr-starter). I designed the tools and the flow, made the decisions above, and reviewed and tested the result. Claude Code wrote most of the code from my specs.
