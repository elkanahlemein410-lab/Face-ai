FaceLive AI — starter project

A responsive browser app with reference-image upload, camera preview, local video recording,
and a FastAPI backend. This starter does not perform realistic AI face replacement yet.
It provides the UI and API seam for an authorized real-time inference provider.


Run locally

python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload

Open http://127.0.0.1:8000


Deploy on Render


Create a GitHub repository named facelive-ai.

Upload the contents of this folder (not the ZIP itself).

In Render, choose New + → Blueprint and select the repository.

Render reads render.yaml and deploys the web service.

Open the generated HTTPS URL. Camera access requires HTTPS (localhost also works).


AI integration

The current browser preview intentionally displays the user's own camera feed. To add
realistic face transformation, connect a reputable provider or a self-hosted model that
explicitly permits this use. Implement the provider call server-side; never put API keys
in browser JavaScript. For low latency, use a GPU inference host and a WebRTC-compatible
streaming pipeline. The free Render web service is not a GPU inference server.


Privacy and consent


Only use reference images you own or have explicit permission to use.

Clearly disclose that the output is AI-generated/altered.

Do not use this app to impersonate someone, deceive viewers, or bypass identity checks.

This starter does not save uploaded reference images or record video on the server.

Recording happens locally in the browser and is downloaded by the user.

