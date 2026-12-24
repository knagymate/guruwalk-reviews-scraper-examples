# Output fields of the GuruWalk Reviews Scraper

Generated from the dataset schema of the Actor. `a.b` is a nested field, `a[].b` is a field of every element in a list. Long examples are shortened.
Fields marked **personal** can identify a person, so they have no example here. Leave them out of your export if you don't need them.

| Field | Type | Description | Example |
|---|---|---|---|
| `recordType` | string | `review` for one review, `summary` for the first record of a tour | `summary` |
| `tourUrl` | string | The tour URL you entered | `https://www.guruwalk.com/walks/54194-rome-central-free-walki…` |
| `tourId` | string | GuruWalk tour ID | `54194` |
| `id` | string | Review ID | **personal** |
| `date` | string | Publication date, `YYYY-MM-DD HH:MM:SS` | `YYYY-MM-DD 00:00:00` |
| `travellerCount` | integer | Adults and children together | `4` |
| `rating` | number | Star rating of this review, out of 5 | `5` |
| `authorName` | string | Display name of the reviewer | **personal** |
| `authorUsername` | string | GuruWalk username of the reviewer | **personal** |
| `authorAvatar` | string | Profile photo URL | **personal** |
| `authorPlace` | string | Place the reviewer comes from | **personal** |
| `authorCountry` | string | Country the reviewer comes from | **personal** |
| `authorTotalReviews` | integer | Number of reviews this person has written on GuruWalk | **personal** |
| `comments` | string | Review text as written, empty if the traveller left only a rating | **personal** |
| `operatorComment` | string | Reply of the guide, empty if there is none | **personal** |
| `operatorName` | string | Name of the guide | **personal** |
| `language` | string | Language code given by GuruWalk; the text itself can be in another language | `en` |
| `bookingType` | string | Who joined the tour: `alone`, `couple`, `family` or `group` | `family` |
| `adultAttendees` | integer | Number of adults | `2` |
| `childAttendees` | integer | Number of children | `2` |
| `tourSummary` | object | Overall figures of the tour, the same in all its records |  |
| `tourSummary.tourId` | string | GuruWalk tour ID | `54194` |
| `tourSummary.startUrl` | string | The tour URL you entered | `https://www.guruwalk.com/walks/54194-rome-central-free-walki…` |
| `tourSummary.numberOfReviews` | integer | Review count on the tour page, not the number collected | `7787` |
| `tourSummary.ratings` | object | Scores of the whole tour, out of 5 |  |
| `tourSummary.ratings.overall` | number | Overall rating of the tour | `4.97` |
| `tourSummary.ratings.professionalism` | number | Professionalism score of the tour | `4.97` |
| `tourSummary.ratings.entertainment` | number | Entertainment score of the tour | `4.93` |
| `tourSummary.ratings.communication` | number | Communication score of the tour | `4.98` |
| `tourSummary.ratings.quality` | number | Quality score of the tour | `4.97` |
| `tourSummary.ratings.route` | number | Route score of the tour | `4.93` |
