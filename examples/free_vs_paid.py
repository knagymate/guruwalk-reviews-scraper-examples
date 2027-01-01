"""Are free walking tours rated higher than paid ones? A small check for one city.

Compares the newest reviews of two free tours on GuruWalk with two paid guided tours on Civitatis in Rome.

Run:
    pip install "apify-client>=3"
    export APIFY_TOKEN=...          # from https://console.apify.com/settings/integrations
    python free_vs_paid.py
"""
import os
from decimal import Decimal
from statistics import mean

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])


def stars(actor, run_input):
    # Each run stops before it can cost more than 50 cents.
    run = client.actor(actor).call(run_input=run_input, max_total_charge_usd=Decimal("0.50"))
    items = client.dataset(run.default_dataset_id).iterate_items()
    # GuruWalk also returns one summary row per tour, without a review rating.
    return [i["rating"] for i in items if i.get("rating")]


free = stars("knagymate/guruwalk-reviews-scraper", {
    "urls": [
        {"url": "https://www.guruwalk.com/walks/54194-rome-central-free-walking-tour-trevi-pantheon-11-spots"},
        {"url": "https://www.guruwalk.com/walks/59144-colosseum-and-ancient-rome-free-walking-tour"},
    ],
    "max_review_per_url": 25,
})
paid = stars("knagymate/civitatis-reviews-scraper", {
    "startUrls": [
        {"url": "https://www.civitatis.com/en/rome/colosseum-roman-forum-palatine-hill-guided-tour/"},
        {"url": "https://www.civitatis.com/en/rome/vatican-city-tour/"},
    ],
    "maxReviewsPerPlace": 25,
})

for name, s in (("free", free), ("paid", paid)):
    print(f"{name}: {len(s)} reviews, average {mean(s):.2f}, {100 * sum(x == 5 for x in s) / len(s):.0f}% five stars")

# You are responsible for following the sites' terms and the privacy laws that apply to you.
