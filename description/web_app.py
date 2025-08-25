#!/usr/bin/env python
import os
import sys
import json
import tempfile
from datetime import datetime
from pathlib import Path

from flask import Flask, render_template, request, jsonify, send_file, flash, redirect, url_for
from werkzeug.utils import secure_filename
import threading
import queue

# Add the src directory to the path so we can import the description module
sys.path.append(str(Path(__file__).parent / "src"))

from description.main import generate_cover_description, batch_from_file, process_multiple_songs

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'txt'}

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate_single', methods=['POST'])
def generate_single():
    try:
        data = request.get_json()
        song_name = data.get('song_name', '').strip()
        cover_artist = data.get('cover_artist', 'Ryan Dsouza').strip()
        guitarist = data.get('guitarist', 'Diganth Jagadish').strip()
        
        if not song_name:
            return jsonify({'error': 'Song name is required'}), 400
        
        # Generate the description
        result = generate_cover_description(song_name, cover_artist, guitarist)
        
        # Read the generated file
        description_content = ""
        if os.path.exists("cover_description.md"):
            with open("cover_description.md", 'r', encoding='utf-8') as f:
                description_content = f.read()
        
        # Return only JSON-serializable payload (omit raw CrewOutput object)
        return jsonify({
            'success': True,
            'description': description_content,
            'song_name': song_name,
            'cover_artist': cover_artist,
            'guitarist': guitarist,
            'file': 'cover_description.md' if os.path.exists("cover_description.md") else None
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/generate_batch', methods=['POST'])
def generate_batch():
    try:
        data = request.get_json()
        songs_text = data.get('songs_text', '').strip()
        cover_artist = data.get('cover_artist', 'Ryan Dsouza').strip()
        guitarist = data.get('guitarist', 'Diganth Jagadish').strip()
        
        if not songs_text:
            return jsonify({'error': 'Songs list is required'}), 400
        
        # Parse songs from text (one per line or comma-separated)
        songs = []
        for line in songs_text.split('\n'):
            line = line.strip()
            if line:
                # Handle comma-separated songs on the same line
                for song in line.split(','):
                    song = song.strip()
                    if song:
                        songs.append(song)
        
        if not songs:
            return jsonify({'error': 'No valid songs found in the input'}), 400
        
        # Process songs
        songs_data = [(song, cover_artist, guitarist) for song in songs]
        results = process_multiple_songs(songs_data)

        # Sanitize results to ensure JSON serializable
        safe_results = []
        for r in results:
            safe_results.append({
                'song': r.get('song'),
                'status': r.get('status'),
                'file': r.get('file'),
                'error': r.get('error')
            })
        
        return jsonify({
            'success': True,
            'results': safe_results,
            'total_songs': len(songs),
            'successful': len([r for r in safe_results if r.get('status') == 'success']),
            'failed': len([r for r in safe_results if r.get('status') == 'error'])
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/upload_file', methods=['POST'])
def upload_file():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Get artist names from form data
            cover_artist = request.form.get('cover_artist', 'Ryan Dsouza').strip()
            guitarist = request.form.get('guitarist', 'Diganth Jagadish').strip()
            
            # Process the file
            results = batch_from_file(filepath, cover_artist, guitarist)
            
            # Clean up uploaded file
            os.remove(filepath)
            
            # Sanitize results
            safe_results = []
            for r in results:
                safe_results.append({
                    'song': r.get('song'),
                    'status': r.get('status'),
                    'file': r.get('file'),
                    'error': r.get('error')
                })
            
            return jsonify({
                'success': True,
                'results': safe_results,
                'filename': filename,
            })
        
        return jsonify({'error': 'Invalid file type. Please upload a .txt file'}), 400
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download/<filename>')
def download_file(filename):
    try:
        return send_file(filename, as_attachment=True)
    except Exception as e:
        return jsonify({'error': str(e)}), 404

@app.route('/view/<filename>')
def view_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        return jsonify({'content': content})
    except Exception as e:
        return jsonify({'error': str(e)}), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
