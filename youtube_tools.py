import os
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from datetime import datetime, timedelta

class YouTubeTools:
    def __init__(self, api_key: str):
        self.youtube = build('youtube', 'v3', developerKey=api_key)

    def search_videos(self, query: str, region_code: str = "EG", max_results: int = 5, published_after_days: int = 7):


        date_limit = (datetime.utcnow() - timedelta(days=published_after_days)).isoformat("T") + "Z"
        
        try:
            request = self.youtube.search().list(
                part="snippet",
                q=query,
                type="video",
                regionCode=region_code,
                publishedAfter=date_limit,
                maxResults=max_results,
                relevanceLanguage="ar",  
                order="date" 
            )
            response = request.execute()

            results = []
            for item in response.get('items', []):
                video_data = {
                    "video_id": item['id']['videoId'],
                    "title": item['snippet']['title'],
                    "description": item['snippet']['description'],
                    "channel": item['snippet']['channelTitle'],
                    "publish_time": item['snippet']['publishedAt'],
                    "url": f"https://www.youtube.com/watch?v={item['id']['videoId']}"
                }
                results.append(video_data)
            
            return results

        except HttpError as e:
            return {"error": f"An HTTP error {e.resp.status} occurred: {e.content}"}

    def get_video_comments(self, video_id: str, max_comments: int = 20):

        try:
            request = self.youtube.commentThreads().list(
                part="snippet",
                videoId=video_id,
                maxResults=max_comments,
                textFormat="plainText",
                order="relevance" 
            )
            response = request.execute()

            comments = []
            for item in response.get('items', []):
                comment = item['snippet']['topLevelComment']['snippet']
                comments.append({
                    "author": comment['authorDisplayName'],
                    "text": comment['textDisplay'],
                    "likes": comment['likeCount'],
                    "published_at": comment['publishedAt']
                })
            
            return comments

        except HttpError as e:

            if e.resp.status == 403: 
                return {"error": "Comments are disabled for this video."}
            return {"error": f"An HTTP error {e.resp.status} occurred."}