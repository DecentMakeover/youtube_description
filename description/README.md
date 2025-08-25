# Cover Song YouTube Description Generator

Welcome to the Cover Song YouTube Description Generator project, powered by [crewAI](https://crewai.com). This AI-powered system generates SEO-optimized YouTube descriptions specifically for song covers, helping cover artists maximize their discoverability while properly attributing original artists.

## Features

- **Cover-Specific Research**: Deep analysis of original songs and successful cover strategies
- **Dual SEO Optimization**: Targets both original song searches and cover-specific queries
- **Proper Attribution**: Ensures copyright compliance and respectful artist attribution
- **Cover Audience Engagement**: Tailored content that resonates with cover song viewers
- **Professional Formatting**: Industry-standard descriptions with proper disclaimers
- **Multi-Agent Collaboration**: Specialized AI agents for research and cover optimization

## Cover Song SEO Strategy

This tool understands the unique challenges cover artists face:
- **Competing with originals** while building your own audience
- **Ranking for "[song] cover"** searches and original song queries
- **Proper attribution** without losing discoverability
- **Highlighting your unique interpretation** and musical style
- **Building subscriber base** through cover song content

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

```bash
cd description
uv pip install -e .
```

### AI Model Setup

**Choose your AI model and set up API keys:**

1. **Quick Setup** (Recommended):
   ```bash
   python setup_api_key.py
   ```
   This interactive script will help you configure OpenAI, Gemini, Claude, or local models.

2. **Manual Setup**:
   Create a `.env` file in the `description` directory with your API key:
   ```bash
   # For OpenAI (default)
   OPENAI_API_KEY=your_openai_api_key_here
   
   # For Google Gemini
   GOOGLE_API_KEY=your_google_api_key_here
   LLM_MODEL=gemini-pro
   
   # For Anthropic Claude
   ANTHROPIC_API_KEY=your_anthropic_api_key_here
   LLM_MODEL=claude-3-sonnet-20240229
   ```

📖 **See `AI_MODEL_SETUP.md` for detailed configuration options and model comparisons.**

- Modify `src/description/config/agents.yaml` to customize the cover research and SEO agents
- Modify `src/description/config/tasks.yaml` to adjust cover-specific research and description format
- Modify `src/description/crew.py` to add custom tools or modify agent behavior
- Modify `src/description/main.py` to customize your channel name and input handling

## Running the Project

### 🌐 Web Interface (Recommended)

Start the beautiful web interface for an intuitive experience:

```bash
# Start the web app
python web_app.py

# Or use the startup script
python start_web_app.py
```

Then open your browser to: **http://localhost:5000**

📖 **See `WEB_README.md` for detailed web interface documentation.**

### 💻 Command Line Interface

#### Basic Usage (with default example)

```bash
$ crewai run
```

#### Custom Cover Song

To generate a description for your specific cover:

```bash
$ python src/description/main.py "Song Name by Original Artist" "Your Channel Name"
```

**Examples:**
```bash
$ python src/description/main.py "Stairway to Heaven by Led Zeppelin" "AcousticCovers"
$ python src/description/main.py "Billie Jean by Michael Jackson" "MyMusicChannel"
$ python src/description/main.py "Bohemian Rhapsody" "YourArtistName"
```

#### Programmatic Usage

```python
from description.main import generate_cover_description

result = generate_cover_description(
    song_name="Your Song Name by Original Artist",
    cover_artist="Your Channel Name"
)
print(result)
```

## Output for Cover Songs

The system generates cover-optimized YouTube descriptions that include:

- **🎵 Engaging Hook**: Mentions both original and your unique approach
- **🎤 Original Attribution**: Proper credit to original artist and songwriters
- **⭐ Cover Value Prop**: What makes your version special and worth watching
- **🔍 Dual SEO Keywords**: Both original song terms and cover-specific searches
- **#️⃣ Mixed Hashtags**: Original song + cover + genre + trending tags
- **👥 Call-to-Action**: Cover-specific engagement (requests, comparisons)
- **🔗 Your Social Links**: Your social media and streaming platforms
- **©️ Copyright Disclaimer**: "No copyright infringement intended" and proper attribution
- **📺 Subscribe Encouragement**: Focus on more covers and music content

The generated description is saved as `cover_description.md` in the project root.

## Understanding Your Cover Crew

The Cover Song Description Generator consists of two specialized AI agents:

1. **Cover Song Researcher**: Analyzes original songs, successful covers, and cover-specific SEO opportunities
2. **Cover SEO Specialist**: Creates descriptions optimized for both original song searches and cover-specific queries

These agents collaborate to balance honoring the original while highlighting your unique interpretation.

## Cover Song Examples

### Input
```bash
python main.py "Imagine by John Lennon" "AcousticSessions"
```

### Output Structure
```
🎵 Experience John Lennon's timeless "Imagine" reimagined with [your unique style]...

Originally performed by John Lennon (1971), this [acoustic/electric/jazz] cover brings a fresh perspective to the iconic peace anthem...

[Your interpretation details and what makes it special]

🎤 Original Song: "Imagine" by John Lennon
Songwriters: John Lennon
© 1971 John Lennon - No copyright infringement intended

#Imagine #JohnLennon #Cover #AcousticCover #Peace #ClassicRock #CoverSong
#Music2024 #AcousticSessions #Beatles #70sMusic #PeaceAnthem #CoverVersion

🔗 Follow AcousticSessions:
[Your social media links]

👍 Love this cover? Hit like and subscribe for more acoustic reimaginings of classic songs!
```

## Cover-Specific Features

- **Attribution Compliance**: Proper songwriter and publisher credits
- **Cover Keywords**: "cover", "acoustic version", "reimagined", etc.
- **Comparison Value**: What makes your version unique
- **Cover Community**: Encourages cover requests and musical discussions
- **Cross-Promotion**: Links to your other covers and original content

## Support

For support, questions, or feedback regarding the Cover Song Description Generator:
- Visit our [documentation](https://docs.crewai.com)
- Reach out to us through our [GitHub repository](https://github.com/joaomdmoura/crewai)
- [Join our Discord](https://discord.com/invite/X4JWnZnxPb)
- [Chat with our docs](https://chatg.pt/DWjSBZn)

Build your cover song audience with AI-powered descriptions that respect originals while showcasing your talent! 🎵🎤
