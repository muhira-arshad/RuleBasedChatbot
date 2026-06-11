# ============================================================
#  DecodeLabs | Batch 2026 | Project 1
#  Rule-Based AI Chatbot — The Logic Engine
#  Author  : AI Engineer Intern
#  Arch    : IPO Model  →  Input › Process › Output
# ============================================================

# ── KNOWLEDGE BASE ──────────────────────────────────────────
# Dictionary-based O(1) lookup (avoids the if-elif anti-pattern)
# Each key is a normalised user intent; value is the bot reply.

RESPONSES = {
    # ── Greetings ──
    "hello": "Hey there! 👋 I'm DecoBot. How can I help you today?",
    "hi": "Hi! Great to see you. What's on your mind?",
    "hey": "Hey! What can I do for you?",
    "good morning": "Good morning! ☀️ Hope you're having a productive day!",
    "good afternoon": "Good afternoon! How can I assist you?",
    "good evening": "Good evening! 🌙 What brings you here?",
    # ── Identity ──
    "who are you": "I'm DecoBot 🤖 — a rule-based AI chatbot built at DecodeLabs.",
    "what are you": "I'm a rule-based chatbot powered by pure Python logic, no ML required!",
    "your name": "My name is DecoBot. Nice to meet you!",
    # ── Well-being ──
    "how are you": "I'm running at 100% efficiency! All logic gates nominal. 😄",
    "are you okay": "Absolutely! Systems are green across the board.",
    # ── DecodeLabs info ──
    "what is decodelabs": (
        "DecodeLabs is a tech training organisation that helps students build "
        "real-world AI & software engineering skills through hands-on projects."
    ),
    "tell me about decodelabs": (
        "DecodeLabs (Greater Lucknow, India) offers industrial training kits "
        "where interns complete milestone projects — starting with this chatbot!"
    ),
    # ── AI / Project topics ──
    "what is ai": "AI (Artificial Intelligence) is the simulation of human intelligence by machines.",
    "what is machine learning": (
        "Machine Learning is a subset of AI where systems learn from data "
        "instead of following hard-coded rules."
    ),
    "what is a chatbot": (
        "A chatbot is a program designed to simulate conversation. "
        "Rule-based bots like me use explicit if-else / dictionary logic."
    ),
    "what is rule based ai": (
        "Rule-based AI uses hand-crafted if-else rules to make decisions. "
        "It's deterministic, fully traceable, and has zero hallucination risk."
    ),
    "what is nlp": (
        "NLP stands for Natural Language Processing — the field of AI "
        "that helps computers understand and generate human language."
    ),
    "what is a dictionary": (
        "In Python, a dictionary is a key-value data structure with O(1) lookup "
        "— perfect for building a chatbot knowledge base!"
    ),
    "what is ipo model": (
        "The IPO (Input-Process-Output) model is the foundational blueprint "
        "for this chatbot: sanitise input → match intent → generate response."
    ),
    # ── Python help ──
    "what is python": "Python is a high-level, beginner-friendly programming language widely used in AI & Data Science.",
    "how to learn python": "Start with variables, loops, and functions — then build projects like this one! 🐍",
    "what is a loop": "A loop repeats a block of code. This chatbot uses a `while True` loop to keep running until you say 'exit'.",
    "what is a function": "A function is a reusable block of code. We wrap logic in functions to keep our chatbot clean and modular.",
    # ── Capabilities ──
    "what can you do": (
        "I can answer questions about AI, Python, DecodeLabs, and general topics. "
        "I'm also great at greetings! Try asking: 'What is AI?' or 'How are you?'"
    ),
    "help": (
        "Sure! You can ask me about:\n"
        "  • AI & Machine Learning concepts\n"
        "  • Python programming\n"
        "  • DecodeLabs & Project 1\n"
        "  • General questions\n"
        "Type 'exit' or 'quit' to end the chat."
    ),
    # ── Fun / Personality ──
    "tell me a joke": (
        "Why do programmers prefer dark mode?\n" "Because light attracts bugs! 🐛😄"
    ),
    "what is your favourite language": "Python, obviously. Clean syntax, powerful libraries — what's not to love? 🐍",
    "are you human": "Nope! 100% silicon and Python. But I try my best to be helpful. 😊",
    "do you sleep": "Never! I'm an infinite loop — I stay alive until you send the kill command ('exit').",
    # ── Farewells (non-exit) ──
    "thank you": "You're welcome! Let me know if you need anything else. 😊",
    "thanks": "Happy to help! 🤝",
    "ok": "Got it! Is there anything else I can help with?",
    "okay": "Alright! Feel free to ask if you have more questions.",
}

# ── EXIT TRIGGERS ────────────────────────────────────────────
EXIT_COMMANDS = {"exit", "quit", "bye", "goodbye", "see you", "take care"}


# ── PHASE 1 : INPUT SANITIZATION ─────────────────────────────
def sanitize(raw: str) -> str:
    """
    Normalise raw user input:
      • Strip leading/trailing whitespace
      • Convert to lowercase
    This ensures 'Hello', 'HELLO', '  hello  ' all map to 'hello'.
    """
    return raw.strip().lower()


# ── PHASE 2 : INTENT MATCHING (PROCESS) ──────────────────────
def get_response(clean_input: str) -> str:
    """
    Look up the user's intent in the RESPONSES dictionary.
    Uses dict.get() — a single O(1) atomic operation that
    handles both lookup AND fallback in one step.
    """
    # Direct exact match (O(1))
    if clean_input in RESPONSES:
        return RESPONSES[clean_input]

    # Partial / keyword match (graceful degradation)
    for key in RESPONSES:
        if key in clean_input:
            return RESPONSES[key]

    # Fallback — unknown intent
    return (
        "🤔 I don't quite understand that yet.\n"
        "Try asking 'help' to see what I can do!"
    )


# ── PHASE 3 : OUTPUT / RESPONSE GENERATION ───────────────────
def display(message: str) -> None:
    """Print the bot's reply with a consistent label."""
    print(f"\n  DecoBot › {message}\n")


# ── MAIN LOOP — THE HEARTBEAT ─────────────────────────────────
def main():
    print("=" * 60)
    print("  🤖  DecoBot  |  Rule-Based AI Chatbot")
    print("  DecodeLabs Industrial Training Kit  |  Batch 2026")
    print("=" * 60)
    print("  Type 'help' for a list of topics.")
    print("  Type 'exit' / 'quit' / 'bye' to end the session.")
    print("=" * 60)

    # ── THE INFINITE LOOP — organism stays alive until kill command ──
    while True:

        # ── PHASE 1: INPUT ───────────────────────────────────────
        try:
            raw_input_text = input("\n  You › ")
        except (KeyboardInterrupt, EOFError):
            # Graceful Ctrl+C / Ctrl+D exit
            display("Session terminated. Goodbye! 👋")
            break

        clean_input = sanitize(raw_input_text)

        # Guard: ignore empty input
        if not clean_input:
            display("It looks like you didn't type anything. Try 'help'!")
            continue

        # ── EXIT STRATEGY — clean break command ──────────────────
        if clean_input in EXIT_COMMANDS:
            display(
                "Goodbye! 👋 Great work today.\n"
                "  Remember: every rule you define is a step toward mastering AI."
            )
            break

        # ── PHASE 2 + 3: PROCESS & OUTPUT ────────────────────────
        response = get_response(clean_input)
        display(response)

    print("\n" + "=" * 60)
    print("  Session ended. See you next time, Engineer! 🚀")
    print("=" * 60 + "\n")


# ── ENTRY POINT ───────────────────────────────────────────────
if __name__ == "__main__":
    main()
