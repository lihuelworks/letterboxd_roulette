#!/usr/bin/env python3
"""
Letterboxd Watchlist Scraper & Random Picker
Scrapes a user's public Letterboxd watchlist and saves to JSON, then picks a random movie.
"""

import argparse
import json
import random
import re
import sys
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup


def extract_username_from_url(url_or_username):
    """Extract username from URL or return as-is if it's already a username."""
    if url_or_username.startswith("http://") or url_or_username.startswith("https://"):
        # Parse URL to extract username
        parsed = urlparse(url_or_username)
        path_parts = [p for p in parsed.path.split("/") if p]
        if path_parts:
            return path_parts[0]
        raise ValueError(f"Could not extract username from URL: {url_or_username}")
    return url_or_username


def scrape_watchlist_page(url, session):
    """Scrape a single page of the watchlist and return movie data."""
    print(f"Fetching: {url}")
    response = session.get(url)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    movies = []

    # Find all movie poster containers
    # Letterboxd uses <div class="react-component"> with data attributes for each movie
    poster_items = soup.find_all("div", class_="react-component")

    for item in poster_items:
        try:
            # Get data attributes from the react-component div
            film_slug = item.get("data-item-slug")
            full_name = item.get("data-item-name")  # e.g., "The Matrix (1999)"

            if not film_slug:
                continue

            # Extract title and year from full_name
            # Format is typically "Title (Year)" or just "Title"
            title = full_name or "Unknown"
            year = "Unknown"

            if full_name:
                # Try to extract year from parentheses at the end
                match = re.search(r"\((\d{4})\)\s*$", full_name)
                if match:
                    year = match.group(1)
                    title = full_name[: match.start()].strip()

            movie_url = f"https://letterboxd.com/film/{film_slug}/"

            movies.append(
                {
                    "title": title,
                    "year": year,
                    "slug": film_slug,
                    "url": movie_url,
                }
            )

        except Exception as e:
            print(f"Warning: Failed to parse movie item: {e}")
            continue

    return movies


def scrape_full_watchlist(username):
    """Scrape all pages of a user's watchlist."""
    base_url = f"https://letterboxd.com/{username}/watchlist/"
    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
    )

    all_movies = []
    page = 1

    while True:
        # First page is /watchlist/, subsequent pages are /watchlist/page/2/, etc.
        if page == 1:
            url = base_url
        else:
            url = f"{base_url}page/{page}/"

        try:
            movies = scrape_watchlist_page(url, session)

            if not movies:
                # No movies found on this page, we've reached the end
                break

            all_movies.extend(movies)
            print(
                f"  → Found {len(movies)} movies on page {page} (total: {len(all_movies)})"
            )

            # Check if there's a next page
            response = session.get(url)
            soup = BeautifulSoup(response.text, "html.parser")
            next_link = soup.find("a", class_="next")

            if not next_link:
                # No "next" button, we're on the last page
                break

            page += 1

        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                # Page doesn't exist, we've reached the end
                break
            raise

    return all_movies


def save_watchlist(movies, username, output_dir="."):
    """Save watchlist to JSON file."""
    output_path = Path(output_dir) / f"{username}_watchlist.json"

    data = {
        "username": username,
        "scraped_at": None,  # Could add timestamp if needed
        "count": len(movies),
        "movies": movies,
    }

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"\n✅ Saved {len(movies)} movies to: {output_path}")
    return output_path


def load_watchlist(username, output_dir="."):
    """Load watchlist from JSON file."""
    json_path = Path(output_dir) / f"{username}_watchlist.json"

    if not json_path.exists():
        return None

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data


def pick_random_movie(movies_data):
    """Pick a random movie from the watchlist."""
    movies = movies_data.get("movies", [])

    if not movies:
        print("❌ No movies in watchlist!")
        return None

    movie = random.choice(movies)

    print("\n🎬 Random movie from watchlist:")
    print(f"   Title: {movie['title']} ({movie['year']})")
    print(f"   URL: {movie['url']}")

    return movie


def main():
    parser = argparse.ArgumentParser(
        description="Letterboxd Watchlist Scraper & Random Picker"
    )
    parser.add_argument("user", help="Letterboxd username or watchlist URL")
    parser.add_argument(
        "--download",
        action="store_true",
        help="Download/update the watchlist (scrapes from Letterboxd)",
    )
    parser.add_argument(
        "--pick", action="store_true", help="Pick a random movie from the watchlist"
    )
    parser.add_argument(
        "--output-dir",
        default=".",
        help="Directory to save/load JSON files (default: current directory)",
    )

    args = parser.parse_args()

    # Extract username from URL if needed
    username = extract_username_from_url(args.user)
    print(f"📽️  Letterboxd user: {username}")

    # If neither flag is set, do both
    if not args.download and not args.pick:
        args.download = True
        args.pick = True

    watchlist_data = None

    if args.download:
        print("\n📥 Downloading watchlist...")
        movies = scrape_full_watchlist(username)
        save_watchlist(movies, username, args.output_dir)
        watchlist_data = {"username": username, "count": len(movies), "movies": movies}

    if args.pick:
        if not watchlist_data:
            print("\n📂 Loading existing watchlist...")
            watchlist_data = load_watchlist(username, args.output_dir)

            if not watchlist_data:
                print(f"❌ No watchlist found for '{username}' in {args.output_dir}")
                print("   Run with --download to fetch it first.")
                sys.exit(1)

            print(f"   Loaded {watchlist_data['count']} movies")

        pick_random_movie(watchlist_data)


if __name__ == "__main__":
    main()
