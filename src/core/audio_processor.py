"""
Interview Coach AI - Audio Processing

Modern audio recording and processing functionality.
Author: Krishna M.R
"""

import threading
from typing import Dict, Any, Optional, List
from pathlib import Path
import numpy as np
import sounddevice as sd
import soundfile as sf
from loguru import logger


class AudioProcessor:
    """Handles audio recording and file operations."""
    
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.is_recording = False
        self.recording_thread: Optional[threading.Thread] = None
        self.audio_data: List[np.ndarray] = []
        self.sample_rate = config["audio_sample_rate"]
        self.channels = config["audio_channels"]
        self.output_file = Path(config["audio_output_file"])
        
        # Try to find BlackHole device (macOS)
        self.device_id = self._find_blackhole_device()
        if self.device_id is None:
            logger.warning("BlackHole device not found, using default microphone")
        else:
            logger.info(f"Using BlackHole device ID: {self.device_id}")
    
    def _find_blackhole_device(self) -> Optional[int]:
        """
        Find BlackHole audio device on macOS.
        
        Returns:
            Device ID if found, None otherwise
        """
        try:
            devices = sd.query_devices()
            for device_id, device in enumerate(devices):
                if "BlackHole" in device["name"] and device["max_input_channels"] > 0:
                    return device_id
        except Exception as e:
            logger.warning(f"Error querying audio devices: {e}")
        
        return None
    
    def start_recording(self) -> bool:
        """
        Start audio recording.
        
        Returns:
            True if recording started successfully
        """
        if self.is_recording:
            logger.warning("Recording already in progress")
            return False
            
        try:
            self.audio_data.clear()
            self.is_recording = True
            
            # Start recording in separate thread
            self.recording_thread = threading.Thread(
                target=self._record_audio,
                daemon=True
            )
            self.recording_thread.start()
            
            logger.info("Audio recording started")
            return True
            
        except Exception as e:
            logger.error(f"Failed to start recording: {e}")
            self.is_recording = False
            return False
    
    def stop_recording(self) -> bool:
        """
        Stop audio recording and save to file.
        
        Returns:
            True if recording stopped and saved successfully
        """
        if not self.is_recording:
            logger.warning("No recording in progress")
            return False
            
        try:
            self.is_recording = False
            
            # Wait for recording thread to finish
            if self.recording_thread and self.recording_thread.is_alive():
                self.recording_thread.join(timeout=2.0)
            
            # Save recorded audio
            if self.audio_data:
                success = self._save_audio_file()
                if success:
                    logger.info(f"Recording saved to {self.output_file}")
                    return True
            else:
                logger.warning("No audio data recorded")
                
        except Exception as e:
            logger.error(f"Failed to stop recording: {e}")
            
        return False
    
    def _record_audio(self) -> None:
        """Record audio in background thread."""
        try:
            def audio_callback(indata, frames, time, status):
                if status:
                    logger.warning(f"Audio callback status: {status}")
                if self.is_recording:
                    self.audio_data.append(indata.copy())
            
            # Configure recording parameters
            device = self.device_id if self.device_id is not None else None
            
            with sd.InputStream(
                device=device,
                channels=self.channels,
                samplerate=self.sample_rate,
                dtype=self.config["audio_dtype"],
                callback=audio_callback,
                blocksize=1024
            ):
                logger.debug("Audio stream opened")
                while self.is_recording:
                    sd.sleep(100)  # Sleep for 100ms
                    
        except Exception as e:
            logger.error(f"Audio recording error: {e}")
            self.is_recording = False
    
    def _save_audio_file(self) -> bool:
        """
        Save recorded audio data to file.
        
        Returns:
            True if file saved successfully
        """
        try:
            if not self.audio_data:
                logger.warning("No audio data to save")
                return False
            
            # Concatenate all audio chunks
            audio_array = np.concatenate(self.audio_data, axis=0)
            
            # Ensure mono output
            if audio_array.ndim > 1:
                audio_array = np.mean(audio_array, axis=1)
            
            # Save as WAV file
            sf.write(
                self.output_file,
                audio_array,
                self.sample_rate,
                format='WAV',
                subtype='PCM_16'
            )
            
            logger.info(f"Audio saved: {len(audio_array)} samples, {len(audio_array)/self.sample_rate:.2f}s")
            return True
            
        except Exception as e:
            logger.error(f"Failed to save audio file: {e}")
            return False
    
    def get_recording_info(self) -> Dict[str, Any]:
        """
        Get information about the current/last recording.
        
        Returns:
            Dictionary with recording information
        """
        info = {
            "is_recording": self.is_recording,
            "has_data": len(self.audio_data) > 0,
            "file_exists": self.output_file.exists(),
            "device_id": self.device_id,
            "sample_rate": self.sample_rate,
            "channels": self.channels
        }
        
        if self.output_file.exists():
            try:
                file_info = sf.info(self.output_file)
                info.update({
                    "file_duration": file_info.duration,
                    "file_frames": file_info.frames,
                    "file_samplerate": file_info.samplerate
                })
            except Exception as e:
                logger.warning(f"Could not read audio file info: {e}")
        
        return info
    
    def cleanup(self) -> None:
        """Clean up audio resources."""
        if self.is_recording:
            self.stop_recording()
        
        # Clean up temporary files if needed
        if self.output_file.exists():
            try:
                # Keep the file for now - user might want to review it
                pass
            except Exception as e:
                logger.warning(f"Could not clean up audio file: {e}")
        
        logger.debug("Audio processor cleanup complete")