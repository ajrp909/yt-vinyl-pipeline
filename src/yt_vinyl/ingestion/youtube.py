from googleapiclient.discovery import Resource, build

from loguru import logger


def youtube_client_object(api_key: str) -> Resource:
    return build("youtube", "v3", developerKey=api_key)


def get_video_ids(playlist_id: str, youtube_object: Resource) -> list:

    def video_ids_modifier(
        video_object: Resource, video_ids: list | None = None
    ) -> list:
        if video_ids is None:
            video_ids = []
        for item in video_object["items"]:
            video_ids.append(item["contentDetails"]["videoId"])
        return video_ids

    video_object = (
        youtube_object.playlistItems()
        .list(part="contentDetails", playlistId=playlist_id, maxResults=50)
        .execute()
    )

    video_ids = video_ids_modifier(video_object)

    next_page_token = video_object.get("nextPageToken")

    while next_page_token:
        logger.debug(f"fetching next page with {next_page_token}")

        video_object = (
            youtube_object.playlistItems()
            .list(
                part="contentDetails",
                playlistId=playlist_id,
                maxResults=50,
                pageToken=next_page_token,
            )
            .execute()
        )

        video_ids_modifier(video_object, video_ids)

        next_page_token = video_object.get("nextPageToken")

    logger.debug(f"returned {len(video_ids)} video_ids from {playlist_id}")

    return video_ids


def get_video_descriptions(video_id: str, youtube_object: Resource) -> dict:
    video_object = youtube_object.videos().list(part="snippet", id=video_id).execute()
    snippet = video_object["items"][0]["snippet"]
    title = snippet["title"]
    description = snippet["description"]
    return {"title": title, "description": description}


def get_raw_video(video_id: str, youtube_object: Resource) -> dict:
    video_object = youtube_object.videos().list(part="snippet", id=video_id).execute()
    item = video_object["items"][0]
    return {"id": item["id"], "snippet": item["snippet"]}
