from flask import Flask, request, render_template_string
import random

app = Flask(__name__)

# 🧠 OFFLINE AI BRAIN
def generate_caption(topic):

    hooks = [
        f"🔥 {topic.upper()} is taking over the internet!",
        f"🚀 You NEED to see this about {topic}!",
        f"⚡ {topic} just changed the game!"
    ]

    captions = [
        f"Don’t underestimate {topic}. It’s the future 💡",
        f"{topic} is not just a trend — it's a movement 🔥",
        f"If you're ignoring {topic}, you're falling behind ⚠️"
    ]

    hashtags = [
        f"#{topic.replace(' ', '')}",
        "#viral", "#trending", "#success", "#growth", "#business"
    ]

    return f"{random.choice(hooks)}\n\n{random.choice(captions)}\n\n{' '.join(hashtags)}"


# 🌙 CHATGPT STYLE UI
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Chat Caption Generator</title>
    <style>
        body {
            margin: 0;
            font-family: Arial;
            background-color: #343541;
            color: white;
        }

        .container {
            width: 60%;
            margin: auto;
            margin-top: 40px;
        }

        h1 {
            text-align: center;
            margin-bottom: 20px;
        }

        .chat-box {
            background: #444654;
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 20px;
            white-space: pre-line;
        }

        .user {
            background: #2b2c2f;
            padding: 12px;
            border-radius: 10px;
            margin-bottom: 10px;
        }

        input {
            width: 80%;
            padding: 12px;
            border-radius: 8px;
            border: none;
        }

        button {
            padding: 12px 18px;
            border: none;
            background: #10a37f;
            color: white;
            border-radius: 8px;
            cursor: pointer;
        }

        form {
            display: flex;
            gap: 10px;
            margin-top: 20px;
        }

        .footer {
            text-align: center;
            margin-top: 40px;
            color: #aaa;
            font-size: 12px;
        }
    </style>
</head>
<body>

<div class="container">

    <h1>🤖 AI Caption Generator</h1>

    {% if topic %}
        <div class="user">👤 You: {{topic}}</div>
        <div class="chat-box">🤖 AI: {{caption}}</div>
    {% endif %}

    <form method="POST">
        <input name="topic" placeholder="Ask something like: shoe business..." required>
        <button type="submit">Send</button>
    </form>

    <div class="footer">🤖 AI Assistant • Powered by @Golden Emmzy Media.</div>

</div>

</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    caption = ""
    topic = ""

    if request.method == "POST":
        topic = request.form["topic"]
        caption = generate_caption(topic)

    return render_template_string(HTML, caption=caption, topic=topic)


if __name__ == "__main__":
    app.run(debug=True)