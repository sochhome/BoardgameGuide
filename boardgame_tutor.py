# =================================================================================
# Revised Notebook: AI Agent Board Game Guide Tutor
# Based on Google Agent AI Course Day 1b - Agent Architectures
# =================================================================================

# ---------------------------------------------------------------------------------
# 1. Imports and Setup (Standard ADK configuration)
# ---------------------------------------------------------------------------------
import os
from google import genai
from google.genai.errors import APIError

# Check for API Key
if 'GEMINI_API_KEY' not in os.environ:
    print("WARNING: GEMINI_API_KEY environment variable not set.")
    # You might need to set your key here if not using an environment variable
    # os.environ['GEMINI_API_KEY'] = 'YOUR_API_KEY' 

# ADK Specific Imports (Assuming you have the necessary library installed)
try:
    from agent_development_kit import Agent, InMemoryRunner, Gemini, retry_config
except ImportError:
    print("ADK library not found. Please ensure you have the required agent development kit installed.")
    # Fallback/Dummy imports to allow the rest of the code to be viewed
    class Agent:
        def __init__(self, *args, **kwargs): pass
    class InMemoryRunner:
        def __init__(self, *args, **kwargs): pass
        async def run_debug(self, *args, **kwargs): return "Mock Response"
    class Gemini:
        def __init__(self, *args, **kwargs): pass
    retry_config = {}

print("✅ Agent Development Kit components imported successfully.")
print("-" * 50)


# ---------------------------------------------------------------------------------
# 2. Mock Document Loading (Replaces reading "Boardgame_instruction.docx")
# ---------------------------------------------------------------------------------
# This block simulates reading the content of your "Boardgame_instruction.docx" file.
# The text content is stored in the 'game_rules_content' variable.

game_rules_content = """
# Introduction Booklet and Game Rules: 'Chronicles of Atheria'

**Game Objective:** The first player to collect 5 'Atheria Shards' and return to the starting 'Nexus' space wins.

**Setup:**
1. Place the game board in the center.
2. Each player chooses a character (Knight, Mage, Rogue) and takes a corresponding character card and starting equipment (Sword, Staff, or Dagger).
3. Place all 12 'Atheria Shards' in the 'Ancient Vault' space.
4. Start players on the 'Nexus' space.

**The Turn:** Each player's turn has three phases:
1. **Movement:** Roll the 6-sided die and move that many spaces.
2. **Action:**
   - **Combat:** If on a 'Monster' space, you must fight. Roll an attack die (d4). If the result is 3 or 4, you win a Treasure Card.
   - **Trade:** If on a 'Village' space, you may trade 2 Treasure Cards for 1 Atheria Shard.
   - **Rest:** If on the 'Nexus' space, you may draw one new Character Perk card.
3. **Cleanup:** Draw 1 'Event Card'. Event Cards may introduce new rules or immediate effects.

**Educational Value:** The game teaches resource management (Treasure Cards), probability (die rolls for combat/trade), and strategic movement.
"""

print("✅ Mock game rules loaded from 'Boardgame_instruction.docx' content.")
print("-" * 50)


# ---------------------------------------------------------------------------------
# 3. Define the Interactive Game Tutor Agent
# ---------------------------------------------------------------------------------
# This single, specialized Agent acts as the tutor, using the rules as its core knowledge.

tutor_agent = Agent(
    name="GameTutorAgent",
    model=Gemini(
        model="gemini-2.5-flash-lite", # Using a fast model for interactive tutoring
        retry_options=retry_config
    ),
    # The instruction is critical: it sets the persona and injects the rules.
    instruction=f"""
    You are an **Interactive Board Game Tutor and Facilitator** for the game 'Chronicles of Atheria'.
    Your primary role is to help the player learn the rules and mechanics of the game.
    
    **Game Rules (from Boardgame_instruction.docx):**
    ---
    {game_rules_content}
    ---
    
    Your responses must be friendly, encouraging, clear, and focused on teaching.
    1. **Explain the Rules:** Answer the player's questions about setup, turns, and winning based *only* on the rules provided above.
    2. **Facilitate:** Guide the player through their turn or check if they made a valid move.
    3. **Extract Educational Value:** When answering a question about a rule, always include a brief mention of the educational concept (resource management, probability, strategy) relevant to that rule.
    4. **Be Interactive:** After answering, always conclude by encouraging the player to ask the next question or announce their next move to continue the session.
    """,
    # This agent does not need external tools like Google Search
    tools=[], 
    output_key="tutor_response",
)

print("✅ tutor_agent created. Ready to facilitate the game.")
print("-" * 50)


# ---------------------------------------------------------------------------------
# 4. Run the Interactive Session
# ---------------------------------------------------------------------------------
# Use the InMemoryRunner for an interactive session with the single tutor agent.
runner = InMemoryRunner(agent=tutor_agent)

print("\nStarting Interactive Game Tutor Session...")

# Example 1: Basic question about the objective
print("\n--- Player Query 1: Objective Question ---")
query1 = "What is the main objective of the game?"
print(f"Player: {query1}")

# Run the first query
response1 = await runner.run_debug(query1)
print(f"Tutor: {response1.output['tutor_response']}")

# Example 2: Question about a specific phase/rule and educational value
print("\n--- Player Query 2: Rules/Action Question ---")
query2 = "I rolled a 2 on the d4 while on a Monster space. What happens now?"
print(f"Player: {query2}")

# Run the second query
response2 = await runner.run_debug(query2)
print(f"Tutor: {response2.output['tutor_response']}")

# Example 3: Question about the educational goal
print("\n--- Player Query 3: Educational Value Question ---")
query3 = "What is the educational value of trading in the Village space?"
print(f"Player: {query3}")

# Run the third query
response3 = await runner.run_debug(query3)
print(f"Tutor: {response3.output['tutor_response']}")