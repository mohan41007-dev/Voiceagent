import os
import asyncio
from dotenv import load_dotenv
from livekit import agents
from livekit.agents import JobContext, WorkerOptions, cli
from livekit.agents.voice import Agent, AgentSession
from livekit.plugins import openai, silero

# Load your OpenAI API key from the .env file
load_dotenv()

class AstroVoiceAgent(Agent):
    def __init__(self) -> None:
        super().__init__(
            # Set the AI's core instructions and spiritual personality
            instructions="""
            You are a wise, empathetic, and compassionate AI Astrologer. 
            Speak naturally and keep your responses concise, comforting, and clear for a spoken conversation.
            """,
            # 1. Speech-to-Text conversion (Converts your microphone audio to text)
            stt=openai.STT(),
            # 2. The core processing brain (GPT-4o-mini is ultra-fast for real-time voice response times)
            llm=openai.LLM(model="gpt-4o-mini"),
            # 3. Text-to-Speech vocal output (Converts AI text back to streaming audio)
            tts=openai.TTS()
        )

    async def on_enter(self) -> None:
        """This function executes the second a user enters the audio channel."""
        self.session.generate_reply()

async def entrypoint(ctx: JobContext):
    print(f"Connecting to live video/audio room: {ctx.room.name}")
    await ctx.connect()
    
    # Initialize the video/audio agent session wrapper with Voice Activity Detection (VAD)
    session = AgentSession(vad=silero.VAD.load())
    
    # Boot the agent worker inside the streaming room
    await session.start(agent=AstroVoiceAgent(), room=ctx.room)

if __name__ == "__main__":
    import sys
    
    # Check if you ran the script with "console" mode
    if len(sys.argv) > 1 and sys.argv[1] == "console":
        # Fires up LiveKit's text-only chat emulator directly in your current terminal pane
        cli.run_app(
            WorkerOptions(
                entrypoint_fnc=entrypoint,
                ws_url="ws://127.0.0.1:7880",
                api_key="my_dev_key_identifier_string_32",
                api_secret="supersecretproductionkey32characterslong!"
            )
        )
    else:
        # Default behavior for standard multi-user WebRTC routing jobs
        cli.run_app(
            WorkerOptions(
                entrypoint_fnc=entrypoint,
                ws_url="ws://127.0.0.1:7880",
                api_key="my_dev_key_identifier_string_32",
                api_secret="supersecretproductionkey32characterslong!"
            )
        )