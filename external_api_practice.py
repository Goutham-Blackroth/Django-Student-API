from config.services.external_api import get_external_posts

try:
    posts = get_external_posts(user_id=1)

    print("External API service is working!")
    print("Total Posts:", len(posts))
    print("First Post Title:", posts[0]["title"])

except Exception as error:
    print("Error:", error)