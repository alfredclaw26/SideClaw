# SideClaw Quick Start Guide

Get SideClaw running locally in under 10 minutes.

## Prerequisites

- Python 3.11+
- macOS or Linux (Windows WSL2 supported)
- Git

## Quick Setup

### 1. Clone and Enter Directory

```bash
git clone <repository-url>
cd SideClaw
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure SideClaw

```bash
cp config.yaml.example config.yaml
```

Edit `config.yaml` with your settings (see Configuration section below).

### 5. Run Tests

```bash
# Run all tests
pytest

# Run specific test suites
pytest tests/unit/          # Unit tests only
pytest tests/integration/   # Integration tests only
pytest tests/e2e/          # End-to-end tests only
```

### 6. Start SideClaw

```bash
# Development mode
python -m src.main --dev

# Production mode
python -m src.main
```

## Configuration

### Minimum Required Config (`config.yaml`)

```yaml
# Platform Settings
platform:
  name: "telegram"  # or "discord", "slack"
  token: "YOUR_BOT_TOKEN_HERE"

# AI Provider
ai:
  provider: "anthropic"  # or "openai", "local"
  api_key: "YOUR_API_KEY_HERE"
  model: "claude-sonnet-4-6"

# Speech-to-Text (optional but recommended)
stt:
  provider: "local"  # or "openai-whisper"
  model_path: "./models/whisper-base.bin"

# Security
security:
  allowed_users:
    - "@your_telegram_username"
```

### Getting API Keys

#### Telegram Bot Token
1. Message [@BotFather](https://t.me/botfather) on Telegram
2. Send `/newbot` and follow instructions
3. Copy the token to `config.yaml`

#### Anthropic API Key
1. Visit [console.anthropic.com](https://console.anthropic.com)
2. Create an API key
3. Copy to `config.yaml`

#### OpenAI API Key (alternative)
1. Visit [platform.openai.com](https://platform.openai.com)
2. Create an API key
3. Copy to `config.yaml`

## Testing SideClaw Live

### Test 1: Basic Ping

Send a message to your bot:
```
/ping
```

Expected response:
```
🎩 Pong! SideClaw is online.
Version: 0.1.0
Uptime: 00:05:23
```

### Test 2: Text Message

```
Hello SideClaw, what can you do?
```

Expected: A helpful response about capabilities.

### Test 3: Voice Message (if STT configured)

Send a voice message saying:
```
"What's the weather like?"
```

Expected: Transcribed text + AI response.

### Test 4: Security Check

From an unauthorized account, send:
```
Hello
```

Expected: No response (security working) or "Access denied" message.

### Test 5: File Upload

Upload a `.txt` file with content:
```
Summarize this document for me.
```

Expected: File processed and content analyzed.

## Development Commands

```bash
# Run with hot reload
python -m src.main --dev --reload

# Run with debug logging
python -m src.main --debug

# Run specific module
python -m src.platforms.telegram

# Format code
black src/ tests/

# Type checking
mypy src/

# Lint
ruff src/ tests/
```

## Project Structure

```
SideClaw/
├── config/
│   └── config.yaml          # Your configuration
├── docs/
│   └── bmad/
│       └── bmad-state.json  # BMAD tracking
├── src/
│   ├── ai/                  # AI provider integrations
│   ├── audio/               # Audio processing
│   ├── platforms/           # Platform connectors (Telegram, etc.)
│   ├── security/            # Authentication & authorization
│   ├── storage/             # Data persistence
│   ├── stt/                 # Speech-to-text
│   └── main.py              # Entry point
├── tests/
│   ├── e2e/                 # End-to-end tests
│   ├── integration/         # Integration tests
│   └── unit/                # Unit tests
├── config.yaml.example      # Configuration template
├── QUICKSTART.md           # This file
└── requirements.txt        # Python dependencies
```

## Next Steps

1. ✅ SideClaw is running
2. Read `docs/ARCHITECTURE.md` for technical details
3. Read `docs/PLATFORMS.md` for platform-specific setup
4. Customize `config.yaml` for your needs
5. Deploy to your server (see `docs/DEPLOYMENT.md`)

## Getting Help

- Check [Troubleshooting](#troubleshooting) below
- Open an issue on GitHub
- Contact: alfredclaw26@gmail.com

---

## Troubleshooting

### Installation Issues

#### "No module named 'xyz'"

```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall requirements
pip install -r requirements.txt
```

#### "Permission denied" when installing

```bash
# Use user install (not recommended for venv)
pip install --user -r requirements.txt

# Or fix permissions
sudo chown -R $USER:$USER .
```

### Configuration Issues

#### "Config file not found"

```bash
# Ensure config.yaml exists
ls config/config.yaml

# Copy from example if missing
cp config.yaml.example config/config.yaml
```

#### "Invalid API key" errors

1. Check `config.yaml` has correct API keys
2. Verify keys are active in provider dashboard
3. Ensure no extra spaces or quotes in YAML

```yaml
# Correct
api_key: "sk-ant-api03-..."

# Incorrect (extra space)
api_key: " sk-ant-api03-..."
```

### Runtime Issues

#### "Address already in use"

Another process is using the port:

```bash
# Find the process
lsof -i :8080

# Kill it (replace PID)
kill -9 <PID>

# Or use a different port in config.yaml
server:
  port: 8081
```

#### "Connection refused" to Telegram

1. Check internet connection
2. Verify bot token is correct
3. Check if Telegram is blocked (some networks)
4. Try with VPN if necessary

#### Bot not responding to messages

1. Check logs: `tail -f logs/sideclaw.log`
2. Verify bot token in `config.yaml`
3. Ensure bot is started (no startup errors)
4. Check if user is in `allowed_users` list

#### Voice messages not working

1. Verify STT configuration in `config.yaml`
2. Check whisper model file exists at `model_path`
3. Ensure ffmpeg is installed:
   ```bash
   ffmpeg -version
   ```
4. Check audio file permissions

### Platform-Specific Issues

#### macOS: "Operation not permitted"

Grant Terminal/iTerm permission:
- System Settings → Privacy & Security → Files and Folders
- Add your terminal app

#### Linux: "Port binding failed"

```bash
# Use port > 1024 (no root needed)
# Or allow port binding:
sudo setcap 'cap_net_bind_service=+ep' $(which python3)
```

#### Windows WSL: Audio issues

STT may not work in WSL due to audio limitations:
1. Use Windows native Python instead
2. Or disable STT in config: `stt: enabled: false`

### Test Failures

#### Tests fail with "Module not found"

```bash
# Ensure you're in project root
cd /path/to/SideClaw

# Install test dependencies
pip install -r requirements-dev.txt

# Run with PYTHONPATH
PYTHONPATH=src pytest
```

#### E2E tests fail

1. Ensure `config.yaml` is properly configured
2. Check that test credentials are valid
3. Some E2E tests need real API keys (not mocked)

### Performance Issues

#### High CPU usage

1. Reduce STT model size (use `tiny` or `base` instead of `large`)
2. Limit concurrent requests in `config.yaml`:
   ```yaml
   server:
     max_workers: 2
   ```

#### Slow responses

1. Check AI provider latency
2. Enable response caching in `config.yaml`
3. Use faster STT model

### Debug Mode

Enable detailed logging:

```yaml
logging:
  level: DEBUG
  file: logs/debug.log
```

Run with debug flag:
```bash
python -m src.main --debug
```

### Still Stuck?

1. Collect logs from `logs/sideclaw.log`
2. Check GitHub Issues for similar problems
3. Create a new issue with:
   - SideClaw version
   - OS and Python version
   - Relevant log excerpts
   - Steps to reproduce

---

**Last Updated:** 2026-02-26  
**Version:** 0.1.0 (Implementation Phase)
