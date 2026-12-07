# Kelnix AI Clip Studio

An extensible, self-hostable video repurposing platform for Kelnix. Upload long-form video, prepare it for AI-assisted highlight selection, and render short-form clips for TikTok, Instagram Reels, YouTube Shorts, and Facebook.

## Project status

This repository starts with a deployable API foundation and a Docker-based video worker. The first milestone is reliable upload, media inspection, and FFmpeg rendering. AI transcription, highlight ranking, speaker tracking, and the review dashboard are designed as pluggable stages rather than hard-coded vendor dependencies.

## Architecture

- **API:** FastAPI (Python) for uploads, jobs, and health checks.
- **Video engine:** FFmpeg/ffprobe for media inspection, trimming, scaling, and export.
- **AI adapters:** separate modules for transcription, highlight selection, and optional face tracking.
- **Worker:** background processing service; can run on a CPU server, with optional GPU-backed model workers later.
- **Storage:** local volume for development; object storage can be added for production.

## Quick start

Requirements: Docker Engine and Docker Compose.

```bash
cp .env.example .env
docker compose up --build
```

API health check: http://localhost:8000/health

API docs: http://localhost:8000/docs

Uploaded files are stored in the Docker volume mounted at `/data`. Do not expose the API publicly until authentication, upload limits, and private storage are configured.

## SSH access

Clone using SSH after adding your **public** SSH key to your GitHub account:

```bash
ssh -T git@github.com
git clone git@github.com:Jonathan97k/kelnixRDP.git
cd kelnixRDP
```

Generate a key on your own computer if needed:

```bash
ssh-keygen -t ed25519 -C "kelnix-rdp"
```

Add the contents of `~/.ssh/id_ed25519.pub` to GitHub → Settings → SSH and GPG keys. Never upload or share the private key (`id_ed25519`).

## API

- `GET /health` — service status and FFmpeg availability.
- `POST /api/v1/uploads` — upload a video (multipart field: `file`); returns a media ID and saved path.

## Roadmap

1. Upload and validate video files.
2. Extract audio and transcribe with a configurable Whisper-compatible adapter.
3. Rank candidate moments using transcript, silence, and scene-change signals.
4. Render vertical clips with captions and safe framing.
5. Add review/approval UI, project management, and delivery.
6. Add optional GPU workers and cloud object storage.

## Security notes

- Keep secrets in environment variables; never commit `.env`, API keys, model credentials, or SSH private keys.
- Use HTTPS, authentication, per-user authorization, file-size limits, and malware scanning before production.
- Treat uploaded media and generated transcripts as private user data.
