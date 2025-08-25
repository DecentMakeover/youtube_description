# AI Model Configuration Guide

This guide shows you how to configure different AI models for the YouTube Description Generator.

## Current Default: OpenAI

The system currently uses **OpenAI** by default. You can switch to other models by following the configuration steps below.

## Setup Options

### 1. OpenAI (Current Default) 🤖

**Required:** OpenAI API Key

Create a `.env` file in the `description` directory:
```bash
# .env file
OPENAI_API_KEY=your_openai_api_key_here
```

**Available Models:**
- `gpt-4` (Recommended for best quality)
- `gpt-4-turbo`
- `gpt-3.5-turbo` (Faster, cheaper)

### 2. Google Gemini 🌟

**Required:** Google API Key

Create a `.env` file:
```bash
# .env file
GOOGLE_API_KEY=your_google_api_key_here
LLM_MODEL=gemini-pro
```

**Available Models:**
- `gemini-pro` (Recommended)
- `gemini-pro-vision`

### 3. Anthropic Claude 🧠

**Required:** Anthropic API Key

Create a `.env` file:
```bash
# .env file
ANTHROPIC_API_KEY=your_anthropic_api_key_here
LLM_MODEL=claude-3-sonnet-20240229
```

**Available Models:**
- `claude-3-sonnet-20240229` (Recommended)
- `claude-3-haiku-20240307` (Faster, cheaper)
- `claude-3-opus-20240229` (Most capable)

### 4. Local Models (Ollama) 🏠

**Required:** Ollama installed locally

Create a `.env` file:
```bash
# .env file
LLM_MODEL=llama2
OLLAMA_BASE_URL=http://localhost:11434
```

**Available Models:**
- `llama2`
- `llama2:13b`
- `mistral`
- `codellama`

## Advanced Configuration

### Custom Model Configuration

You can also configure models directly in the CrewAI configuration. Create a `crewai.yaml` file:

```yaml
# crewai.yaml
llm:
  provider: openai  # or google, anthropic, ollama
  model: gpt-4
  api_key: ${OPENAI_API_KEY}
  
# Alternative configurations:
# llm:
#   provider: google
#   model: gemini-pro
#   api_key: ${GOOGLE_API_KEY}

# llm:
#   provider: anthropic
#   model: claude-3-sonnet-20240229
#   api_key: ${ANTHROPIC_API_KEY}
```

### Model Comparison

| Model | Speed | Quality | Cost | Best For |
|-------|-------|---------|------|----------|
| GPT-4 | Medium | Excellent | High | Best quality descriptions |
| GPT-3.5 | Fast | Good | Low | Budget-friendly option |
| Gemini Pro | Fast | Very Good | Low | Good balance |
| Claude Sonnet | Medium | Excellent | Medium | Creative content |
| Local Models | Slow | Good | Free | Privacy-focused |

## Getting API Keys

### OpenAI
1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up/Login
3. Go to API Keys section
4. Create a new API key

### Google Gemini
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with Google account
3. Create a new API key

### Anthropic
1. Go to [Anthropic Console](https://console.anthropic.com/)
2. Sign up/Login
3. Go to API Keys section
4. Create a new API key

## Testing Your Configuration

After setting up your API key, test it:

```bash
# Test with a single song
python src/description/main.py "Imagine by John Lennon" "TestArtist"

# Or use the web interface
python web_app.py
```

## Troubleshooting

### Common Issues

**"AuthenticationError: OpenAIException"**
- Check your API key is correct
- Ensure the `.env` file is in the right location
- Verify your API key has sufficient credits

**"Model not found"**
- Check the model name spelling
- Ensure the model is available in your API plan
- Try a different model variant

**"Rate limit exceeded"**
- Wait a few minutes before retrying
- Consider upgrading your API plan
- Use a faster/cheaper model for testing

### Environment Variable Priority

The system checks for API keys in this order:
1. Environment variables (set in `.env` file)
2. System environment variables
3. CrewAI configuration file

## Cost Optimization

### For Development/Testing
- Use `gpt-3.5-turbo` or `gemini-pro` (cheaper)
- Use local models like Ollama (free)

### For Production
- Use `gpt-4` or `claude-3-sonnet` (better quality)
- Monitor API usage and costs
- Consider batch processing to reduce API calls

## Security Notes

⚠️ **Important Security Tips:**
- Never commit your `.env` file to version control
- Use environment variables instead of hardcoding API keys
- Regularly rotate your API keys
- Monitor your API usage for unexpected charges

The `.env` file is already in `.gitignore` to prevent accidental commits.
