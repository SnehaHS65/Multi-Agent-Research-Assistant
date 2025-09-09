# ui.py
import requests
import gradio as gr

API_URL = "http://127.0.0.1:8000/run-research"

def _pick(d: dict, needle: str) -> str:
    """Find a value in dict whose key contains the needle (case-insensitive)."""
    if not isinstance(d, dict):
        return ""
    needle = needle.lower()
    for k, v in d.items():
        if needle in str(k).lower():
            return v or ""
    return ""

def run_pipeline(topic: str):
    topic = (topic or "").strip()
    if not topic:
        return "Please enter a topic.", "", "", ""

    try:
        resp = requests.post(API_URL, json={"topic": topic}, timeout=600)
        resp.raise_for_status()
        data = resp.json()
    except requests.RequestException as e:
        err = f"❌ API error: {e}"
        return err, "", "", ""

    final_post = data.get("final_blog_post", "") or "No final article returned."
    inter = data.get("intermediate", {}) or {}

    brief = _pick(inter, "researcher")   # Task 1
    insights = _pick(inter, "analyst")   # Task 2
    outline = _pick(inter, "synthesizer")# Task 3
    # If your Writer task output is also captured, you could fetch it via _pick(inter, "writer")

    return final_post, brief, insights, outline


with gr.Blocks(title="Multi-Agent Research Assistant") as demo:
    gr.Markdown("# 🧪 Multi-Agent Research Assistant\nEnter a topic, get a concise article + the steps it took.")

    with gr.Row():
        topic = gr.Textbox(label="Topic", placeholder="e.g., computer vision")
        go = gr.Button("Run")

    with gr.Tabs():
        with gr.TabItem("📝 Final Article"):
            out_final = gr.Markdown()
        with gr.TabItem("🔎 Research Brief"):
            out_brief = gr.Markdown()
        with gr.TabItem("💡 Top Insights"):
            out_insights = gr.Markdown()
        with gr.TabItem("🧱 Outline"):
            out_outline = gr.Markdown()

    go.click(run_pipeline, inputs=topic, outputs=[out_final, out_brief, out_insights, out_outline])

if __name__ == "__main__":
    demo.launch()
