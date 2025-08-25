# YouTube Cover Description Generator - Web Interface

A beautiful, modern web interface for generating SEO-optimized YouTube descriptions for cover songs. This web app provides an intuitive way to use the CrewAI-powered description generator without needing to use the command line.

## Features

### 🎵 Single Song Generation
- Generate descriptions for individual cover songs
- Customizable artist and guitarist names
- Real-time preview of generated content
- Download and copy-to-clipboard functionality

### 📋 Batch Processing
- Process multiple songs at once
- Support for both line-by-line and comma-separated input
- Progress tracking and status updates
- Individual file downloads for each song

### 📁 File Upload
- Drag-and-drop file upload interface
- Support for .txt files with song lists
- Automatic processing of uploaded files
- Clean file management

### 🎨 Modern UI
- Responsive design that works on all devices
- Beautiful gradient background and animations
- Intuitive tab-based navigation
- Loading indicators and progress feedback

## Quick Start

### 1. Install Dependencies
```bash
cd description
uv pip install flask werkzeug
```

### 2. Start the Web App
```bash
python start_web_app.py
```

Or directly:
```bash
python web_app.py
```

### 3. Open Your Browser
Navigate to: http://localhost:5000

## Usage Guide

### Single Song Generation
1. Click on the "Single Song" tab
2. Enter the song name (e.g., "Imagine by John Lennon")
3. Optionally customize the cover artist and guitarist names
4. Click "Generate Description"
5. View, download, or copy the generated description

### Batch Processing
1. Click on the "Batch Process" tab
2. Enter multiple song names in the text area:
   ```
   Imagine by John Lennon
   Bohemian Rhapsody
   Stairway to Heaven, Hotel California
   ```
3. Set your artist names
4. Click "Process Batch"
5. View results and download individual files

### File Upload
1. Click on the "Upload File" tab
2. Drag and drop a .txt file or click to browse
3. The file should contain song names, one per line
4. Set your artist names
5. Click "Upload & Process"
6. View results and download files

## File Format Examples

### Text File for Upload
```
Imagine by John Lennon
Bohemian Rhapsody
Stairway to Heaven
Hotel California
Wonderwall
```

### Batch Input Text
```
Imagine by John Lennon
Bohemian Rhapsody, Stairway to Heaven
Hotel California
Wonderwall, Creep
```

## Generated Output

The web app generates the same high-quality descriptions as the command-line tool:

- **SEO-optimized content** for both original song and cover searches
- **Proper attribution** to original artists and songwriters
- **Engaging hooks** that highlight your unique interpretation
- **Relevant hashtags** for discoverability
- **Professional formatting** with proper disclaimers
- **Call-to-action** elements for engagement

## File Management

### Generated Files
- Single songs: `cover_description.md`
- Batch processing: `cover_description_[SongName].md` for each song
- Summary: `batch_summary.md` for batch results

### Download Options
- **Download**: Save the description as a .md file
- **View**: Preview the content in a modal window
- **Copy to Clipboard**: Copy the description text directly

## Technical Details

### Backend
- **Flask**: Web framework for the API
- **CrewAI**: AI-powered description generation
- **File handling**: Secure upload and download functionality

### Frontend
- **HTML5/CSS3**: Modern, responsive design
- **JavaScript**: Interactive functionality and AJAX requests
- **Font Awesome**: Beautiful icons
- **Drag & Drop**: File upload interface

### Security
- File type validation (.txt only)
- Secure filename handling
- Temporary file cleanup
- Input sanitization

## Troubleshooting

### Common Issues

**"Module not found" errors**
```bash
# Make sure you're in the description directory
cd description

# Install dependencies
uv pip install flask werkzeug
```

**Port already in use**
```bash
# Kill the process using port 5000
lsof -ti:5000 | xargs kill -9

# Or use a different port
python web_app.py --port 5001
```

**File upload not working**
- Ensure the file is a .txt file
- Check file size (should be under 10MB)
- Try refreshing the page

### Environment Variables
Make sure you have your `OPENAI_API_KEY` set in the environment:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

## Development

### Project Structure
```
description/
├── web_app.py              # Flask application
├── start_web_app.py        # Startup script
├── templates/
│   └── index.html          # Main web interface
├── uploads/                # Temporary upload directory
└── src/description/        # Core description generator
```

### Adding Features
1. Modify `web_app.py` for new API endpoints
2. Update `templates/index.html` for UI changes
3. Test with different song inputs
4. Update this README for new features

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the main project README.md
3. Check the CrewAI documentation
4. Open an issue in the project repository

---

**Enjoy creating amazing YouTube descriptions for your cover songs! 🎵🎤**
