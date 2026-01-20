import os
import json
from dotenv import load_dotenv
from youtube_tools import YouTubeTools


load_dotenv()
API_KEY = os.getenv("YOUTUBE_API_KEY")

if not API_KEY:
    print("Error: Please set YOUTUBE_API_KEY in your .env file.")
    exit()


yt_tools = YouTubeTools(api_key=API_KEY)


print("1. Searching for Saudi News...")


query = "خلاف السعودية الامارات اليمن"
videos = yt_tools.search_videos(query=query, region_code="SA", max_results=10, published_after_days=7)

output_file_search = "saudi_search_results.json"
with open(output_file_search, "w", encoding="utf-8") as f:
    json.dump(videos, f, ensure_ascii=False, indent=4)

print(f"✅ Search results saved to: {output_file_search}")



if videos and isinstance(videos, list) and len(videos) > 0:
    first_video = videos[0]
    video_id = first_video['video_id']
    video_title = first_video['title']
    
    print(f"\n2. Fetching comments for: {video_title}...")
    
    comments = yt_tools.get_video_comments(video_id=video_id, max_comments=10)
    

    output_file_comments = "saudi_comments_results.json"
    with open(output_file_comments, "w", encoding="utf-8") as f:
        json.dump(comments, f, ensure_ascii=False, indent=4)
        
    print(f"✅ Comments saved to: {output_file_comments}")

else:
    print("❌ No videos found or an error occurred.")

print("\nDone! Check your folder for the .json files.")