# Processing architecture

The pipeline is intentionally split into replaceable stages:

1. **Ingest:** validate extension, size, and media metadata; store original media privately.
2. **Transcription:** use a Whisper-compatible provider or self-hosted faster-whisper worker. Keep timestamps for every segment.
3. **Candidate discovery:** combine transcript semantics, speech activity, pauses, scene changes, and optional audio emphasis to propose clip boundaries.
4. **Highlight scoring:** rank candidates for hook strength, completeness, context, and duration. A human should be able to override the ranking.
5. **Reframing:** use face/person tracking where available; fall back to a centered crop when tracking confidence is low.
6. **Rendering:** FFmpeg creates 9:16, 1:1, and 16:9 exports with burned-in or sidecar captions.
7. **Review and delivery:** store versions, approvals, and export metadata.

## Deployment profiles

- **Development / low budget:** CPU-only API and FFmpeg worker.
- **AI worker:** separate machine/container for transcription and vision models; GPU is optional, not required for initial API development.
- **Production:** private object storage, a durable queue, database-backed jobs, authentication, rate limits, and HTTPS.

Do not run untrusted uploaded media through publicly exposed processing services without resource limits and isolation.
