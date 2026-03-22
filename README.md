# Voice Assistant with Ollama

A Python-based voice assistant that integrates speech recognition, a local large language model via Ollama, and text-to-speech to enable real-time conversational interaction. The system captures spoken input, processes it through a local model, and returns synthesized voice responses.

---

## Overview

This project implements a minimal, extensible architecture for a voice-driven assistant. It operates in a continuous loop, converting speech to text, sending the input to a local LLM, and producing audible responses. Conversation context is maintained during runtime.

---

## Features

* Speech-to-text input using SpeechRecognition
* Local language model inference via Ollama
* Text-to-speech output using pyttsx3
* Session-based conversational memory
* Simple command handling (wake phrase and exit commands)
* Lightweight and modular design

---

## Requirements

### Software

* Python 3.8 or higher
* Ollama installed and running

### Python Dependencies

```bash
pip install ollama pyttsx3 SpeechRecognition pyaudio
```

### System Dependencies

**Linux**

```bash
sudo apt install portaudio19-dev
```

**macOS**

```bash
brew install portaudio
```

**Windows**

* Install PyAudio using prebuilt wheels compatible with your Python version

---

## Model Setup

1. Install Ollama from the official website
2. Pull the required model:

```bash
ollama pull qwen2.5:1.5b-instruct
```

3. Verify installation:

```bash
ollama run qwen2.5:1.5b-instruct
```

---

## Usage

Run the main script:

```bash
python main.py
```

The assistant will initialize and begin listening for input through the system microphone.

---

## Controls

| Input Phrase           | Behavior                        |
| ---------------------- | ------------------------------- |
| "jarvis"               | Returns a wake acknowledgment   |
| "exit", "quit", "stop" | Terminates the program          |
| Any other input        | Processed by the language model |

---

## Architecture

```
Microphone Input
      │
      ▼
Speech Recognition
      │
      ▼
Language Model (Ollama)
      │
      ▼
Text-to-Speech Output
```

---

## Configuration

### Voice Settings

Adjust speech rate and volume:

```python
engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)
```

### Model Parameters

Modify inference behavior:

```python
options = {
    "num_predict": 80,
    "temperature": 0.7
}
```

---

## Limitations

* Relies on external service for speech recognition (Google API)
* No persistent storage of conversation history
* Continuous listening loop without true wake-word detection
* Limited error handling for audio and runtime exceptions

---

## Extensibility

Potential improvements include:

* Integration of offline speech recognition (e.g., Whisper or Vosk)
* Implementation of wake-word detection
* Addition of a graphical user interface
* Command execution layer (system actions, file operations)
* Persistent memory storage
* Streaming or incremental response handling

---

## License

This project is provided under the MIT License.
