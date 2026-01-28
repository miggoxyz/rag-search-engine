from .search_utils import DEFAULT_SEARCH_LIMIT, load_movies
from itertools import islice


def search_command(query: str, limit: int = DEFAULT_SEARCH_LIMIT) -> list[dict]:
    movies = load_movies()
    matches = filter(lambda m: query.lower() in m["title"].lower(), movies)
    return list(islice(matches, limit))
