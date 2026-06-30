import os
import sys
import time

# Ensure stdout handles Unicode/Emojis correctly on Windows terminals
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# Enable virtual terminal processing for ANSI escape sequences on Windows
if os.name == 'nt':
    os.system("")

# Color Constants for Terminal Styling
COLOR_PRIMARY = "\033[94m"   # Blue
COLOR_SUCCESS = "\033[92m"   # Green
COLOR_INFO = "\033[96m"      # Cyan
COLOR_WARNING = "\033[93m"   # Yellow
COLOR_ALERT = "\033[91m"     # Red
COLOR_BOLD = "\033[1m"       # Bold
COLOR_RESET = "\033[0m"      # Reset

def slow_print(text, delay=0.01, color=COLOR_RESET):
    """Prints characters with a subtle delay to simulate processing/typing."""
    sys.stdout.write(color)
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(COLOR_RESET + "\n")

# ASCII Art Banner for a professional first impression (using raw string to prevent syntax warnings)
BANNER_TEXT = r"""======================================================================
    ____                     __      __          __          
   / __ \___  _________  ___/ /___  / /   ____ _/ /_  _____  
  / / / / _ \/ ___/ __ \/ __  / _ \/ /   / __ `/ __ \/ ___/  
 / /_/ /  __/ /__/ /_/ / /_/ /  __/ /___/ /_/ / /_/ (__  )   
/_____/\___/\___/\____/\__,_/\___/_____/\__,_/_.___/____/    
                                                             
              --- SYSTEM 2: THE LOGIC ENGINE ---             
                DecodeLabs AI Internship 2026                 
======================================================================"""

BANNER = f"{COLOR_PRIMARY}{COLOR_BOLD}{BANNER_TEXT}{COLOR_RESET}\n"

def print_help_menu():
    """Prints the list of recognized topics and commands."""
    print(f"\n{COLOR_INFO}Here are some topics you can ask me about:{COLOR_RESET}")
    print(f"  • {COLOR_BOLD}decodelabs{COLOR_RESET} - About the company")
    print(f"  • {COLOR_BOLD}internship{COLOR_RESET} - Details about the AI internship track")
    print(f"  • {COLOR_BOLD}project 1{COLOR_RESET}  - Details about the Rule-Based AI Chatbot")
    print(f"  • {COLOR_BOLD}contact{COLOR_RESET}    - Contact information (email/phone)")
    print(f"  • {COLOR_BOLD}logic{COLOR_RESET}      - Why we use rule-based AI guardrails")
    print(f"  • {COLOR_BOLD}help{COLOR_RESET}       - Show this help menu")
    print(f"  • {COLOR_BOLD}exit{COLOR_RESET}       - End the conversation session\n")

# The O(1) Knowledge Base (System 2 Dictionaries)
INTENTS = {
    "hello": "Hello! Welcome to the DecodeLabs AI Logic Engine. How can I assist you in your internship today?",
    "hi": "Hi there! I am the rule-based AI chatbot for DecodeLabs. Ask me about our projects or company details!",
    "hey": "Hey! Great to connect with you. What can I do for you today?",
    "greetings": "Greetings, intern! The Logic Engine is fully operational. How can I help?",
    "decodelabs": "DecodeLabs is an innovative AI & technology company based in Greater Lucknow, India. We empower students and professionals with hands-on industrial training in AI, Data Science, and Software Engineering.",
    "about": "DecodeLabs specializes in bridging the gap between theoretical computer science and industrial application. Our batch of 2026 is training to build robust, guardrailed AI systems.",
    "internship": "The DecodeLabs AI Internship features structured foundation phases. Project 1 focuses on deterministic System 2 logic (rule-based control flow), which is essential before building probabilistic System 1 learning models.",
    "project 1": "Project 1 is the Rule-Based AI Chatbot. Key specifications: a continuous input loop, sanitization (.lower().strip()), an O(1) dictionary-based knowledge base, fallback handling, and a clean exit strategy.",
    "project": "We are currently working on Project 1: The Rule-Based AI Chatbot. It forms your foundation for learning control flow, logic, and deterministic guardrails in AI.",
    "contact": "You can reach DecodeLabs via:\n  - Phone: +91 89330 06408\n  - Email: decodelabs.tech@gmail.com\n  - Website: www.decodelabs.tech\n  - Location: Greater Lucknow, India",
    "email": "Contact us at decodelabs.tech@gmail.com for support and training queries.",
    "phone": "Feel free to call DecodeLabs at +91 89330 06408.",
    "logic": "The 'White Box' logic engine ensures 100% deterministic, safe, and traceable responses. In production, these rule-based filters act as guardrails for LLMs to eliminate hallucination risks.",
    "guardrail": "Rule-based guardrails (like NVIDIA NeMo Guardrails or Llama Guard) act as filters that intercept user questions and LLM outputs to guarantee compliance and safety.",
    "system 2": "System 2 represents the analytical, deterministic 'engineer mind' of AI. It operates on strict rules, logic, and absolute compliance, unlike System 1 which is probabilistic and creative.",
    "status": "System status: OPERATIONAL\nMemory usage: Nominal\nResponse latency: O(1) lookup",
    "ping": "Pong! The Logic Engine is active and responding.",
    "who made you": "I was developed by a DecodeLabs AI Engineer intern as part of the Batch of 2026 Industrial Training Kit.",
    "creator": "I was created as part of the DecodeLabs AI Internship program to demonstrate deterministic control flow.",
}

# Explicit Exit commands list
EXIT_COMMANDS = {"exit", "quit", "bye", "goodbye", "close"}

def main():
    # Print aesthetic header
    print(BANNER)
    slow_print("Initializing Logic Guardrails...", color=COLOR_INFO)
    time.sleep(0.5)
    slow_print("System 2 Engine: Online. Type 'help' to see available commands or 'exit' to quit.\n", color=COLOR_SUCCESS)

    # Main continuous heartbeat loop
    while True:
        try:
            # 1. INPUT PHASE
            # We color code the prompt to make the UI feel premium
            raw_input = input(f"{COLOR_BOLD}{COLOR_PRIMARY}You:{COLOR_RESET} ")
            
            # 2. SANITIZATION PHASE
            # Handles whitespace and case variations as specified in the slides
            clean_input = raw_input.lower().strip()
            
            # 3. EXIT STRATEGY
            if clean_input in EXIT_COMMANDS:
                slow_print("\nTerminating session. Thank you for using the DecodeLabs Logic Engine! 🚀", color=COLOR_ALERT)
                break
                
            # If the user typed nothing, loop back silently
            if not clean_input:
                continue

            # Special Menu Command
            if clean_input == "help" or clean_input == "menu":
                print_help_menu()
                continue

            # 4. PROCESS / SMART MAPPING PHASE
            # First attempt: Direct O(1) dictionary lookup (Exact Match)
            reply = INTENTS.get(clean_input)

            # Second attempt: Smart keyword matching (Fallback rule to handle natural sentences)
            if not reply:
                for keyword, response in INTENTS.items():
                    # We check if the defined intent key is present in the user's sentence
                    if keyword in clean_input:
                        reply = f"{COLOR_WARNING}(Keyword Match: '{keyword}'){COLOR_RESET} {response}"
                        break

            # 5. OUTPUT / FALLBACK PHASE
            if reply:
                # Print output with simulated delay
                sys.stdout.write(f"{COLOR_BOLD}{COLOR_SUCCESS}Bot:{COLOR_RESET} ")
                slow_print(reply, color=COLOR_SUCCESS)
            else:
                # Default fallback response for unknown inputs
                sys.stdout.write(f"{COLOR_BOLD}{COLOR_ALERT}Bot:{COLOR_RESET} ")
                fallback_msg = "I'm sorry, I don't have a rule mapped for that input. Type 'help' to see what I can do!"
                slow_print(fallback_msg, color=COLOR_ALERT)
                
            print() # Visual spacing
            
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            slow_print("\n\nSession interrupted by user. Shutting down DecodeLabs Logic Engine...", color=COLOR_ALERT)
            break
        except Exception as e:
            slow_print(f"\nAn error occurred: {e}", color=COLOR_ALERT)
            break

if __name__ == "__main__":
    main()
