# SideClaw 🎩

A personal AI assistant that lives on your servers and respects your privacy.

SideClaw is a self-hosted AI assistant designed for individuals who want the convenience of modern AI without surrendering their data to third-party services. Built with a focus on privacy, security, and extensibility.

## Features

- 🔒 **Privacy-First** - Self-hosted, your data stays on your machines
- 🤖 **Multi-Platform** - Works with Telegram, Discord, Slack, and webhooks
- 🎙️ **Voice Support** - Local speech-to-text with Whisper
- 🔐 **Access Control** - Whitelist users, admin controls, encrypted storage
- 🧠 **Memory** - Remembers context across conversations
- 📎 **File Handling** - Process documents, images, and audio
- ⚡ **Extensible** - Plugin architecture for custom tools

## Quick Start

```bash
# Clone the repository
git clone <repository-url>
cd SideClaw

# Set up environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configure
cp config.yaml.example config/config.yaml
# Edit config.yaml with your API keys

# Run
python -m src.main
```

See [QUICKSTART.md](QUICKSTART.md) for detailed setup instructions.

## Documentation

- [QUICKSTART.md](QUICKSTART.md) - Get running in 10 minutes
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) - Technical architecture
- [docs/PLATFORMS.md](docs/PLATFORMS.md) - Platform-specific setup
- [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md) - Production deployment
- [docs/API.md](docs/API.md) - API reference

## Project Status

Currently in **BMAD Implementation Phase** - building documentation and examples for live testing.

See [docs/bmad/bmad-state.json](docs/bmad/bmad-state.json) for detailed status.

## License

MIT License - See LICENSE file for details.

---

Built with ❤️ for privacy-conscious users.
