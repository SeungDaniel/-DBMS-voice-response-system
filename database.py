"""
Database module for storing voice response results.
"""
import sqlite3
from datetime import datetime
import os


class VoiceResponseDB:
    """Handles SQLite database operations for voice responses."""
    
    def __init__(self, db_path='voice_responses.db'):
        """
        Initialize the database connection.
        
        Args:
            db_path: Path to the SQLite database file
        """
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Create the database table if it doesn't exist."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS responses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                classification TEXT NOT NULL,
                confidence REAL,
                language TEXT,
                audio_file TEXT,
                notes TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def insert_response(self, classification, confidence=None, language=None, audio_file=None, notes=None):
        """
        Insert a new voice response record.
        
        Args:
            classification: The classification result ('yes', 'no', 'unknown')
            confidence: Confidence score (0.0 to 1.0)
            language: Detected language ('en', 'ko', or None)
            audio_file: Path to the audio file (optional)
            notes: Additional notes (optional)
            
        Returns:
            ID of the inserted record
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Use CURRENT_TIMESTAMP for timestamp
        cursor.execute('''
            INSERT INTO responses (classification, confidence, language, audio_file, notes)
            VALUES (?, ?, ?, ?, ?)
        ''', (classification, confidence, language, audio_file, notes))
        
        record_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return record_id
    
    def get_all_responses(self):
        """
        Retrieve all voice responses.
        
        Returns:
            List of tuples containing all records
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM responses ORDER BY id DESC')
        results = cursor.fetchall()
        
        conn.close()
        return results
    
    def get_response_by_id(self, record_id):
        """
        Retrieve a specific response by ID.
        
        Args:
            record_id: The ID of the record to retrieve
            
        Returns:
            Tuple containing the record or None
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM responses WHERE id = ?', (record_id,))
        result = cursor.fetchone()
        
        conn.close()
        return result
    
    def get_statistics(self):
        """
        Get statistics about stored responses.
        
        Returns:
            Dictionary with statistics
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM responses')
        total = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM responses WHERE classification = "yes"')
        yes_count = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM responses WHERE classification = "no"')
        no_count = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM responses WHERE classification = "unknown"')
        unknown_count = cursor.fetchone()[0]
        
        # Language statistics
        cursor.execute('SELECT COUNT(*) FROM responses WHERE language = "en"')
        english_count = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM responses WHERE language = "ko"')
        korean_count = cursor.fetchone()[0]
        
        # Average confidence
        cursor.execute('SELECT AVG(confidence) FROM responses WHERE confidence IS NOT NULL')
        avg_confidence = cursor.fetchone()[0]
        
        conn.close()
        
        return {
            'total': total,
            'yes': yes_count,
            'no': no_count,
            'unknown': unknown_count,
            'english': english_count,
            'korean': korean_count,
            'avg_confidence': avg_confidence if avg_confidence else 0.0
        }

