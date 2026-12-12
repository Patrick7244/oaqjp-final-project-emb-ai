import unittest
from EmotionDetection.emotion_detection import emotion_detector

class TestEmotionStatement(unittest.TestCase):
   def test_statements(self): 
        t = emotion_detector('I am glad this happened')
        self.assertEqual(t['dominant_emotion'], 'joy')

        t = emotion_detector('I am really mad about this')
        self.assertEqual(t['dominant_emotion'], 'anger')

        t = emotion_detector('I feel disgusted just hearing about this')
        self.assertEqual(t['dominant_emotion'], 'disgust')

        t = emotion_detector('I am so sad about this')
        self.assertEqual(t['dominant_emotion'], 'sadness')

        t = emotion_detector('I am really afraid that this will happen')
        self.assertEqual(t['dominant_emotion'], 'fear')


if __name__ == '__main__':
   unittest.main()