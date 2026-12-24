# GuruWalk Reviews Scraper: Python & JavaScript examples

Download reviews of any walking tour on GuruWalk as JSON, CSV or Excel, with the group behind every review and five category scores per tour.

These examples use the [GuruWalk Reviews Scraper](https://apify.com/knagymate/guruwalk-reviews-scraper), a hosted Actor on Apify. You need a free Apify account and an API token; you don't have to host anything. The repository holds client examples only, the Actor itself runs on Apify.

> **Disclosure:** I am the author and maintainer of this Actor. This project is independent and is not affiliated with or endorsed by GuruWalk.

## What you get

- Star rating, date and review text, if the traveller wrote one
- Who joined: `alone`, `couple`, `family` or `group`, with adults and children counted separately
- Where the reviewer comes from and how many reviews they have written on GuruWalk
- The guide's reply, if there is one
- Tour summary: number of reviews, overall rating and scores for professionalism, entertainment, communication, quality and route
- Cutoff date for scheduled runs, and several tours in one run

All fields are described in [FIELDS.md](FIELDS.md). [sample/sample.csv](sample/sample.csv) has 56 real rows. Each row keeps only the tour, the star rating, the group and some scores of the tour: names, IDs, texts, dates and countries are left out.

## Who it is for

- **Tour operators and guides:** read what travellers praise or miss, and compare your category scores with other tours in your city
- **Travel marketplaces:** check review counts and scores before you list a tour
- **Destination marketers:** see which countries and group types join walking tours in your city
- **NLP and sentiment research:** review texts with a star rating as the label

## Quick start

Set your token first. You find it in the [Apify Console](https://console.apify.com/settings/integrations).

```bash
export APIFY_TOKEN=your_token
```

### Python

Needs Python 3.10 or newer: `apify-client` 3 doesn't install on older versions, such as the Python 3.9 that comes with macOS.

```bash
cd examples
pip install -r requirements.txt
python quickstart.py
```

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "urls": [
        {
            "url": "https://www.guruwalk.com/walks/36530-welcome-to-prague-old-town-jewish-quarter-and-charles-bridge"
        }
    ],
    "max_review_per_url": 20
}

# max_total_charge_usd stops the run before it can cost more than this.
run = client.actor("knagymate/guruwalk-reviews-scraper").call(run_input=run_input, max_total_charge_usd=Decimal("0.50"))

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("recordType"), item.get("date"), item.get("rating"), item.get("bookingType"))

print("Dataset ID for to_csv.py:", run.default_dataset_id)
```

### JavaScript

```bash
cd examples
npm install
node quickstart.js
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
  urls: [
    {
      url: "https://www.guruwalk.com/walks/36530-welcome-to-prague-old-town-jewish-quarter-and-charles-bridge"
    }
  ],
  max_review_per_url: 20
};

// maxTotalChargeUsd stops the run before it can cost more than this.
const run = await client.actor('knagymate/guruwalk-reviews-scraper').call(input, { maxTotalChargeUsd: 0.5 });

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
  console.log(item.recordType, item.date, item.rating, item.bookingType);
}
```

### Save as CSV or Excel

```bash
python to_csv.py <dataset ID> results.csv
python to_csv.py <dataset ID> results.xlsx
```

## What it costs

You pay per result plus a small start fee. ~1,000 reviews ≈ $5.00 on the Free plan.

| Results | Free plan | Gold plan and above, about |
|---|---|---|
| 50 reviews | $0.25 | $0.10 |
| 1,000 reviews | $5.00 | $2.00 |
| 10,000 reviews | $50.00 | $20.00 |

Prices as of December 2026; the [Store page](https://apify.com/knagymate/guruwalk-reviews-scraper) always shows the current ones. The examples stop at 50 reviews, and the quick start scripts also set a $0.50 limit per run.

## Use cases

Paste one of these inputs into the Actor's JSON input in Apify Console, or use it as the input in the scripts above. The dates are examples, so set your own.

| Use case | What it does | Input | Store |
|---|---|---|---|
| Read the latest reviews of a tour | 50 reviews of one Barcelona tour with rating, text and group size. GuruWalk listed the newest first in our tests. | [latest-reviews.json](examples/latest-reviews.json) | [Run it](https://apify.com/knagymate/guruwalk-reviews-scraper) |
| Monitor new reviews | Only reviews published on or after the cutoff date. Move the date forward on every scheduled run. | [monitor-new-reviews.json](examples/monitor-new-reviews.json) | [Run it](https://apify.com/knagymate/guruwalk-reviews-scraper) |
| Compare the scores of tours in one city | Five tours in Rome in one run. The `summary` record of each tour holds its review count, overall rating and five category scores; 10 reviews per tour come with it. | [tour-scorecard.json](examples/tour-scorecard.json) | [Run it](https://apify.com/knagymate/guruwalk-reviews-scraper) |
| Compare one theme in two cities | A ghost tour in Prague and one in Rome, 25 reviews each. Group the results by `tourUrl`. | [compare-ghost-tours.json](examples/compare-ghost-tours.json) | [Run it](https://apify.com/knagymate/guruwalk-reviews-scraper) |
| See who joins a tour | Group 50 reviews of a central Rome tour by `bookingType`, `childAttendees` and `authorCountry` to see who the travellers are. | [who-joins.json](examples/who-joins.json) | [Run it](https://apify.com/knagymate/guruwalk-reviews-scraper) |
| Check how a tour answers reviews | 50 reviews of a Buda Castle tour that replies to many of its reviews. Look for a low `rating` with an empty `operatorComment`. | [guide-replies.json](examples/guide-replies.json) | [Run it](https://apify.com/knagymate/guruwalk-reviews-scraper) |

## FAQ

**Which links work?** Pages of a single tour, for example `https://www.guruwalk.com/walks/36530-welcome-to-prague-old-town-jewish-quarter-and-charles-bridge`. Use the English page: on other language versions the category scores and the review count can be empty. City pages, search results and guide profiles are not supported.

**What is a summary record?** The first record of every tour, with `recordType` set to `summary`. It holds the scores of the tour and no review, so filter by `recordType` before you count or average. It counts as one result in the price.

**What are the limits?** `max_review_per_url` is the number of reviews per tour; it is 100 by default. Several tours can go into one run.

**Can I sort or filter the reviews?** Only by date, with `cutoff_date`. There is no input for sorting, rating or language, so filter the results after the run.

**Does every review have a text?** No. Many travellers leave only a rating, and then `comments` is empty. Texts come as written and are not translated: some are not in English, even where `language` says `en`.

**Which formats can I export?** JSON, CSV, Excel, XML, HTML and RSS from Apify Console or the API, or CSV and Excel with `to_csv.py`.

**How fresh is the data?** Every run reads the site when it starts, so the results show what was public at that moment. Schedule the Actor in Apify Console to keep a dataset current. The sample file is a fixed snapshot.

**Am I allowed to use the data?** The Actor returns publicly visible data. You are responsible for complying with the terms of GuruWalk and with the privacy laws that apply to you, especially if you store fields marked as personal in FIELDS.md.

## Related Actors by the same author

- [Civitatis Reviews Scraper](https://apify.com/knagymate/civitatis-reviews-scraper): tour and activity reviews with original and translated text.
- [TourRadar Reviews Scraper](https://apify.com/knagymate/tourradar-reviews-scraper): tour reviews with travel dates, photos and operator responses.
- [Headout Reviews Scraper](https://apify.com/knagymate/headout-reviews-scraper): reviews of tours, attractions and museum tickets.

## License

The example code is available under the [MIT license](LICENSE). The license does not cover the sample data in `sample/` or the Apify Actor itself. Sample data is included only to show the output format.
