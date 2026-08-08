"""
Prompt Chaining for Summarization using Flask and Ollama
=========================================================
This beginner-friendly application demonstrates the "Prompt Chaining"
pattern. It processes long text through 3 sequential LLM steps:

  Long Text
     ↓
  Step 1: Extract Important Points
     ↓
  Step 2: Create a Short Summary
     ↓
  Step 3: Improve and Format the Summary
     ↓
  Final Summary
"""

import json
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Ollama local API default endpoint
OLLAMA_API_URL = "http://127.0.0.1:11434/api/generate"
OLLAMA_TAGS_URL = "http://127.0.0.1:11434/api/tags"


def call_ollama(prompt: str, model: str = "llama3") -> str:
    """
    Sends a prompt to the local Ollama LLM and returns the generated text response.

    :param prompt: The instruction/text to send to the model.
    :param model: The Ollama model name (e.g. llama3, llama3.2, mistral, phi3).
    :return: The generated response as a string.
    """
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False  # Return the complete response at once
    }

    try:
        response = requests.post(
            OLLAMA_API_URL,
            json=payload,
            timeout=120  # generous timeout for local LLM generation
        )

        if response.status_code == 404:
            raise RuntimeError(
                f"Model '{model}' not found in Ollama. "
                f"Please run `ollama pull {model}` in your terminal."
            )

        if response.status_code != 200:
            raise RuntimeError(
                f"Ollama returned error code {response.status_code}: {response.text}"
            )

        data = response.json()
        return data.get("response", "").strip()

    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            "Could not connect to Ollama. Make sure Ollama is installed and running "
            "locally at http://127.0.0.1:11434 (Run 'ollama serve' in your terminal)."
        )
    except requests.exceptions.Timeout:
        raise RuntimeError(
            "Ollama request timed out. Local LLMs may take longer on older hardware. "
            "Try using a smaller model like 'llama3.2:1b' or 'phi3'."
        )


@app.route("/")
def index():
    """Serves the main web interface."""
    return render_template("index.html")


@app.route("/api/models", methods=["GET"])
def get_installed_models():
    """
    Checks if Ollama is running and lists all locally installed models.
    """
    try:
        res = requests.get(OLLAMA_TAGS_URL, timeout=3)
        if res.status_code == 200:
            data = res.json()
            models = [m.get("name") for m in data.get("models", [])]
            return jsonify({
                "running": True,
                "models": models
            })
    except Exception:
        pass

    return jsonify({
        "running": False,
        "models": []
    })


@app.route("/api/summarize", methods=["POST"])
def summarize():
    """
    Executes the 3-step Prompt Chaining pipeline:
      Step 1: Extract important bullet points from the raw text.
      Step 2: Draft a short cohesive summary from those bullet points.
      Step 3: Refine, improve language, and polish into a final summary.
    """
    data = request.get_json() or {}
    original_text = data.get("text", "").strip()
    model = data.get("model", "llama3").strip() or "llama3"

    if not original_text:
        return jsonify({
            "success": False,
            "error": "Please enter or paste some text to summarize."
        }), 400

    try:
        # =====================================================================
        # STEP 1: Extract Important Points
        # =====================================================================
        prompt_step1 = (
            "You are a helpful reading assistant.\n"
            "Read the following text carefully and extract the 4 to 6 most important key points.\n"
            "Present them as clear, concise bullet points.\n\n"
            "--- TEXT ---\n"
            f"{original_text}\n"
            "--- KEY POINTS ---"
        )
        step1_points = call_ollama(prompt_step1, model=model)

        # =====================================================================
        # STEP 2: Create a Short Draft Summary from Step 1 Key Points
        # =====================================================================
        prompt_step2 = (
            "You are a summarization assistant.\n"
            "Based ONLY on the following extracted key points, write a coherent and concise draft summary.\n"
            "Keep the summary to 1 or 2 paragraphs maximum.\n\n"
            "--- KEY POINTS ---\n"
            f"{step1_points}\n"
            "--- DRAFT SUMMARY ---"
        )
        step2_draft = call_ollama(prompt_step2, model=model)

        # =====================================================================
        # STEP 3: Improve, Polish, and Format the Summary from Step 2
        # =====================================================================
        prompt_step3 = (
            "You are an expert editor.\n"
            "Review the following draft summary. Improve the clarity, flow, tone, and conciseness.\n"
            "Ensure the language is polished and professional, with no repetitive phrasing.\n"
            "Provide only the final polished summary without introductory conversational filler.\n\n"
            "--- DRAFT SUMMARY ---\n"
            f"{step2_draft}\n"
            "--- FINAL POLISHED SUMMARY ---"
        )
        step3_final = call_ollama(prompt_step3, model=model)

        # Return all intermediate outputs along with the original text
        return jsonify({
            "success": True,
            "model_used": model,
            "original_text": original_text,
            "step1_points": step1_points,
            "step2_draft": step2_draft,
            "step3_final": step3_final
        })

    except RuntimeError as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500
    except Exception as e:
        return jsonify({
            "success": False,
            "error": f"An unexpected error occurred: {str(e)}"
        }), 500


if __name__ == "__main__":
    print("=======================================================")
    print(" Prompt Chaining Summarizer - Web App Running")
    print(" Open your browser at: http://127.0.0.1:5000")
    print(" Make sure Ollama is running in background (`ollama serve`)")
    print("=======================================================")
    app.run(host="127.0.0.1", port=5000, debug=True)
