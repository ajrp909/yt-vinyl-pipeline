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

def test_get_video_ids_paginated(mocker):
    mock_youtube = mocker.Mock()
    mock_youtube.playlistItems().list().execute.side_effect = [
    {   "nextPageToken": "fake_token",
        "items" : [
            {"contentDetails": {"videoId": "video001"}},
            {"contentDetails": {"videoId": "video002"}},
            {"contentDetails": {"videoId": "video003"}},
            {"contentDetails": {"videoId": "video004"}},
            {"contentDetails": {"videoId": "video005"}},
            {"contentDetails": {"videoId": "video006"}},
            {"contentDetails": {"videoId": "video007"}},
            {"contentDetails": {"videoId": "video008"}},
            {"contentDetails": {"videoId": "video009"}},
            {"contentDetails": {"videoId": "video010"}},
            {"contentDetails": {"videoId": "video011"}},
            {"contentDetails": {"videoId": "video012"}},
            {"contentDetails": {"videoId": "video013"}},
            {"contentDetails": {"videoId": "video014"}},
            {"contentDetails": {"videoId": "video015"}},
            {"contentDetails": {"videoId": "video016"}},
            {"contentDetails": {"videoId": "video017"}},
            {"contentDetails": {"videoId": "video018"}},
            {"contentDetails": {"videoId": "video019"}},
            {"contentDetails": {"videoId": "video020"}},
            {"contentDetails": {"videoId": "video021"}},
            {"contentDetails": {"videoId": "video022"}},
            {"contentDetails": {"videoId": "video023"}},
            {"contentDetails": {"videoId": "video024"}},
            {"contentDetails": {"videoId": "video025"}},
            {"contentDetails": {"videoId": "video026"}},
            {"contentDetails": {"videoId": "video027"}},
            {"contentDetails": {"videoId": "video028"}},
            {"contentDetails": {"videoId": "video029"}},
            {"contentDetails": {"videoId": "video030"}},
            {"contentDetails": {"videoId": "video031"}},
            {"contentDetails": {"videoId": "video032"}},
            {"contentDetails": {"videoId": "video033"}},
            {"contentDetails": {"videoId": "video034"}},
            {"contentDetails": {"videoId": "video035"}},
            {"contentDetails": {"videoId": "video036"}},
            {"contentDetails": {"videoId": "video037"}},
            {"contentDetails": {"videoId": "video038"}},
            {"contentDetails": {"videoId": "video039"}},
            {"contentDetails": {"videoId": "video040"}},
            {"contentDetails": {"videoId": "video041"}},
            {"contentDetails": {"videoId": "video042"}},
            {"contentDetails": {"videoId": "video043"}},
            {"contentDetails": {"videoId": "video044"}},
            {"contentDetails": {"videoId": "video045"}},
            {"contentDetails": {"videoId": "video046"}},
            {"contentDetails": {"videoId": "video047"}},
            {"contentDetails": {"videoId": "video048"}},
            {"contentDetails": {"videoId": "video049"}},
            {"contentDetails": {"videoId": "video050"}},
        ]
    },
    {
        "items" : [
            {"contentDetails": {"videoId": "video051"}},
            {"contentDetails": {"videoId": "video052"}},
        ]
    }
    ]
    result = get_video_ids("fake_playlist_id", mock_youtube)
    assert result == ["video001", "video002", "video003", "video004", "video005", "video006", "video007", "video008", "video009", "video010", "video011", "video012", "video013", "video014", "video015", "video016", "video017", "video018", "video019", "video020", "video021", "video022", "video023", "video024", "video025", "video026", "video027", "video028", "video029", "video030", "video031", "video032", "video033", "video034", "video035", "video036", "video037", "video038", "video039", "video040", "video041", "video042", "video043", "video044", "video045", "video046", "video047", "video048", "video049", "video050", "video051", "video052"]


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
