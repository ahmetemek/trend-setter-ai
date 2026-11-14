import os
import time
import json
from pydantic import BaseModel, Field
from scenedetect import open_video, SceneManager
from scenedetect.detectors import ContentDetector
from google import genai
from google.genai import types
from supabase import create_client, Client

class MontageAnalysis(BaseModel):
    hook_type: str = Field(description="İlk 3 saniyedeki kanca türü (örn: Hızlı Zoom, Şok Soru, Öncesi/Sonrası)")
    editing_style: str = Field(description="Genel kurgu stili (örn: Jump-Cut, Hızlandırılmış Akış, Ekran Bölme)")
    montage_blueprint: list[str] = Field(description="Saniye saniye kurgu dökümü ['0-2 sn: ...', '2-5 sn: ...']")
    summary_text: str = Field(description="AI Asistanın kullanabileceği özet kurgu stratejisi")

def extract_technical_cuts(video_path: str) -> dict:
    video = open_video(video_path)
    scene_manager = SceneManager()
    scene_manager.add_detector(ContentDetector(threshold=27.0))
    scene_manager.detect_scenes(video)
    scene_list = scene_manager.get_scene_list()

    total_duration = video.duration.get_seconds()
    total_cuts = len(scene_list)
    avg_scene_duration = round(total_duration / max(total_cuts, 1), 2)
    first_3s_cuts = sum(1 for scene in scene_list if scene[0].get_seconds() <= 3.0)

    return {
        "total_cuts": total_cuts,
        "avg_scene_duration": avg_scene_duration,
        "first_3s_cuts": first_3s_cuts
    }

def analyze_and_save_video(
    video_path: str,
    platform: str,
    niche: str,
    title: str,
    views: int,
    outlier_score: float
):
    tech_metrics = extract_technical_cuts(video_path)

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    uploaded_file = client.files.upload(file=video_path)
    
    while uploaded_file.state.name == "PROCESSING":
        time.sleep(2)
        uploaded_file = client.files.get(name=uploaded_file.name)

    prompt = (
        f"Bu viral {platform} videosunu bir kurgu yönetmeni gözüyle analiz et. "
        f"Teknik veriler: Toplam {tech_metrics['total_cuts']} kesme, ortalama sahne süresi "
        f"{tech_metrics['avg_scene_duration']} sn. İlk 3 saniyedeki kancayı ve saniye saniye kurgu planını çıkar."
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[uploaded_file, prompt],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=MontageAnalysis,
            temperature=0.2
        )
    )
    
    client.files.delete(name=uploaded_file.name)
    ai_data = json.loads(response.text)

    supabase: Client = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_KEY"])
    record = {
        "platform": platform,
        "niche": niche,
        "video_title": title,
        "views": views,
        "outlier_score": outlier_score,
        "total_cuts": tech_metrics["total_cuts"],
        "avg_scene_duration": tech_metrics["avg_scene_duration"],
        "first_3s_cuts": tech_metrics["first_3s_cuts"],
        "hook_type": ai_data["hook_type"],
        "editing_style": ai_data["editing_style"],
        "montage_blueprint": ai_data["montage_blueprint"],
        "summary_text": ai_data["summary_text"]
    }
    supabase.table("trend_videos").insert(record).execute()
    print(f"Başarıyla analiz edildi ve Supabase'e kaydedildi: {title}")
