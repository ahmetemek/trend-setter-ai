import os
import streamlit as st
import pandas as pd
import plotly.express as px
from supabase import create_client, Client
from google import genai

st.set_page_config(page_title="TrendPulse AI | Kurgu & Trend Radar", layout="wide")

@st.cache_resource
def init_clients():
    url = os.environ["SUPABASE_URL"].strip().rstrip("/")
    key = os.environ["SUPABASE_KEY"].strip()
    sb: Client = create_client(url, key)
    ai = genai.Client(api_key=os.environ["GEMINI_API_KEY"].strip())
    return sb, ai

supabase, gemini_client = init_clients()

st.title("TrendPulse AI — Kurgu & Viral Trend Analiz Platformu")
st.caption("TikTok ve Instagram Reels videolarındaki gizli montaj ritimlerini ve erken trendleri yakalayın.")

response = supabase.table("trend_videos").select("*").order("outlier_score", desc=True).limit(100).execute()
df = pd.DataFrame(response.data)

if df.empty:
    st.warning("Veritabanında henüz analiz edilmiş video yok. Google Colab üzerinden ilk analizleri gönderin.")
    st.stop()

with st.sidebar:
    st.header("Filtreler")
    selected_platform = st.multiselect("Platform", df["platform"].unique(), default=df["platform"].unique())
    selected_niche = st.multiselect("Niş / Kategori", df["niche"].unique(), default=df["niche"].unique())

filtered_df = df[(df["platform"].isin(selected_platform)) & (df["niche"].isin(selected_niche))]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Analiz Edilen Viral Video", len(filtered_df))
col2.metric("Ort. Sahne Süresi (Pacing)", f"{filtered_df['avg_scene_duration'].mean():.2f} sn")
col3.metric("İlk 3 Sn Ort. Kesme", f"{filtered_df['first_3s_cuts'].mean():.1f} cut")
col4.metric("En Yüksek Outlier Çarpanı", f"{filtered_df['outlier_score'].max():.1f}x")

st.divider()

tab1, tab2 = st.tabs(["Montaj & Trend Radarı", "AI Kurgu & Senaryo Asistanı"])

with tab1:
    c1, c2 = st.columns([1.2, 1])
    with c1:
        st.subheader("Kurgu Hızı vs. Viralite (Outlier Skoru)")
        fig = px.scatter(
            filtered_df,
            x="avg_scene_duration",
            y="outlier_score",
            color="platform",
            size="views",
            hover_data=["video_title", "hook_type", "editing_style"],
            labels={"avg_scene_duration": "Ortalama Sahne Süresi (sn)", "outlier_score": "Viralite Çarpanı"}
        )
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.subheader("En Çok Kazandıran Kanca (Hook) Türleri")
        hook_counts = filtered_df["hook_type"].value_counts().reset_index()
        fig_bar = px.bar(hook_counts, x="count", y="hook_type", orientation="h", labels={"count": "Video Sayısı", "hook_type": "Kanca Türü"})
        st.plotly_chart(fig_bar, use_container_width=True)

    st.subheader("Saniye Saniye Montaj Reçeteleri")
    for _, row in filtered_df.head(5).iterrows():
        with st.expander(f"[{row['platform'].upper()}] {row['video_title']} — Outlier: {row['outlier_score']}x | İlk 3 Sn: {row['first_3s_cuts']} Kesme"):
            st.write(f"**Kurgu Stili:** {row['editing_style']} | **Kanca:** {row['hook_type']}")
            for step in row["montage_blueprint"]:
                st.markdown(f"- {step}")

with tab2:
    st.subheader("Veritabanı Destekli AI Kurgu Yönetmeni")
    st.info("Asistan, veritabanındaki güncel montaj kesme hızlarını ve hook şablonlarını referans alarak size özel senaryo yazar.")
    
    user_query = st.text_area("Ne tür bir video çekmek istiyorsunuz?", placeholder="Örn: Yapay zeka araçlarını tanıtan 30 saniyelik bir Reels videosu çekeceğim. Bu haftanın en yüksek outlier skorlu kurgu yapısına göre bana saniye saniye senaryo ve montaj planı çıkar.")
    
    if st.button("Trendlere Göre Kurgu Planı Oluştur", type="primary") and user_query:
        top_patterns = filtered_df.head(5)[["platform", "niche", "avg_scene_duration", "first_3s_cuts", "hook_type", "editing_style", "montage_blueprint"]].to_dict(orient="records")
        
        system_prompt = f"""
        Sen viral kısa video (TikTok & Reels) kurgu yönetmenisin. Aşağıda veritabanımızdan çekilen 
        en güncel ve en yüksek performanslı montaj analizleri yer alıyor:
        {top_patterns}
        
        Kullanıcının isteğine göre bu gerçek verilerdeki kesme hızlarını (pacing) ve kanca (hook) 
        tekniklerini kullanarak saniye saniye çekim ve montaj planı oluştur.
        """
        with st.spinner("Güncel trend verileri taranıyor ve kurgu planı hazırlanıyor..."):
            ai_res = gemini_client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[system_prompt, user_query]
            )
            st.markdown(ai_res.text)
