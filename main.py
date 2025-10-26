"""
Main application for the automatic voice response system.
"""
import argparse
import os
from datetime import datetime

from audio_recorder import AudioRecorder
from noise_reducer import NoiseReducer
from classifier import YesNoClassifier
from database import VoiceResponseDB


class VoiceResponseSystem:
    """Main application for the voice response system."""
    
    def __init__(self):
        """Initialize all components."""
        self.recorder = AudioRecorder()
        self.noise_reducer = NoiseReducer()
        self.classifier = YesNoClassifier()
        self.database = VoiceResponseDB()
    
    def process_voice_response(self, duration=2, remove_noise=True, 
                               save_audio=True):
        """
        Process a single voice response.
        
        Args:
            duration: Recording duration in seconds
            remove_noise: Whether to apply noise reduction
            save_audio: Whether to save the audio file
            
        Returns:
            Dictionary with results
        """
        # Record audio
        audio_data = self.recorder.record(duration=duration)
        
        # Remove noise
        if remove_noise:
            print("Removing noise...")
            audio_data = self.noise_reducer.reduce_noise(
                audio_data, 
                sample_rate=self.recorder.rate
            )
            audio_data = self.noise_reducer.normalize_audio(audio_data)
        
        # Classify audio
        print("Classifying audio...")
        result = self.classifier.classify(
            audio_data,
            sample_rate=self.recorder.rate
        )
        
        # Extract classification results
        classification = result['classification']
        confidence = result['confidence']
        language = result['language']
        recognized_text = result.get('recognized_text', '')
        
        # Save audio file if requested
        audio_file = None
        if save_audio:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            audio_file = f"recordings/recording_{timestamp}.wav"
            os.makedirs("recordings", exist_ok=True)
            self.recorder.save_audio(audio_data, audio_file)
        
        # Store in database with confidence and language
        record_id = self.database.insert_response(
            classification=classification,
            confidence=confidence,
            language=language,
            audio_file=audio_file,
            notes=recognized_text
        )
        
        print(f"\n{'='*50}")
        print(f"CLASSIFICATION RESULT")
        print(f"{'='*50}")
        print(f"Classification: {classification.upper()}")
        print(f"Confidence: {confidence:.2%}")
        print(f"Language: {language.upper() if language else 'Unknown'}")
        if recognized_text:
            print(f"Recognized: '{recognized_text}'")
        print(f"Record ID: {record_id}")
        print(f"{'='*50}\n")
        
        return {
            'id': record_id,
            'classification': classification,
            'confidence': confidence,
            'language': language,
            'audio_file': audio_file,
            'recognized_text': recognized_text
        }
    
    def show_statistics(self):
        """Display statistics from the database."""
        stats = self.database.get_statistics()
        
        print("\n" + "="*60)
        print("VOICE RESPONSE STATISTICS")
        print("="*60)
        print(f"Total Responses: {stats['total']}")
        print(f"\nBy Classification:")
        print(f"  Yes: {stats['yes']}")
        print(f"  No: {stats['no']}")
        print(f"  Unknown: {stats['unknown']}")
        print(f"\nBy Language:")
        print(f"  English: {stats['english']}")
        print(f"  Korean: {stats['korean']}")
        print(f"\nAverage Confidence: {stats['avg_confidence']:.2%}")
        print("="*60 + "\n")
    
    def show_recent_responses(self, limit=10):
        """
        Display recent responses from the database.
        
        Args:
            limit: Number of recent responses to display
        """
        responses = self.database.get_all_responses()[:limit]
        
        if not responses:
            print("No responses found in database.")
            return
        
        print(f"\nRecent Responses (showing last {len(responses)}):")
        print("-" * 100)
        print(f"{'ID':<5} {'Timestamp':<25} {'Classification':<15} {'Conf.':<8} {'Lang':<5}")
        print("-" * 100)
        
        for response in responses:
            record_id, timestamp, classification, confidence, language, audio_file, notes = response
            conf_str = f"{confidence:.2f}" if confidence is not None else "N/A"
            lang_str = language.upper() if language else "?"
            print(f"{record_id:<5} {timestamp[:19]:<25} {classification.upper():<15} {conf_str:<8} {lang_str:<5}")
        print("-" * 100 + "\n")
    
    def cleanup(self):
        """Clean up resources."""
        self.recorder.close()


def main():
    """Main entry point for the application."""
    parser = argparse.ArgumentParser(
        description='Automatic Voice Response System'
    )
    parser.add_argument(
        '--duration',
        type=int,
        default=2,
        help='Recording duration in seconds (default: 2)'
    )
    parser.add_argument(
        '--no-noise-reduction',
        action='store_true',
        help='Skip noise reduction'
    )
    parser.add_argument(
        '--no-save-audio',
        action='store_true',
        help='Do not save audio files'
    )
    parser.add_argument(
        '--stats',
        action='store_true',
        help='Show statistics'
    )
    parser.add_argument(
        '--recent',
        type=int,
        metavar='N',
        help='Show N recent responses'
    )
    
    args = parser.parse_args()
    
    system = VoiceResponseSystem()
    
    try:
        if args.stats:
            system.show_statistics()
        elif args.recent:
            system.show_recent_responses(limit=args.recent)
        else:
            print("Voice Response System - Ready to record")
            print("Make sure you have a microphone connected.")
            input("Press Enter to start recording...")
            
            system.process_voice_response(
                duration=args.duration,
                remove_noise=not args.no_noise_reduction,
                save_audio=not args.no_save_audio
            )
            
            system.show_statistics()
    
    except KeyboardInterrupt:
        print("\nExiting...")
    finally:
        system.cleanup()


if __name__ == "__main__":
    main()

