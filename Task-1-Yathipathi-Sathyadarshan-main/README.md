# DecodeLabs AI Rule-Based Chatbot (Project 1)

This project is a deterministic, rule-based AI chatbot developed for the DecodeLabs AI Internship. It acts as a "System 2: Logic Engine" demonstrating control flow, input sanitization, dictionary-based O(1) knowledge lookup, and fallback handling mechanisms.

## Features
- **Continuous Input Loop:** Keeps the conversation running until an exit command is given.
- **Input Sanitization:** Automatically formats inputs (lowercasing, stripping whitespace) to ensure reliable matching.
- **O(1) Knowledge Base:** Uses a Python dictionary for immediate response retrieval.
- **Smart Keyword Matching:** Falls back to keyword matching if an exact phrase isn't found.
- **Aesthetic Terminal UI:** Includes colorful text outputs, an ASCII banner, and simulated typing delays.

## Prerequisites
- **Python 3.x:** Ensure Python is installed on your system. No external libraries or dependencies are required as the script only uses Python's built-in `os`, `sys`, and `time` modules.

## How to Run in Visual Studio Code (VS Code)

1. **Open the Folder:**
   - Open Visual Studio Code.
   - Go to `File` > `Open Folder...` and select the project folder (e.g., `e:\decode lab project1`).

2. **Open the File:**
   - In the Explorer pane on the left, click on `chatbot.py` to open it in the editor.

3. **Run the Script:**
   - **Method A (Play Button):** Click the "Run Python File" (Play) button located in the top-right corner of the editor.
   - **Method B (Terminal):** 
     - Open an integrated terminal in VS Code by going to `Terminal` > `New Terminal` (or by pressing `` Ctrl + ` ``).
     - In the terminal, type the following command and press Enter:
       ```bash
       python chatbot.py
       ```
       *(Note: If `python` doesn't work, try `python3` or `py` depending on your Windows setup)*.

4. **Interact:**
   - The chatbot will start in the integrated terminal. You can type commands like `hello`, `help`, or `decodelabs` and press Enter to chat.
   - Type `exit` or `quit` to stop the chatbot.
