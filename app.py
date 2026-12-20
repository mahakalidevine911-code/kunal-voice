import gradio as gr
from f5_tts.api import F5TTS

f5tts = F5TTS()

def banao(text):
    wav = f5tts.infer(
        ref_file="ref.wav",
        ref_text="Namaste dosto mera naam Kunal hai aur main Dhamtari me rehta hun mujhe kahani sunna bahut pasand hai isliye main ek kahani ka series launch kar raha hun jiska naam Frozen hai",
        gen_text=text,
        file_wave="meri_awaz.wav",
        speed=1.25
    )
    return "meri_awaz.wav"

demo = gr.Interface(
    fn=banao,
    inputs=gr.Textbox(label="Yaha kahani likho"),
    outputs=gr.Audio(label="Tumhari Awaaz"),
    title="Kunal Ki Awaaz - Frozen Kahani"
)
demo.launch()
