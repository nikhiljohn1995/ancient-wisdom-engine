import requests
from ..config import (
    META_GRAPH_API_VERSION,
    META_ACCESS_TOKEN,
    INSTAGRAM_USER_ID,
    INSTAGRAM_PUBLISH_ENABLED,
    PUBLIC_BASE_URL,
)


class InstagramPublisher:
    def publish(self, image_path, caption):
        if not INSTAGRAM_PUBLISH_ENABLED:
            print("Dry run: Instagram publishing disabled")
            return "dry-run"

        image_url = f"{PUBLIC_BASE_URL}/{image_path}"

        create_url = f"https://graph.facebook.com/{META_GRAPH_API_VERSION}/{INSTAGRAM_USER_ID}/media"

        r = requests.post(
            create_url,
            data={
                "image_url": image_url,
                "caption": caption,
                "access_token": META_ACCESS_TOKEN,
            },
        )

        creation_id = r.json().get("id")

        publish_url = f"https://graph.facebook.com/{META_GRAPH_API_VERSION}/{INSTAGRAM_USER_ID}/media_publish"

        r2 = requests.post(
            publish_url,
            data={
                "creation_id": creation_id,
                "access_token": META_ACCESS_TOKEN,
            },
        )

        return r2.json()