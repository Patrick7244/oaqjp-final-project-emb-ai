from flask import Flask, request, render_template
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")

@app.route("/")
def render_index_page():
    return render_template('index.html')

@app.route("/emotionDetector")
def sent_analyzer():
    text_to_analyze = request.args.get('textToAnalyze')
    emotion_analyzed = emotion_detector(text_to_analyze)
    if emotion_analyzed['dominant_emotion'] is None:
        return 'Invalid text! Please try again!.'
    msg = {"message": f"For the given statement, the system response is 'anger':{emotion_analyzed['anger']}, 'disgust': {emotion_analyzed['disgust']}, 'fear': {emotion_analyzed['fear']}, 'joy': {emotion_analyzed['joy']} and 'sadness': {emotion_analyzed['sadness']}. The dominant emotion is {emotion_analyzed['dominant_emotion']}."}
    msg_test = f"For the given statement, the system response is 'anger':{emotion_analyzed['anger']}, 'disgust': {emotion_analyzed['disgust']}, 'fear': {emotion_analyzed['fear']}, 'joy': {emotion_analyzed['joy']} and 'sadness': {emotion_analyzed['sadness']}. The dominant emotion is {emotion_analyzed['dominant_emotion']}." 
    return msg_test

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)