from flask import Flask, render_template_string

app = Flask(__name__)

# This is the HTML page our app will show
HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Click the Drawing!</title>
    <style>
        body {
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            background-color: #f0f8ff;
            margin: 0;
        }
        img {
            width: 300px;
            cursor: pointer;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        }
        img:hover {
            transform: scale(1.05);
            transition: transform 0.2s;
        }
    </style>
</head>
<body>

    <!-- The drawing image -->
    <img src="/static/drawing.png" alt="My Drawing" onclick="playSound()" />

    <!-- The audio player (hidden) -->
    <audio id="myAudio" src="/static/audio.mp3"></audio>

    <script>
        function playSound() {
            var audio = document.getElementById("myAudio");
            audio.currentTime = 0;  // Restart from beginning each click
            audio.play();
        }
    </script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

if __name__ == "__main__":
    app.run(debug=True)