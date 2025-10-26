"""
Audio recording module for voice response system.
"""
import pyaudio
import numpy as np
import soundfile as sf


class AudioRecorder:
    """Handles audio recording from the microphone."""
    
    def __init__(self, chunk_size=1024, format=pyaudio.paInt16, 
                 channels=1, rate=16000):
        """
        Initialize the audio recorder.
        
        Args:
            chunk_size: Number of audio frames per buffer
            format: Audio format (paInt16 for 16-bit PCM)
            channels: Number of audio channels (1 for mono)
            rate: Sample rate in Hz
        """
        self.chunk_size = chunk_size
        self.format = format
        self.channels = channels
        self.rate = rate
        self.audio = pyaudio.PyAudio()
    
    def record(self, duration=2):
        """
        Record audio for the specified duration.
        
        Args:
            duration: Recording duration in seconds
            
        Returns:
            numpy array containing audio data
        """
        print(f"Recording for {duration} seconds...")
        
        stream = self.audio.open(
            format=self.format,
            channels=self.channels,
            rate=self.rate,
            input=True,
            frames_per_buffer=self.chunk_size
        )
        
        frames = []
        total_frames = int(self.rate / self.chunk_size * duration)
        
        for _ in range(total_frames):
            data = stream.read(self.chunk_size)
            frames.append(data)
        
        print("Recording complete.")
        
        stream.stop_stream()
        stream.close()
        
        # Convert bytes to numpy array
        audio_data = b''.join(frames)
        audio_array = np.frombuffer(audio_data, dtype=np.int16)
        
        # Normalize to float32 between -1 and 1
        audio_array = audio_array.astype(np.float32) / 32768.0
        
        return audio_array
    
    def save_audio(self, audio_data, filename='recording.wav'):
        """
        Save audio data to a file.
        
        Args:
            audio_data: Audio data as numpy array
            filename: Output filename
        """
        sf.write(filename, audio_data, self.rate)
        print(f"Audio saved to {filename}")
    
    def close(self):
        """Close the audio interface."""
        self.audio.terminate()

