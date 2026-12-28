# REC: YouTube and downloaded media in HELM

The V1 [media wire contract](media-wire.md) defines the HTTP and hub interfaces. The planned StrictDoc traces are split by owner: [REC software](rec-media-software.sdoc) and [verification](rec-media-verification.sdoc), [NOC software](noc-media-software.sdoc) and [verification](noc-media-verification.sdoc), and [HELM software](helm-media-software.sdoc) and [verification](helm-media-verification.sdoc). Suffix `000` under the HELM media prefixes traces the amended `RF-SYS-HELM-002` parity gate. `Refines` and `Verifies` links record allocations and planned checks, not implementation or passing results.

This slice of `RF-SYS-053` complements [RSS](rec-capability-map.md). The linked StrictDoc documents define acceptance. Numbers below are suffixes under the indicated system requirement prefix. These are planned capabilities; verification descriptions are not results.

| Capability | Responsibility | Depends on | Requirements |
|---|---|---|---|
| `youtube-account` | REC authentication and isolation | Existing REC service | [REC](rec-youtube.sdoc) 009–010, 022–025 |
| `youtube-catalog` | Discover and refresh playlists every four hours or on demand, with shared retry limits | youtube-account | REC 003–008, 028 |
| `media-library` | REC representations, retention and storage | Existing REC service | [REC](rec-media.sdoc) 016–019 |
| `media-acquisition` | Explicit YouTube download, one muxed file up to 720p | youtube-catalog, media-library | REC 011–015, 020–021 |
| `media-transfer` | Authorized bounded downloads through NOC | media-library, existing hub | [NOC-MEDIA](noc-media.sdoc) 001–006 |
| `media-replication` | HELM projection through NOC | youtube-catalog, media-library | [HELM-MEDIA](helm-media.sdoc) 004–005 |
| `youtube-browser` | News and YouTube navigation and selection | media-replication | HELM-MEDIA 001–003, 006 |
| `media-storage` | Device copies separate from caches | Existing HELM profile storage | HELM-MEDIA 012–013 |
| `media-downloads` | REC and device jobs, including one-command acquisition and transfer | media-acquisition, media-transfer, media-storage | HELM-MEDIA 007–011 |
| `media-playback` | Application-wide player and downloaded-only queues | media-storage | HELM-MEDIA 014–026 |
| `media-continuity` | REC-owned viewing state, history and eligible resume across devices and playback modes | media-library, media-playback, media-replication | REC 026–027; HELM-MEDIA 027–030 |

Start the provider, library and device storage independently. Build catalog and acquisition alongside transfer and local fixture playback, then combine browsing, downloads and continuity. Apply `RF-SYS-045`, `RF-SYS-071` and `RF-SYS-HELM-001`–`003` throughout. Verify both browser and native clients, including legacy iOS. Never treat a browser result as device evidence.

## Direction for subsequent software requirements

- Begin with system yt-dlp, isolated from personal settings. REC may manage its own version later. Select compatible sources at or below 720p before transfer (Retro-DLP Medium), not a larger source followed by resizing. Target one MP4 containing H.264 video and AAC audio per YouTube video. Use FFmpeg on REC to mux separate tracks when necessary and FFprobe to check the combined file before caching it. Verify actual target playback. HELM downloads the finished file unchanged; Audio Only is a presentation mode, not a separate download.
- Reserve `$XDG_CONFIG_HOME/refainery/rec/youtube.cookies.txt` (default `~/.config/refainery/rec/youtube.cookies.txt`). Establish unconditional chezmoi exclusion before provisioning. Use only synthetic credentials and provider fixtures in tests. Keep acquired files in private REC state.
- Copy `Retro-DLP/source/gui/iOS/player/` into HELM with applicable resources, notices and tests. Adapt `RDLPDownloadedPlayerViewController` for session integration, not its local bookmark database. Maintain an independent, manually managed UIKit/AVFoundation fork, not a shared library or dependency. Retain legacy deployment targets. Use browser media facilities for WASM and keep large payloads outside the in-memory SQLite mirror.
- Keep Retro-DLP's `RDLPPlayerContent.h` boundaries in the shared policy. A short song can be viewed without being resumable. HELM owns live transport and local copy availability, not a second playback history. A disconnected client can queue changes for REC; only REC settles shared state.

No remote or progressive playback, implicit downloads, automatic pruning, playlist editing, provider history writes or browser cold-start offline bootstrap in this slice. Byte ranges support transfer recovery, not streaming.
