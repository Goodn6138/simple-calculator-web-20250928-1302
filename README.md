# Simple Calculator Web Application

This repository contains a minimal **calculator** web app built with **Flask** (Python) for the backend and **plain JavaScript** for the frontend.

## Project Structure

```
.
├── app.py                # Flask server that serves the HTML and static files
├── index.html            # Basic frontend with two inputs and a button
├── static/
│   └── script.js         # JavaScript containing the `calculateSum` function
├── requirements.txt      # Python dependencies (Flask)
└── README.md             # Project overview (this file)
```

## How It Works

1. **Frontend** (`index.html` + `static/script.js`)
   - Two number inputs let the user enter values.
   - When the *Calculate Sum* button is clicked, the JavaScript function `calculateSum(a, b)` (provided in the task) is called.
   - The result is displayed below the button.

2. **Backend** (`app.py`)
   - A very small Flask app serves `index.html` at the root URL (`/`).
   - All static assets (e.g., `script.js`) are served from the `/static/` route.
   - No server‑side calculation is needed for this simple demo, but the Flask setup makes it easy to extend the app (e.g., add API endpoints).

## Setup & Running

```bash
# 1. Clone the repository
git clone <repo-url>
cd <repo-directory>

# 2. Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # On Windows use `venv\Scripts\activate`

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the Flask server
python app.py
```

Open your browser and navigate to `http://localhost:5000` to see the calculator.

## Extending the Application

- **Server‑side calculation**: Add a `/api/sum` POST endpoint that receives JSON `{ "a": ..., "b": ... }` and returns `{ "result": ... }`.
- **Styling**: Replace the inline `<style>` block with a separate CSS file.
- **Frameworks**: Swap vanilla JS for a framework like React or Vue if you need more complex UI interactions.

---

*This project demonstrates the integration of the supplied JavaScript snippet into a functional web app while using Flask as a lightweight backend.*