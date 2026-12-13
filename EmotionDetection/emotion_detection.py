import requests, json

def emotion_detector(text_to_analyze):
    """Analyze the input text and return the formatted emotion response."""
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    myobj = { "raw_document": { "text": text_to_analyze } }
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}  # Set the headers required for the API request
    response = requests.post(url, json = myobj, headers= headers)
    if response.status_code == 400:
        msg = {'anger': None, 
            'disgust': None, 
            'fear': None, 
            'joy':None, 
            'sadness': None, 
            'dominant_emotion': None}
        return msg

    formatted = json.loads(response.text)
    emotions = formatted['emotionPredictions'][0]['emotion']
    dominant_emotion = None
    
    for i in emotions:
        if not dominant_emotion:
            dominant_emotion = i 
        elif emotions[dominant_emotion] < emotions[i]:
            dominant_emotion = i
    
    emotions['dominant_emotion'] = dominant_emotion
    
    return emotions
