"""
Noise reduction module for audio processing.
"""
import numpy as np
import noisereduce as nr


class NoiseReducer:
    """Handles noise reduction from audio recordings."""
    
    @staticmethod
    def reduce_noise(audio_data, sample_rate=16000, stationary=False, 
                     prop_decrease=0.8):
        """
        Reduce noise from audio data.
        
        Args:
            audio_data: Audio data as numpy array
            sample_rate: Sample rate of the audio
            stationary: Whether noise is stationary
            prop_decrease: Proportion of noise to reduce
            
        Returns:
            Noise-reduced audio data
        """
        try:
            reduced_noise = nr.reduce_noise(
                y=audio_data,
                sr=sample_rate,
                stationary=stationary,
                prop_decrease=prop_decrease
            )
            return reduced_noise.astype(np.float32)
        except Exception as e:
            print(f"Noise reduction failed: {e}")
            return audio_data  # Return original if reduction fails
    
    @staticmethod
    def normalize_audio(audio_data):
        """
        Normalize audio to prevent clipping.
        
        Args:
            audio_data: Audio data as numpy array
            
        Returns:
            Normalized audio data
        """
        max_val = np.max(np.abs(audio_data))
        if max_val > 0:
            return audio_data / max_val * 0.9  # Scale to 90% to avoid clipping
        return audio_data

