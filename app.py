import os
import requests
import gradio as gr

URL = "https://programming-tutor-backend-9mrb.onrender.com/docs#/default/ask_ask_post"   # Replace with your Render backend URL after deployment

def ask(q, lang, diff):
    r = requests.post(
        URL,
        json={
            "question": q,
            "language": lang,
            "difficulty": diff
        }
    )
    return r.json()["answer"]

demo = gr.Interface(
    fn=ask,
    inputs=[
        gr.Textbox(label="Question"),
        gr.Dropdown(
            ["Python", "Java", "C++"],
            value="Python",
            label="Language"
        ),
        gr.Radio(
            ["Beginner", "Intermediate", "Advanced"],
            value="Beginner",
            label="Difficulty"
        )
    ],
    outputs=gr.Textbox(label="Answer"),
    title="Programming Tutor"
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )