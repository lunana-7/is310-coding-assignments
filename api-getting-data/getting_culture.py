"""Connect Japanese woodblock prints from The Met to artists on Wikipedia."""

import json
from pathlib import Path
import sys
import time
from urllib.parse import urlsplit

import requests

MET_API = "https://collectionapi.metmuseum.org/public/collection/v1/objects"
WIKI_API = "https://en.wikipedia.org/w/api.php"
HEADERS = {
    "User-Agent": "IS310MetResearch/1.0 (https://github.com/lunana-7/is310-coding-assignments)",
    "Accept": "application/json",
}
# Two impressions of The Great Wave and one print by Hiroshige.
OBJECT_IDS = (45434, 36491, 56926)
OBJECT_FIELDS = (
    "objectID", "accessionNumber", "title", "artistDisplayName", "artistWikidata_URL",
    "objectDate", "medium", "culture", "department", "isPublicDomain", "objectURL",
)
OUTPUT = Path(__file__).with_name("met_museum_api_wikipedia.json")


class APIError(Exception):
    """A failed request or an unexpected API response."""


def get_json(session, url, label, params=None):
    """Check HTTP status before parsing, and print the API's JSON response."""
    try:
        response = session.get(url, params=params, timeout=20)
    except requests.RequestException as error:
        raise APIError(f"{label}: {type(error).__name__}") from error
    if response.status_code != 200:
        raise APIError(f"{label}: HTTP {response.status_code}")
    try:
        data = response.json()
    except ValueError as error:
        raise APIError(f"{label}: response was not valid JSON") from error
    print(f"\n{label}:\n{json.dumps(data, indent=2, ensure_ascii=False)}")
    if not isinstance(data, dict) or "error" in data:
        raise APIError(f"{label}: expected a JSON object without an API error")
    return data


def wiki_lookup(session, title):
    """Fetch the article's identity and follow any title redirect."""
    data = get_json(session, WIKI_API, f"MediaWiki Action API — {title}", {
        "action": "query", "format": "json", "formatversion": 2,
        "titles": title, "redirects": 1, "prop": "info|pageprops",
        "inprop": "url", "ppprop": "disambiguation|wikibase_item",
    })
    query = data.get("query", {})
    pages = query.get("pages", [])
    if not isinstance(pages, list) or len(pages) != 1 or not isinstance(pages[0], dict):
        raise APIError(f"{title}: expected one Wikipedia page result")
    page = pages[0]
    if "missing" in page or "invalid" in page:
        return {"status": "missing_page", "lookup_title": title}
    properties = page.get("pageprops", {})
    return {
        "status": "ambiguous_page" if "disambiguation" in properties else "matched_by_title",
        "lookup_title": title,
        "page_id": page["pageid"],
        "title": page["title"],
        "url": page.get("canonicalurl"),
        "redirected": bool(query.get("redirects")),
        "wikidata_id": properties.get("wikibase_item"),
    }


def compare_artist(record, article):
    """Use Wikidata IDs to check whether the title match is the same artist."""
    article = article.copy()
    met_url = record.get("artistWikidata_URL") or ""
    met_id = urlsplit(met_url).path.rstrip("/").rsplit("/", 1)[-1]
    wiki_id = article.get("wikidata_id")
    if article["status"] == "matched_by_title" and met_id and wiki_id:
        article["status"] = "verified_wikidata" if met_id == wiki_id else "wikidata_mismatch"
    return article


def main():
    records = []
    artists = {}
    with requests.Session() as session:
        session.headers.update(HEADERS)
        try:
            wiki_lookup(session, "Ukiyo-e")
        except (APIError, KeyError, TypeError) as error:
            print(f"Wikipedia overview lookup failed: {error}", file=sys.stderr)

        for index, object_id in enumerate(OBJECT_IDS):
            if index:
                time.sleep(1)
            try:
                item = get_json(session, f"{MET_API}/{object_id}", f"Met Collection API — {object_id}")
                if item.get("objectID") != object_id:
                    raise APIError(f"The Met did not return object {object_id}")
            except APIError as error:
                print(error, file=sys.stderr)
                continue

            record = {key: item.get(key) for key in OBJECT_FIELDS}
            artist = (record.get("artistDisplayName") or "").strip()
            if not artist:
                record["wikipedia_artist"] = {"status": "missing_artist_name"}
            else:
                # Use the artist name returned by The Met as the Wikipedia title query.
                if artist not in artists:
                    try:
                        artists[artist] = wiki_lookup(session, artist)
                    except (APIError, KeyError, TypeError) as error:
                        print(f"Wikipedia lookup for {artist} failed: {error}", file=sys.stderr)
                        artists[artist] = {"status": "lookup_failed", "lookup_title": artist}
                record["wikipedia_artist"] = compare_artist(record, artists[artist])
            records.append(record)

    if not records:
        print("No Met objects retrieved; previous output was left alone.", file=sys.stderr)
        return 1
    OUTPUT.write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nSaved {len(records)} Met object records to {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
