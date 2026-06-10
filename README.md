# 👟 AI Shoe Designer

An interactive AI-powered shoe design studio built with **Streamlit**, **LangChain**, **Ollama (Llama 3.2)**, **DuckDuckGo search**, and **Stable Diffusion**.  
The app lets users describe a shoe idea in natural language, ask about current shoe trends, and automatically generate a visual shoe concept once the design conversation is complete.

## ✨ Features

- **Conversational shoe design**
  - Chat with an AI assistant that asks guided questions about shoe type, color, materials, texture, details, style, and artistic direction.
- **Conversation memory**
  - Uses short-term chat memory so the assistant can continue the discussion naturally across messages.
- **Trend-aware responses**
  - Detects trend-related queries and fetches relevant snippets from DuckDuckGo before summarizing them.
- **Streaming responses**
  - Streams assistant output in the Streamlit interface for a more interactive feel.
- **Automatic prompt generation**
  - Converts the completed conversation into a concise image-generation prompt.
- **AI image generation**
  - Generates a shoe concept image using Stable Diffusion and saves it locally in the `generated_images/` folder.
- **Clean Streamlit UI**
  - Simple chat-based interface with image output displayed inside the app.

## 🧠 How it works

1. The user starts a conversation in Streamlit.
2. `agents.py` uses an Ollama-hosted Llama 3.2 model to:
   - ask design questions,
   - maintain conversation context,
   - generate the final prompt for image creation,
   - summarize trend search results.
3. `retriever.py` searches DuckDuckGo for current trend-related information.
4. `generate.py` loads a Stable Diffusion pipeline and creates the final shoe image.
5. The generated image is saved locally and shown in the app.

## 🏗️ Project Structure

```bash
AI-Shoe-Designer/
│
├── app.py                 # Main Streamlit app
├── agents.py              # LLM agents and conversation logic
├── generate.py            # Stable Diffusion image generation
├── retriever.py           # DuckDuckGo trend search helper
├── requirements.txt      # Python dependencies
└── generated_images/      # Output images are saved here
```

## 🚀 Tech Stack

- **Frontend:** Streamlit
- **LLM orchestration:** LangChain
- **Local LLM:** Ollama with `llama3.2:3b`
- **Image generation:** Stable Diffusion (`stabilityai/stable-diffusion-2-1`)
- **Trend retrieval:** DuckDuckGo Search
- **Core libraries:** PyTorch, Diffusers, Transformers, Pillow

## 📦 Installation

### 1) Clone the repository

```bash
git clone https://github.com/<your-username>/AI-Shoe-Designer.git
cd AI-Shoe-Designer
```

### 2) Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows**
```bash
.venv\Scripts\activate
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Install and start Ollama

This project uses a local Ollama model:

```bash
ollama pull llama3.2:3b
ollama serve
```

Make sure Ollama is running before launching the app.

### 5) Run the Streamlit app

```bash
streamlit run app.py
```

## 💡 Usage

- Open the app in your browser.
- Start describing the shoe you want to create.
- The assistant will ask follow-up questions until it has enough detail.
- When the assistant outputs `READY_TO_GENERATE`, the app builds an image prompt and generates the shoe design.
- If you ask about trends using words like **trend**, **trending**, **latest**, **popular**, or **what's hot**, the app searches DuckDuckGo and summarizes the results.

## 🎨 Example workflow

**User:**  
“Design a futuristic sneaker in matte black and silver with mesh and metallic accents.”

**Assistant:**  
Asks follow-up questions about sole shape, texture, camera style, and design details.

**When complete:**  
The app generates a prompt like:

```text
photorealistic generate a shoe in futuristic sneaker, matte black and silver, mesh upper, metallic accents, clean sculpted sole, premium futuristic styling
```

Then Stable Diffusion creates the final shoe concept image.

## ⚙️ Key files

### `app.py`
Main Streamlit interface. Handles:
- chat input,
- message history,
- trend query detection,
- prompt generation trigger,
- image display.

### `agents.py`
Contains:
- `StreamlitCallbackHandler` for streaming tokens,
- `agent1_respond()` / `agent1_respond_stream()` for design discussion,
- `agent2_generate_prompt()` / `agent2_generate_prompt_stream()` for final prompt creation,
- `generate_trend_summary()` for summarizing search results.

### `generate.py`
Loads Stable Diffusion once and exposes `generate_image()` to create a local image file.

### `retriever.py`
Contains `search_duckduckgo()` to fetch search snippets for trend-related prompts.

## 🧪 Notes

- The app is designed for **local model execution**, so system performance depends on your CPU/GPU and available RAM/VRAM.
- `generate.py` downloads and loads `stabilityai/stable-diffusion-2-1` the first time it runs.
- Output images are stored in the `generated_images/` folder.
- The prompt generation logic is intentionally constrained to keep prompts short and image-model friendly.

## 🛠️ Troubleshooting

### Ollama connection issue
Make sure Ollama is installed, running, and that the `llama3.2:3b` model is available.

### Slow image generation
Stable Diffusion is resource-intensive. Use a GPU-enabled environment for better performance.

### Empty generated image path
This usually means the diffusion pipeline failed. Check the terminal logs for errors related to PyTorch, CUDA, or model loading.

### Missing dependencies
Reinstall requirements:

```bash
pip install -r requirements.txt
```

## 📈 Future improvements

- Add a dedicated intent classifier for more robust routing.
- Store generated designs and prompts in a database.
- Add image reference upload support.
- Provide multiple design variations per prompt.
- Add download and share buttons for generated shoes.
- Improve prompt engineering for more realistic footwear outputs.

## 📄 License

Add your preferred license here before publishing to GitHub.

---

Built for creative shoe ideation, conversational design, and AI-generated footwear visualization.
