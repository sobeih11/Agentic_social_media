import os
import json
from dotenv import load_dotenv
from youtube_tools import YouTubeTools

# 1. تحميل الإعدادات والمفتاح
load_dotenv()
API_KEY = os.getenv("YOUTUBE_API_KEY")

if not API_KEY:
    print("❌ Error: Please set YOUTUBE_API_KEY in your .env file.")
    exit()

# 2. تجهيز الأداة
yt_tools = YouTubeTools(api_key=API_KEY)

# 3. بيانات الفيديو (المدخلات الثابتة للتجربة)
target_video = {
    "video_id": "-LQ54LDZg8Q",
    "title": "ملف اليمن يشعل حربا إعلامية بين السعودية والإمارات"
}

print(f"--- Testing Comments Fetching ---")
print(f"🎥 Target Video: {target_video['title']}")
print(f"🆔 Video ID: {target_video['video_id']}")


comments = yt_tools.get_video_comments(
    video_id=target_video['video_id'], 
    max_comments=20
)


if isinstance(comments, list):
    print(f"✅ Success! Fetched {len(comments)} comments.")
    

    output_filename = "test_single_video_comments.json"
    with open(output_filename, "w", encoding="utf-8") as f:
        json.dump(comments, f, ensure_ascii=False, indent=4)
    
    print(f"💾 Saved to: {output_filename}")
    

    if len(comments) > 0:
        print("\n--- Sample Comment ---")
        print(f"👤 Author: {comments[0]['author']}")
        print(f"💬 Text: {comments[0]['text']}")
        print(f"❤️ Likes: {comments[0]['likes']}")

elif isinstance(comments, dict) and "error" in comments:
    print(f"❌ Error from API: {comments['error']}")

else:
    print("❌ Unknown error occurred.")