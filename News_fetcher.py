"""
News Fetcher - Fetch news from NewsAPI and save descriptions
Usage: python News_fetcher.py --query "search term" --count 20
"""

import os
import sys
import requests
from datetime import datetime
from pathlib import Path
import argparse

# Try to load python-dotenv
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent / '.env'
    load_dotenv(dotenv_path=env_path)
except ImportError:
    pass


def get_api_key():
    """Securely retrieve API key from environment variables."""
    api_key = os.getenv('NEWSAPI_KEY')
    
    if not api_key:
        raise ValueError("NEWSAPI_KEY not found in .env file")
    
    if api_key in ['your_api_key_here', 'YOUR_API_KEY', 'REPLACE_ME', '']:
        raise ValueError("API key appears to be a placeholder")
    
    return api_key


def fetch_everything(query, page_size=20):
    """Search through millions of articles."""
    BASE_URL = "https://newsapi.org/v2"
    API_KEY = get_api_key()
    
    endpoint = f"{BASE_URL}/everything"
    
    params = {
        "apiKey": API_KEY,
        "q": query,
        "sortBy": "relevancy",
        "pageSize": page_size,
        "language": "en"
    }
    
    try:
        response = requests.get(endpoint, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching news: {e}", file=sys.stderr)
        return None


def save_descriptions_to_file(data, query):
    """Save all descriptions to a text file (only descriptions, no metadata)."""
    if not data or data.get("status") != "ok":
        print("No articles found.", file=sys.stderr)
        return 0
    
    articles = data.get("articles", [])
    
    # Generate filename
    safe_query = "".join(c if c.isalnum() or c in [' ', '-', '_'] else '_' for c in query)
    safe_query = safe_query.strip().replace(' ', '_')[:30]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"descriptions_{safe_query}_{timestamp}.txt"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        count = 0
        for article in articles:
            description = article.get('description')
            if description:
                f.write(description + "\n\n")
                count += 1
    
    print(f"SAVED_TO:{output_file}")
    print(f"COUNT:{count}")
    return count


def main():
    """Main function with command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Fetch news articles and save descriptions",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "--query", "-q",
        type=str,
        default="technology",
        help="Search query (default: technology)"
    )
    parser.add_argument(
        "--count", "-c",
        type=int,
        default=20,
        help="Number of articles to fetch (default: 20)"
    )
    
    args = parser.parse_args()
    
    try:
        API_KEY = get_api_key()
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    data = fetch_everything(args.query, args.count)
    
    if data and data.get("status") == "ok":
        total = data.get("totalResults", 0)
        count = save_descriptions_to_file(data, args.query)
        print(f"Found {total} articles, saved {count} descriptions")
        sys.exit(0)
    else:
        print("Error: Failed to fetch news", file=sys.stderr)
        if data and data.get("message"):
            print(f"API Message: {data.get('message')}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
