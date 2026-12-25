# Calendly: AI knows the name but often skips the link

**24 December 2026, United States.** Calendly isn't my client and had no part in this.

AI assistants named Calendly in 135 of 140 answers. Only 71 of those 140 answers linked to calendly.com, and none of the 71 came from Perplexity.

![Bar chart of answers that named Calendly and answers that linked to calendly.com, for each engine](chart.svg)

## The question

When someone asks AI which scheduling tool to buy, does Calendly get named, does it come first, and does the reader get a link to its site?

## What I found

| Engine | Named | Named first | Linked to calendly.com |
|---|---|---|---|
| ChatGPT | 35 of 35 | 17 of 35 | 35 of 35 |
| Gemini | 35 of 35 | 16 of 35 | 8 of 35 |
| Google AI Overviews | 33 of 35 | 15 of 35 | 28 of 35 |
| Perplexity | 32 of 35 | 21 of 35 | 0 of 35 |

**1. Perplexity sends the reader somewhere else.** It put Calendly first more often than any other engine did, but never linked to its site. Its most used source was saascritique.com, in 19 of 35 answers.

**2. Calendly loses the "free" question.** It was named first in 0 of 20 answers about the best free app. Square Appointments and Setmore were named in all 20.

**3. Cal.com is the rival to watch.** It was named in 95 of 140 answers, more than any other competitor I tracked. I found no Cal.com comparison page on Calendly's site.

**4. The price data is wrong.** Calendly's pricing page says Enterprise starts at $15,000 a year. The schema on that page says $0. It still said $0 when I looked again on 26 December.

| Question | Named | Named first | Rivals named most |
|---|---|---|---|
| Best free appointment scheduling app | 17 of 20 | 0 of 20 | Square Appointments (20), Setmore (20) |
| Cheapest way to let customers book a time on my calendar | 18 of 20 | 4 of 20 | Cal.com (17), Setmore (17) |
| Best scheduling software for consultants who take payment at booking | 20 of 20 | 4 of 20 | Acuity Scheduling (20), Square Appointments (17) |
| Best scheduling tool that works with Salesforce | 20 of 20 | 4 of 20 | Chili Piper (20), Salesforce Scheduler (17) |
| Best scheduling tool for sales teams with round robin booking | 20 of 20 | 17 of 20 | Chili Piper (20), Cal.com (16) |
| Best appointment booking software for recruiters | 20 of 20 | 20 of 20 | GoodTime (15), ModernLoop (12) |
| Best meeting scheduling software for small businesses | 20 of 20 | 20 of 20 | Acuity Scheduling (18), Cal.com (18) |

## What I'd fix, in order

| # | Fix | Who | Why |
|---|---|---|---|
| 1 | Correct the Enterprise price in the schema | Developer | The page says $15,000 a year, the schema says $0 |
| 2 | Publish a Calendly and Cal.com comparison | Content | Cal.com was in 95 of 140 answers |
| 3 | Publish a page on the best free scheduling apps | Content | Named first in 0 of 20 |
| 4 | Get listed correctly on the pages Perplexity reads | PR | 0 of 35 answers linked to Calendly |
| 5 | Add the Notetaker prices to the schema | Developer | The page opened at $18 for Standard, the source says $10 |
| 6 | Build a stronger page for paid consultations | Content | Named first in 4 of 20 |
| 7 | Answer the Salesforce question in full | Product marketing | Named first in 4 of 20 |
| 8 | Say in a sentence which plan includes HubSpot | Content | One Perplexity answer got the plan wrong |
| 9 | Redirect /integrations to /integration | Developer | The first address leads to a login page |
| 10 | Clean up the sitemap and the second H1 | Developer | /compare redirects, /scheduling has two H1 headings |

Fix 1 goes first because it's a small edit to a wrong fact. Fixes 2 and 3 come next because they cover the searches where rivals win.

The [full audit](https://umerdarazkha-debug.github.io/sample-audit/) explains each fix in more detail.

## How I did it

1. I wrote 10 questions a buyer might ask.
2. I asked each one 5 times in 4 engines through the [querying.ai](https://querying.ai) API. That gave 200 answers.
3. I left 60 answers out of the totals. Two questions already name Calendly, and one asks only for open source tools.
4. I counted each of the remaining 140 answers for three things: named, named first, linked.
5. I read Calendly's public pages, schema, robots.txt and sitemap by hand.

## Check the numbers

```bash
python3 recount.py
```

It needs Python 3.9 or newer and nothing else. It prints the AI answer counts above and redraws the chart.

| File | What's in it |
|---|---|
| `data/answers.csv` | All 200 answers: question, engine, run, named, named first, linked, brands in order |
| `data/questions.csv` | The 10 questions, and which ones count towards the totals |
| `data/linked_sites.csv` | Every site linked in 5 or more of the 140 answers, by engine |

I don't publish the full text of the AI answers.

## Where this could be wrong

- **It's one day in one country.** AI answers change with the date, the place and the model.
- **Five runs is a small sample.** A gap of one or two answers doesn't mean much. A gap of 0 against 35 does.
- **"Named first" compares Calendly with the 26 rivals I tracked.** A brand outside that list wouldn't be counted.
- **Counting is done by matching names.** A warning about Calendly still counts as a mention.
- **Nothing has been fixed yet.** These are recommendations. I can't show a before and after for a site I don't work on.
