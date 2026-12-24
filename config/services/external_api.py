import requests
from django.conf import settings

def get_external_posts(user_id=1):
    params = {
        "userId": user_id
    }

    try:
        response = requests.get(
            settings.EXTERNAL_API_URL,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        posts = response.json()

        if not isinstance(posts, list):
            raise ValueError("Unexpected API response format.")

        required_fields = ["userId", "id", "title", "body"]

        for post in posts:
            if not all(field in post for field in required_fields):
                raise ValueError("API response is missing required fields.")

        return posts

    except requests.exceptions.Timeout:
        raise Exception("External API request timed out.")

    except requests.exceptions.ConnectionError:
        raise Exception("Unable to connect to the external API.")

    except requests.exceptions.HTTPError:
        raise Exception("External API returned an HTTP error.")