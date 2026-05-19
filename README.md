Markdown
# 🌌 Local Real-Time AI Voice Astrology Agent

An ultra-low-latency, real-time AI Voice Assistant that acts as a wise and compassionate Astrologer. Built using the modern **LiveKit Agents SDK**, this containerized application captures microphone streams over local WebRTC channels, processes logic with advanced Voice Activity Detection (VAD), and utilizes OpenAI models to reason out astrological dialogue and speak back instantaneously.

---

## 🛠️ System Architecture

The application runs entirely on your local workstation via a synchronized three-tier network loop:

```text
 [ Microphone Input ] ---> [ Local Python Process ] (agent.py via Silero VAD)
                                 |
                                 | (Handshake validation using 32+ char HMAC Keys)
                                 v
 [ Docker Container ] <====== [ Local WebSockets ws://127.0.0.1:7880 ]
 (livekit-server)                |
                                 | (Generates low-latency voice responses)
                                 v
                           [ OpenAI API ] ---> [ Whisper STT | GPT-4o-mini | OpenAI TTS ]
Infrastructure Layer (Docker SFU): Runs a localized Selective Forwarding Unit (livekit-server) to handle real-time audio routing.

Logic & Automation Layer (Python SDK Core): A background worker client that intercept session hooks, tracks vocal patterns via Silero VAD, and updates the conversation pipeline state.

Cognitive & Synthesis Layer (OpenAI Cluster): Operates Whisper Speech-to-Text, GPT-4o-mini text generation, and OpenAI Text-to-Speech audio streaming.
