from yt_vinyl.ingestion.youtube import (
    youtube_client_object,
    get_video_ids,
    get_video_descriptions,
    get_raw_video,
)


def test_youtube_client_object(mocker):
    mock_build = mocker.patch("yt_vinyl.ingestion.youtube.build")
    youtube_client_object("fake_api_key")
    mock_build.assert_called_once_with("youtube", "v3", developerKey="fake_api_key")


def test_get_video_ids(mocker):
    mock_youtube = mocker.Mock()
    mock_youtube.playlistItems().list().execute.return_value = {
        "items": [
            {"contentDetails": {"videoId": "abc123"}},
            {"contentDetails": {"videoId": "def456"}},
        ]
    }
    result = get_video_ids("fake_playlist_id", mock_youtube)
    assert result == ["abc123", "def456"]


def test_get_video_description(mocker):
    mock_youtube = mocker.Mock()
    mock_youtube.videos().list().execute.return_value = {
        "items": [{"snippet": {"title": "A title", "description": "A Description"}}]
    }
    result = get_video_descriptions("fake_video_id", mock_youtube)
    assert result == {"title": "A title", "description": "A Description"}


items_list_50_ans = []

for i in range(50):
    if i + 1 < 10:
        items_list_50_ans.append(f"video00{i + 1}")
    else:
        items_list_50_ans.append(f"video0{i + 1}")

items_list_50 = [
    {"contentDetails": {"videoId": f"{video}"}} for video in items_list_50_ans
]


def test_get_video_ids_paginated(mocker):
    mock_youtube = mocker.Mock()
    mock_youtube.playlistItems().list().execute.side_effect = [
        {"nextPageToken": "fake_token", "items": items_list_50},
        {
            "items": [
                {"contentDetails": {"videoId": "video051"}},
                {"contentDetails": {"videoId": "video052"}},
            ]
        },
    ]
    result = get_video_ids("fake_playlist_id", mock_youtube)
    test_result = items_list_50_ans[:]
    test_result.append("video051")
    test_result.append("video052")
    assert result == test_result


def test_get_video_ids_modifier(mocker):
    mock_youtube = mocker.Mock()
    mock_youtube.playlistItems().list().execute.return_value = {
        "items": [
            {"contentDetails": {"videoId": "abc123"}},
            {"contentDetails": {"videoId": "def456"}},
        ]
    }
    get_video_ids("fake_video_id", mock_youtube)
    result2 = get_video_ids("fake_video_id", mock_youtube)
    assert result2 == ["abc123", "def456"]


def test_get_raw_video(mocker):
    mock_youtube = mocker.Mock()
    mock_youtube.videos().list().execute.return_value = {
        "kind": "youtube#videoListResponse",
        "etag": "fake_etag",
        "items": [
            {
                "kind": "youtube#video",
                "etag": "fake_video_etag",
                "id": "fake_video_id",
                "snippet": {
                    "title": "A fake title",
                    "description": "A fake description",
                    "publishedAt": "2024-01-01T00:00:00Z",
                    "channelId": "fake_channel_id",
                    "channelTitle": "Fake Channel",
                },
            }
        ],
        "pageInfo": {"totalResults": 1, "resultsPerPage": 1},
    }
    result = get_raw_video("fake_video_id", mock_youtube)
    assert result == {
        "id": "fake_video_id",
        "snippet": {
            "title": "A fake title",
            "description": "A fake description",
            "publishedAt": "2024-01-01T00:00:00Z",
            "channelId": "fake_channel_id",
            "channelTitle": "Fake Channel",
        },
    }
