from dotenv import load_dotenv
load_dotenv()
from youtube_transcript_api import YouTubeTranscriptApi

youtube_transcript_api = YouTubeTranscriptApi()
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage


def get_video_id(url: str) -> str:
    """Extract video ID from YouTube URL."""
    if "v=" in url:
        return url.split("v=")[1].split("&")[0]
    elif "youtu.be/" in url:
        return url.split("youtu.be/")[1].split("?")[0]
    elif "/shorts/" in url:
        return url.split("/shorts/")[1].split("?")[0]
    raise ValueError(f"Could not extract video ID from URL: {url}")


def get_transcript(video_id: str) -> str:
    transcript = youtube_transcript_api.fetch(video_id)
    return " ".join([t.text for t in transcript])


def summarize(transcript: str) -> str:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    response = llm.invoke([HumanMessage(content=f"Summarize this YouTube video transcript:\n\n{transcript[:8000]}")])
    return response.content


if __name__ == "__main__":
    url = input("Enter YouTube URL: ").strip()
    video_id = get_video_id(url)
    print("Fetching transcript...")
    transcript = get_transcript(video_id)
    print("Summarizing...")
    summary = summarize(transcript)
    print(f"\nSummary:\n{summary}")
