// Run the Actor once and print the results.
//
// npm install
// export APIFY_TOKEN=<your token from https://console.apify.com/settings/integrations>
// node quickstart.js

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
