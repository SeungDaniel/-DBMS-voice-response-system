"""
Example usage of the Voice Response System.
"""
from main import VoiceResponseSystem


def example_basic_usage():
    """Demonstrate basic usage of the system."""
    print("Voice Response System - Example Usage\n")
    
    # Initialize the system
    system = VoiceResponseSystem()
    
    try:
        # Process a voice response
        print("This will record audio, classify it, and save to the database.")
        input("Press Enter when ready to record...")
        
        result = system.process_voice_response(
            duration=2,
            remove_noise=True,
            save_audio=True
        )
        
        print(f"\nResult: {result}")
        
        # Show statistics
        system.show_statistics()
        
        # Show recent responses
        system.show_recent_responses(limit=5)
        
    except KeyboardInterrupt:
        print("\nExample interrupted")
    finally:
        system.cleanup()


if __name__ == "__main__":
    example_basic_usage()

