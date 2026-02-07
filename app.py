import random
from datetime import datetime
import os
import sys

# --- HELPER FUNCTIONS ---

def save_mood_to_file(user_name, mood_text, mood_category):
    try:
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # Ensure the file is written with UTF-8 to support special characters
        with open("mood_history.txt", "a", encoding="utf-8") as file_handle:
            file_handle.write(f"[{current_time}] User: {user_name} | Mood: {mood_text} | Category: {mood_category}\n")
        __builtins__.print("✅ Mood saved to history.")
    except Exception as error_msg:
        sys.stderr.write(f"Critical Error: {error_msg}\n") # Changed to stderr for errors

def view_history():
    __builtins__.print("\n" + "="*20 + " 📜 YOUR MOOD HISTORY " + "="*20)
    try:
        if not os.path.exists("mood_history.txt"):
            __builtins__.print("No history records found yet (File does not exist).")
        else:
            with open("mood_history.txt", "r", encoding="utf-8") as file_handle:
                history_data = file_handle.read()
                if history_data.strip():
                    __builtins__.print(history_data)
                else:
                    __builtins__.print("History file is empty.")
    except Exception as error_msg:
        __builtins__.print(f"Error reading history: {error_msg}")
    __builtins__.print("="*62)

def delete_history():
    if os.path.exists("mood_history.txt"):
        user_confirmation = input("\n⚠️ Delete all history? (yes/no): ").lower().strip()
        if user_confirmation == "yes":
            try:
                os.remove("mood_history.txt")
                __builtins__.print("✅ History deleted successfully.")
            except PermissionError:
                __builtins__.print("❌ Error: Cannot delete file while it is open in another program.")
            except Exception as e:
                __builtins__.print(f"An unexpected error occurred: {e}")
    else:
        __builtins__.print("No history records exist to delete.")

def get_mood_recommendation(category):
    tips = {
        "happy": ["Enjoy a plate of Biryani!", "Visit Sea View.", "Share your joy with family!"],
        "sad": ["Listen to some soulful Qawwali.", "Grab a warm cup of chai.", "Talk to a close friend."],
        "neutral": ["Take a short walk outside.", "Read a few pages of a book.", "Take a deep breath and relax."],
        "stressed": ["Practice deep breathing.", "Step away from screens for 15 mins.", "Remember: Ghabrana Nahi Hai!"],
        "tired": ["Take a 20-minute power nap.", "Drink some water to rehydrate.", "Rest your eyes."]
    }
    return random.choice(tips.get(category, ["Stay positive and keep going!"]))

# --- APP 1: MOOD TRACKER ---

def run_mood_tracker(user_name):
    __builtins__.print("\n" + "═"*45)
    __builtins__.print(f"🌟 MOOD CHECKER & TRACKER PRO (User: {user_name}) 🌟")
    __builtins__.print("═"*45)

    mood_dictionary = {
    'happy': [
        'happy', 'good', 'great', 'excited', 'fantastic', 'awesome', 'joyful', 'thrilled',
        'cheerful', 'content', 'delighted', 'ecstatic', 'elated', 'glad', 'gleeful',
        'jovial', 'lively', 'overjoyed', 'pleasant', 'satisfied', 'wonderful', 'upbeat',
        'blissful', 'radiant', 'peppy', 'stoked', 'pumped', 'vibrant', 'blessed', 'mellow'
    ],
    'sad': [
        'sad', 'down', 'unhappy', 'bad', 'terrible', 'depressed', 'gloomy', 'miserable',
        'heartbroken', 'lonely', 'sorrowful', 'blue', 'dejected', 'despair', 'disappointed',
        'distressed', 'heavyhearted', 'melancholy', 'mournful', 'pessimistic', 'tearful',
        'upset', 'low', 'bummed', 'gutted', 'devastated', 'hopeless', 'forlorn', 'somber', 'hurt'
    ],
    'neutral': [
        'okay', 'alright', 'fine', 'normal', 'average', 'neutral', 'standard', 'indifferent',
        'fair', 'mediocre', 'satisfactory', 'so-so', 'undecided', 'unemotional', 'unmoved',
        'balanced', 'calm', 'collected', 'composed', 'detached', 'even', 'moderate',
        'peaceful', 'stable', 'regular', 'plain', 'bored', 'unbothered', 'meh', 'chilling'
    ],
    'stressed': [
        'worried', 'anxious', 'stressed', 'overwhelmed', 'tense', 'agitated', 'apprehensive',
        'concerned', 'frazzled', 'jittery', 'nervous', 'panicky', 'restless', 'shaky',
        'uneasy', 'uptight', 'pressured', 'burdened', 'distraught', 'frantic', 'on edge',
        'rushed', 'rattled', 'flustered', 'troubled', 'threatened', 'scared', 'fearful', 'wired', 'taxed'
    ],
    'tired': [
        'tired', 'sleepy', 'exhausted', 'drained', 'fatigued', 'lethargic', 'weary', 'worn out',
        'beat', 'burned out', 'bushed', 'dead', 'done', 'spent', 'wasted', 'wiped out',
        'drowsy', 'sluggish', 'listless', 'knackered', 'shattered', 'pooped', 'run down',
        'heavy-eyed', 'groggy', 'lifeless', 'zapped', 'fried', 'unenergetic', 'sleep-deprived'
    ]
}

    while True:
        __builtins__.print(f"\n--- MOOD MENU ---")
        __builtins__.print("1. Log Mood\n2. View History\n3. Delete History\n4. Back to Main Menu")
        user_choice = input("Select (1-4): ").strip()

        if user_choice == '1':
            current_mood = input("How are you feeling right now? ").lower().strip()
            if not current_mood:
                __builtins__.print("Invalid input. Please tell me how you feel!")
                continue

            final_category = "neutral"
            # Logic Fix: Check if any keyword exists within the user's sentence
            for category_name, synonyms in mood_dictionary.items():
                if any(word in current_mood for word in synonyms):
                    final_category = category_name
                    break

            save_mood_to_file(user_name, current_mood, final_category)
            __builtins__.print(f"\n> Detected Mood: {final_category.upper()}")
            __builtins__.print(f"> Suggestion: {get_mood_recommendation(final_category)}")

        elif user_choice == '2':
            view_history()
        elif user_choice == '3':
            delete_history()
        elif user_choice == '4':
            break
        else:
            __builtins__.print("Invalid selection. Please enter 1-4.")

# --- APP 2: KARACHI NEWS GENERATOR ---

def generate_karachi_news(user_name):
    news_channels = ["Geo News", "ARY News", "Express News", "Samaa TV", "Dunya News", "Dawn News", "Bol News", "City 21"]
    news_subjects = [
        "The Governor", "The Mayor", "The Captain", "K-Electric", "Lyari Stars",
        "Sindh Police", "Tariq Road Merchants", "The Water Board", "Chief Minister Murad",
        "SBCA Officials", "The Red Line Contractor", "The Commissioner", "MQM Leadership",
        "PTI Activists", "The Rangers", "The Traffic Police", "Karachi University Dean",
        "The Cantonment Board", "PIA Management", "Malir Farmers", "The Port Trust",
        "The Fire Brigade", "Waste Management Board", "The Local Government", "The Health Minister",
        "Saddar Shopkeepers", "The Building Control Authority", "Bahria Town Residents",
        "The Fishermen Union", "NED University Pro-Vice Chancellor", "The Anti-Encroachment Cell",
        "The Sindh High Court", "The Excise Department", "Karachi Press Club", "The Zoo Administration"
    ]

    news_actions = [
        "has declared a holiday at", "is trending from", "set a record at",
        "launched a drive in", "announced a discount at", "suspended work in",
        "ordered an audit of", "issued a red alert for", "sealed a building in",
        "inaugurated a new bridge at", "recovered missing cars near", "organized a sit-in at",
        "banned heavy traffic around", "planned a solar park at", "started a plantation drive in",
        "monitored the cold wave from", "addressed a large crowd at", "conducted a snap-check at",
        "proposed a tax hike for", "demanded more water for", "fixed the drainage at",
        "caught a notorious criminal at", "celebrated the PSL victory in", "unveiled a digital portal for",
        "criticized the lack of safety at", "approved a new park for", "reconstructed the road at",
        "held a public hearing in", "inspected the metro track at", "cleared the sidewalk at",
        "hosted an international delegation at", "reduced the electricity load for",
        "imposed Section 144 in", "delivered a shipment to", "surveyed the damage at"
    ]

    karachi_places = [
        "Sea View", "Saddar", "Do Darya", "Tariq Road", "Bahria Town",
        "Lucky One Mall", "Burns Road", "Civic Centre", "Gul Plaza",
        "Mazar-e-Quaid", "Empress Market", "Port Grand", "Mohatta Palace",
        "Clifton Beach", "Malir Cantt", "Gulshan-e-Iqbal", "North Nazimabad",
        "DHA Phase 8", "Karsaz", "Shaheed-e-Millat Road", "Karachi Expo Centre",
        "National Stadium", "Bin Qasim Port", "The Hub Canal", "Water Pump Chowrangi",
        "Hyderi Market", "Lyari Expressway", "Five Star Chowrangi", "Jauhar Chowrangi",
        "Super Highway", "Mai Kolachi Road", "Hassan Square", "Manora Island",
        "Safari Park", "The NED Campus"
    ]

    __builtins__.print("\n" + "╔" + "═"*44 + "╗")
    __builtins__.print(f"║   KARACHI NEWS FOR {user_name.upper():<22} ║")
    __builtins__.print("╚" + "═"*44 + "╝")

    while True:
        headline = f"BREAKING: {random.choice(news_subjects)} {random.choice(news_actions)} {random.choice(karachi_places)}!"
        __builtins__.print(f"\n📺 {random.choice(news_channels)} | 🔥 {headline}")

        repeat = input("\nGenerate another news item? (yes/no):").lower().strip()
        if repeat != 'yes':
            break

# --- THE MAIN GATEWAY ---

def start_application():
    __builtins__.print("*****"*10)
    user_input = input("Identify yourself (Name):").strip()
    identified_user = user_input.capitalize() if user_input else "Guest"

    while True:
        __builtins__.print("\n" + "*****"*10)
        __builtins__.print(f"   WELCOME {identified_user} TO THE PYTHON SUITE")
        __builtins__.print("*****"*10)
        __builtins__.print("1. Check / Track Mood 🧘")
        __builtins__.print("2. Generate Karachi News 📺")
        __builtins__.print("3. Shutdown System 🛑")

        main_menu_choice = input("\nEnter choice (1-3):").strip()

        if main_menu_choice == '1':
            run_mood_tracker(identified_user)
        elif main_menu_choice == '2':
            generate_karachi_news(identified_user)
        elif main_menu_choice == '3':
            __builtins__.print(f"\nShutting down... Khuda Hafiz, {identified_user}! 👋")
            break
        else:
            __builtins__.print("\n[!] Error: Please select 1, 2, or 3.")

if __name__ == "__main__":
    try:
        start_application()
    except KeyboardInterrupt:
        __builtins__.print("\n\nSystem interrupted. Exiting gracefully...")
        sys.exit(0)
