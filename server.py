"""Flask web application for detecting emotions in text."""

from flask import Flask, request, render_template
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")

@app.route("/")
def render_index_page():
    """render"""
    return render_template('index.html')

@app.route("/emotionDetector")
def sent_analyzer():
    """Analyze the input text and return the formatted emotion response."""
    text_to_analyze = request.args.get('textToAnalyze')
    emotion_analyzed = emotion_detector(text_to_analyze)
    if emotion_analyzed['dominant_emotion'] is None:
        return 'Invalid text! Please try again!.'

    msg_test = (
        "For the given statement, the system response is "
        f"'anger': {emotion_analyzed['anger']}, "
        f"'disgust': {emotion_analyzed['disgust']}, "
        f"'fear': {emotion_analyzed['fear']}, "
        f"'joy': {emotion_analyzed['joy']} and "
        f"'sadness': {emotion_analyzed['sadness']}. "
        f"The dominant emotion is {emotion_analyzed['dominant_emotion']}."
    )
    return msg_test

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
