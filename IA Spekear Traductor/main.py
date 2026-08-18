import gradio as gr

def translator(audio_file):
    pass

web = gr.Interface(
    fn=translator,
    inputs=gr.Audio(
        sources=["microphone"],
        type="filepath"
    ), 
    outputs=[],
    title="Traductor de voz",
    description="Traductor de voz con IA a varios idiomas"
)

web.launch(share=True)