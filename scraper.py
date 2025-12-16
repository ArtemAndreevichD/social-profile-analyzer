from config import get_apify_client
from utils import safe_call

def fetch_facebook_profile_and_posts(username: str):
    client = get_apify_client()
    profile = {}
    posts = []

    # Profile
    try:
        run_input = {"pages": [f"https://www.facebook.com/{username}/"], "language": "en-US"}
        dataset_id = safe_call(client.actor("oJ48ceKNY7ueGPGL0").call, run_input=run_input)["defaultDatasetId"]
        items = list(client.dataset(dataset_id).iterate_items())
        if items:
            item = items[0]
            profile = {
                "title": item.get("title"),
                "intro": item.get("intro"),
                "category": item.get("category"),
                "categories": item.get("categories", [])
            }
    except Exception as e:
        raise RuntimeError(f"FB profile failed: {str(e)}")

    # Posts
    try:
        run_input = {"startUrls": [{"url": f"https://www.facebook.com/{username}"}], "resultsLimit": 10}
        dataset_id = safe_call(client.actor("KoJrdxJCTtpon81KY").call, run_input=run_input)["defaultDatasetId"]
        items = list(client.dataset(dataset_id).iterate_items())
        posts = [it.get("text") or it.get("caption") or "" for it in items if (it.get("text") or it.get("caption"))]
    except Exception as e:
        raise RuntimeError(f"FB posts failed: {str(e)}")

    return profile, posts

def fetch_instagram_profile_and_posts(username: str):
    client = get_apify_client()
    profile = {}
    posts = []

    # Profile
    try:
        run_input = {"usernames": [username], "includeAboutSection": True}
        dataset_id = safe_call(client.actor("dSCLg0C3YEZ83HzYX").call, run_input=run_input)["defaultDatasetId"]
        items = list(client.dataset(dataset_id).iterate_items())
        if items:
            it = items[0]
            profile = {
                "username": it.get("username"),
                "fullName": it.get("fullName"),
                "biography": it.get("biography"),
                "businessCategoryName": it.get("businessCategoryName")
            }
    except Exception as e:
        raise RuntimeError(f"IG profile failed: {str(e)}")

    # Posts
    try:
        run_input = {"directUrls": [f"https://www.instagram.com/{username}/"], "resultsType": "posts", "resultsLimit": 5}
        dataset_id = safe_call(client.actor("shu8hvrXbJbY3Eb9W").call, run_input=run_input)["defaultDatasetId"]
        items = list(client.dataset(dataset_id).iterate_items())
        posts = [it.get("caption") or it.get("text") or "" for it in items if (it.get("caption") or it.get("text"))]
    except Exception as e:
        raise RuntimeError(f"IG posts failed: {str(e)}")

    return profile, posts