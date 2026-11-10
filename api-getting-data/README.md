# GETting Culture Across APIs: Japanese woodblock prints

**Min Kim · IS310**

How does a museum distinguish individual prints, and how can its artist credits lead to more context? I chose the Metropolitan Museum of Art's Collection API because its records let me compare two physical impressions of the same print design. I paired it with English Wikipedia's MediaWiki Action API to see how those records connect to artist biographies.

## Run it

From the repository root, activate the course environment. If you do not have one yet, create it with `python3 -m venv .venv`.

```sh
source .venv/bin/activate
python -m pip install -r api-getting-data/requirements.txt
python api-getting-data/getting_culture.py
```

On Windows PowerShell, activate with `.\.venv\Scripts\Activate.ps1`. The script needs internet access but no account or API key.

1. Query the [MediaWiki Action API](https://www.mediawiki.org/wiki/API:Query) for the *Ukiyo-e* overview page.
2. Fetch three objects by ID from [The Met's Collection API](https://metmuseum.github.io/#object), and use the artist names returned by The Met as Wikipedia lookup titles. Follow title redirects, and compare the Wikipedia page's [Wikidata ID](https://www.mediawiki.org/wiki/API:Pageprops) with the artist's Wikidata link from the museum. Reuse the lookup when the same artist appears twice.
3. Print the JSON responses in the terminal and save selected artwork and artist fields to `met_museum_api_wikipedia.json`. The file stores object IDs, accession numbers, catalog descriptions, and attributed source links; it excludes raw responses, images, and credentials.

The script checks HTTP status before parsing. A failed museum request skips that object; a failed, ambiguous, or missing Wikipedia lookup is marked on the corresponding artwork record. If the IDs disagree, the record is marked `wikidata_mismatch`; when one ID is unavailable, a title match stays provisional. A successful run replaces the sample file. If no museum records can be fetched, the existing file is left alone.

## Comparing the APIs

Both APIs return structured JSON and allowed these public reads without registration or a key. The Met publishes a flat object record with fields like accession number and medium. That makes it easy to compare individual objects, although collecting many full records would mean fetching multiple object IDs. Wikipedia returns a nested query response keyed around pages and optional properties, so redirects and artist identities are easy to request but print-specific details like accession numbers are not available in the same structure. [The Met asks users to stay below 80 requests per second](https://metmuseum.github.io/#access-to-the-api); [Wikimedia lists 200 requests per minute for identified unauthenticated bots](https://www.mediawiki.org/wiki/Wikimedia_APIs/Rate_limits), and the script sends a [descriptive User-Agent](https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Foundation_User-Agent_Policy). Those are different access policies, not measurements of either service's speed. The Met is a museum supported in part by contributions and endowment income ([financial reports](https://www.metmuseum.org/support/annual-reports)). Wikipedia is written by volunteers and hosted by the [donor-funded nonprofit Wikimedia Foundation](https://wikimediafoundation.org/who-we-are/financial-reports/). A saved snapshot preserves the records used here if either endpoint changes, but it cannot replace access to updates. As a researcher, I can join the IDs these systems expose, but their structures still shape what is visible: The Met reflects what one museum acquired and cataloged, while English Wikipedia reflects what volunteer editors have documented. Works without a named maker or artists without an English article are harder to connect by this method.

## Findings

The live run returned three public-domain objects from the Asian Art department. Two impressions of *The Great Wave* share the same catalog title and artist but have different accession numbers (`JP1847` and `JP10`). Both link to [Hokusai](https://en.wikipedia.org/wiki/Hokusai), while *Bow Moon* (`JP2504`) links to [Hiroshige](https://en.wikipedia.org/wiki/Hiroshige). Both artist names from The Met resolved through redirects to shorter Wikipedia titles, and the Wikidata IDs agreed in all three records. This is a many-to-one connection: the museum distinguishes physical objects, while Wikipedia's biographies group the objects under a shared maker. The sample deliberately uses named artists, so it does not show how often the match would work for anonymous, collaborative, or differently attributed prints.

**AI use:** OpenAI Codex helped implement and test the script, run the live queries, and draft this comparison. The saved records came from the APIs.
