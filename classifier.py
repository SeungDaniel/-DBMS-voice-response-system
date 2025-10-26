"""
Yes/No classification module using speech recognition.
"""
import speech_recognition as sr
import numpy as np


class YesNoClassifier:
    """Classifies audio as yes or no using speech recognition."""
    
    def __init__(self):
        """Initialize the speech recognizer."""
        self.recognizer = sr.Recognizer()
    
    def classify(self, audio_data, sample_rate=16000, temp_filename='temp_audio.wav'):
        """
        Classify audio as yes or no with confidence score and language detection.
        
        Args:
            audio_data: Audio data as numpy array
            sample_rate: Sample rate of the audio
            temp_filename: Temporary filename for audio processing
            
        Returns:
            Dictionary with 'classification', 'confidence', and 'language'
        """
        # Save audio data temporarily for speech recognition
        import soundfile as sf
        sf.write(temp_filename, audio_data, sample_rate)
        
        try:
            with sr.AudioFile(temp_filename) as source:
                audio = self.recognizer.record(source)
            
            # Use Google Speech Recognition (requires internet)
            text = self.recognizer.recognize_google(audio, language='en-US,ko-KR').lower()
            
            # Detect language (simple heuristic)
            language = self.detect_language(text)
            
            # Check for yes/no keywords
            yes_keywords_en = ['yes', 'yeah', 'yep', 'yup', 'correct', 'right', 'affirmative', 'sure']
            no_keywords_en = ['no', 'nope', 'nah', 'incorrect', 'wrong', 'negative']
            
            yes_keywords_ko = ['예', '네', '맞아', '맞습니다', '그래', '응', '옙']
            no_keywords_ko = ['아니', '아니요', '아닙니다', '틀려', '틀렸어', '아뇨']
            
            # Combine all keywords
            yes_keywords = yes_keywords_en + yes_keywords_ko
            no_keywords = no_keywords_en + no_keywords_ko
            
            text_words = text.split()
            
            # Count occurrences of yes/no keywords
            yes_count = sum(1 for word in text_words if word in yes_keywords)
            no_count = sum(1 for word in text_words if word in no_keywords)
            
            # Calculate confidence
            total_matches = yes_count + no_count
            confidence = 0.0
            classification = 'unknown'
            
            if total_matches > 0:
                if yes_count > no_count:
                    classification = 'yes'
                    confidence = yes_count / total_matches
                elif no_count > yes_count:
                    classification = 'no'
                    confidence = no_count / total_matches
                else:
                    confidence = 0.5  # Tie
            else:
                confidence = 0.0
            
            return {
                'classification': classification,
                'confidence': confidence,
                'language': language,
                'recognized_text': text
            }
                
        except sr.UnknownValueError:
            print("Could not understand audio")
            return {'classification': 'unknown', 'confidence': 0.0, 'language': None, 'recognized_text': ''}
        except sr.RequestError as e:
            print(f"Speech recognition error: {e}")
            return {'classification': 'unknown', 'confidence': 0.0, 'language': None, 'recognized_text': ''}
        except Exception as e:
            print(f"Classification error: {e}")
            return {'classification': 'unknown', 'confidence': 0.0, 'language': None, 'recognized_text': ''}
        finally:
            # Clean up temp file
            import os
            if os.path.exists(temp_filename):
                os.remove(temp_filename)
    
    @staticmethod
    def detect_language(text):
        """
        Detect language of the recognized text.
        
        Args:
            text: Recognized text
            
        Returns:
            'en', 'ko', or None
        """
        # Korean characters in Unicode range
        korean_chars = [ord(char) for char in text if ord(char) >= 0xAC00 and ord(char) <= 0xD7A3]
        
        if len(korean_chars) > 0:
            return 'ko'
        elif len(text) > 0:
            return 'en'
        else:
            return None

