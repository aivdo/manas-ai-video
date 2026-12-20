
import gradio as gr

CSS = """
.gradio-container {
    max-width: 1000px !important;
    margin: auto !important;
}
"""

def prepare_video(prompt, style, duration, ratio):
    if not prompt.strip():
        return "⚠️ Please enter a video prompt."

    return (
        "MANAS AI received your request!\n\n"
        f"Prompt: {prompt}\n"
        f"Style: {style}\n"
        f"Duration: {duration}\n"
        f"Aspect ratio: {ratio}\n\n"
        "Your request is saved in this session. "
        "The video-generation engine is not connected yet. "
        "We will connect it in the next development step."
    )

with gr.Blocks(
    theme=gr.themes.Soft(),
    css=CSS,
    title="MANAS AI"
) as app:

    gr.Markdown("""
    # 🎬 MANAS AI
    ### Your imagination. Your AI. Your videos.

    Create cinematic, realistic and animated videos.
    """)

    with gr.Row():
        prompt = gr.Textbox(
            label="Describe your video",
            placeholder="A futuristic city at night, cinematic camera movement...",
            lines=5
        )

    style = gr.Dropdown(
        choices=[
            "Realistic",
            "Cinematic",
            "2D Animation",
            "3D Animation",
            "Anime",
            "Fantasy",
            "Action"
        ],
        value="Cinematic",
        label="Video style"
    )

    with gr.Row():
        duration = gr.Dropdown(
            choices=["5 seconds", "10 seconds"],
            value="5 seconds",
            label="Video duration"
        )

        ratio = gr.Dropdown(
            choices=["16:9", "9:16", "1:1"],
            value="16:9",
            label="Aspect ratio"
        )

    generate = gr.Button(
        "✨ GENERATE VIDEO",
        variant="primary"
    )

    result = gr.Textbox(
        label="MANAS AI Generation Status",
        lines=8
    )

    generate.click(
        fn=prepare_video,
        inputs=[prompt, style, duration, ratio],
        outputs=result
    )

    gr.Markdown("""
    ---
    **MANAS AI** | Built with passion ❤️

    Video generation engine: Coming next.
    """)

if __name__ == "__main__":
    app.launch()
