# Unfunded or unrecorded: a pilot on health research funding in OpenAlex

This pilot asks how often a health article's OpenAlex record names a funder, and how that share changes with language and country. It supports a proposal to build an open landscape of health research funding.

## Results, read on 29 December 2026

The pilot covers 12,842,283 health sciences articles published from 2015 to 2025. Of these, 25.5% name at least one funder.

| Language | Articles | Name a funder | Name a funder (DOI only) | Have a PubMed record |
| --- | --- | --- | --- | --- |
| English | 10,040,671 | 32.2% | 35.2% | 59.2% |
| Portuguese | 338,562 | 2.3% | 3.1% | 3.1% |
| French | 151,042 | 1.6% | 2.1% | 22.1% |
| Spanish | 355,661 | 1.3% | 2.0% | 11.0% |

By author country, the share runs from 73.0% in Malawi to 14.9% in Nigeria and 7.5% in Morocco. Of 2,063 articles with authors in Mozambique that name a funder, three name one based in Mozambique.

![Chart of the results](pilot_figure.png)

## What the numbers do not show

A missing funder can mean that nobody paid, that the paper does not say, or that the record lost it. The pilot cannot separate these. A named funder can also be wrong. The full project would measure both errors by reading a sample by hand.

"Health sciences" means that the article's primary topic falls in OpenAlex domain 4. An article counts once for each country of its authors. OpenAlex changes daily, so a new run will give slightly different figures.

## Run it

```bash
python3 pilot.py   # writes results.csv; needs no installs and no API key
python3 chart.py   # draws the figure; needs matplotlib
```

I used an AI assistant to write the scripts. Data: [OpenAlex](https://openalex.org).
