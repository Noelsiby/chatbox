import random
import tkinter as tk
from tkinter import scrolledtext, messagebox
import threading

class ErnakulamTourismChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Ernakulam Tourism Chatbot")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f8ff")  # Light blue background
        
        # Initialize the chatbot
        self.chatbot = ErnakulamTourismChatbot()
        
        # Create GUI elements
        self.create_widgets()
        import tkinter as tk
from tkinter import scrolledtext, messagebox
import random
from datetime import datetime

class ErnakulamChatbot:
    def __init__(self):
        # Tourist attractions data
        self.attractions = {
            "fort kochi": {
                "description": "Historic area with colonial architecture, Chinese fishing nets, and art galleries. A must-visit for history enthusiasts.",
                "tags": ["heritage", "colonial", "history", "architecture"]
            },
            "marine drive": {
                "description": "Scenic walkway along the backwaters, perfect for evening strolls and sunset views. Features shopping complexes and eateries.",
                "tags": ["scenic", "walkway", "backwaters", "sunset"]
            },
            "mattancherry palace": {
                "description": "Historic Portuguese palace also known as the Dutch Palace, featuring beautiful Kerala murals and exhibits.",
                "tags": ["history", "palace", "portuguese", "museum"]
            },
            "jewish synagogue": {
                "description": "Oldest active synagogue in the Commonwealth, with hand-painted Chinese tiles and ancient artifacts.",
                "tags": ["history", "religious", "architecture", "jewish"]
            },
            "cherai beach": {
                "description": "Popular beach destination with golden sands and calm waters, ideal for swimming and relaxation.",
                "tags": ["beach", "swimming", "relaxation", "scenic"]
            },
            "hill palace museum": {
                "description": "Kerala's largest archaeological museum, once the administrative office of Kochi Rajas. Spread over 54 acres.",
                "tags": ["museum", "history", "archaeology", "palace"]
            },
            "bolgatty palace": {
                "description": "Heritage site on Bolgatty Island, one of the oldest Dutch palaces outside Holland. Now a heritage hotel.",
                "tags": ["palace", "heritage", "dutch", "island"]
            },
            "wonderla": {
                "description": "Popular amusement park with water rides, roller coasters, and attractions for all ages.",
                "tags": ["theme park", "water rides", "family", "fun"]
            },
            "thattekad bird sanctuary": {
                "description": "Known as the 'Richness of Birds', home to numerous species of birds and wildlife. A paradise for bird watchers.",
                "tags": ["wildlife", "birds", "nature", "sanctuary"]
            },
            "mangalavanam bird sanctuary": {
                "description": "Ecologically sensitive area located in the heart of Kochi city, serving as a green lung for the urban area.",
                "tags": ["birds", "nature", "ecosystem", "sanctuary"]
            },
            "bhoothathankettu": {
                "description": "Scenic dam and reservoir surrounded by lush forests, perfect for picnics and nature walks.",
                "tags": ["dam", "nature", "picnic", "forest"]
            },
            "chinese fishing nets": {
                "description": "Iconic fishing nets introduced by Chinese explorers, now a symbol of Kochi's heritage and cultural diversity.",
                "tags": ["heritage", "fishing", "landmark", "cultural"]
            },
            "folklore museum": {
                "description": "Three-storied museum showcasing Kerala's folk art, sculptures, and antiques from the 16th to 20th centuries.",
                "tags": ["museum", "art", "culture", "folk"]
            },
            "santa cruz basilica": {
                "description": "Historic Catholic basilica and one of the eight basilicas in India. Known for its Gothic architecture.",
                "tags": ["church", "history", "architecture", "religious"]
            },
            "david hall": {
                "description": "Art gallery and restaurant housed in a historic Dutch building, hosting exhibitions and cultural events.",
                "tags": ["art", "gallery", "history", "cultural"]
            },
            "vypeen island": {
                "description": "Group of islands known for beaches, lighthouse, and traditional fishing villages. Accessible by ferry.",
                "tags": ["island", "beach", "lighthouse", "scenic"]
            },
            "kerala kathakali centre": {
                "description": "Cultural center showcasing traditional Kathakali dance performances and other art forms of Kerala.",
                "tags": ["cultural", "dance", "art", "traditional"]
            },
            "aspinwall house": {
                "description": "Historic colonial-era building that serves as a primary venue for the Kochi-Muziris Biennale art exhibition.",
                "tags": ["art", "history", "colonial", "exhibition"]
            },
            "koder house": {
                "description": "Historic Jewish heritage building showcasing the architectural blend of European and Kerala styles.",
                "tags": ["history", "architecture", "jewish", "heritage"]
            },
            "parikshith thampuran museum": {
                "description": "Museum housing archaeological findings and artifacts from the Kochi royal family collection.",
                "tags": ["museum", "history", "archaeology", "artifacts"]
            }
        }
        
        # Festival information
        self.festivals = {
            "athachamayam": "Cultural festival marking the beginning of Onam celebrations in Thripunithura with processions and performances.",
            "cochin carnival": "Annual carnival held at Fort Kochi during the last week of December featuring parade and cultural events.",
            "boat race": "Indira Gandhi Boat Race is a popular snake boat race held in Kochi with teams from across Kerala.",
            "biennale": "Kochi-Muziris Biennale is an international exhibition of contemporary art held every two years.",
            "sivarathri": "Aluva Sivarathri festival celebrated on the banks of Periyar river with religious ceremonies and cultural programs.",
            "passover": "Jewish Festival of Passover celebrated at Paradesi Synagogue in Mattancherry with traditional rituals.",
            "christmas": "Christmas celebrations are grand in Kochi with decorations, midnight mass, and festivities across churches.",
            "onam": "Harvest festival of Kerala celebrated with flower carpets, traditional feast (sadya), and cultural events.",
            "eid": "Muslim festivals of Eid-ul-Fitr and Eid-ul-Adha celebrated with prayers, feasts, and community gatherings."
        }
        
        # General information about Ernakulam
        self.ernakulam_info = """
Ernakulam, often called the commercial capital of Kerala, is known as the 'Queen of the Arabian Sea'. 
It's a perfect blend of tradition and modernity, serving as an important hub for trade, IT, and tourism. 

Key Facts:
- District Headquarters: Kakkanad
- Major City: Kochi (Cochin)
- Population: Approximately 3.3 million
- Language: Malayalam (English widely spoken)
- Best Time to Visit: October to March

The district is known for:
- Historic colonial architecture in Fort Kochi
- Beautiful backwaters and beaches
- Vibrant cultural scene and festivals
- Delicious Kerala cuisine
- Modern infrastructure including Kochi Metro

Economy is driven by:
- IT Hubs: InfoPark & Smart City Kochi
- Cochin Port Trust – Major port of India
- Cochin Shipyard – Shipbuilding and repair hub
- Tourism and spice trade
"""

    def get_response(self, user_input):
        user_input = user_input.lower()
        
        # Greetings
        if any(word in user_input for word in ["hi", "hello", "hey", "hola"]):
            return random.choice([
                "Hello! Welcome to Ernakulam Tourism Guide. How can I help you?",
                "Hi there! I'm your guide to Ernakulam district. What would you like to know?",
                "Welcome to the Queen of the Arabian Sea! How can I assist you today?"
            ])
        
        # Farewells
        if any(word in user_input for word in ["bye", "goodbye", "see you", "exit", "quit"]):
            return random.choice([
                "Thank you for visiting Ernakulam! Have a great day.",
                "Hope you enjoy your time in Ernakulam. Goodbye!",
                "Come back soon to explore more of Ernakulam's wonders!"
            ])
        
        # Help
        if "help" in user_input:
            return """I can help you with:
- Information about tourist attractions in Ernakulam
- Details about festivals and cultural events
- General information about the district
- Suggestions for places to visit

Try asking:
- 'Tell me about Marine Drive'
- 'What festivals happen in Ernakulam?'
- 'Suggest some historical places'
- 'Tell me about Ernakulam'"""
        
        # About Ernakulam
        if "ernakulam" in user_input and ("about" in user_input or "information" in user_input):
            return self.ernakulam_info
        
        # Attractions
        for attraction, info in self.attractions.items():
            if attraction in user_input:
                return f"{attraction.title()}\n\n{info['description']}\n\nTags: {', '.join(info['tags'])}"
        
        # Festivals
        for festival, description in self.festivals.items():
            if festival in user_input:
                return f"{festival.title()}\n\n{description}"
        
        # Suggestions
        if any(word in user_input for word in ["suggest", "recommend", "places to visit", "what to see"]):
            categories = {
                "beach": [a for a, i in self.attractions.items() if "beach" in i["tags"]],
                "history": [a for a, i in self.attractions.items() if "history" in i["tags"]],
                "museum": [a for a, i in self.attractions.items() if "museum" in i["tags"]],
                "nature": [a for a, i in self.attractions.items() if "nature" in i["tags"]],
                "religious": [a for a, i in self.attractions.items() if "religious" in i["tags"]],
                "cultural": [a for a, i in self.attractions.items() if "cultural" in i["tags"]]
            }
            
            for category, places in categories.items():
                if category in user_input and places:
                    response = f"For {category} attractions, I recommend:\n\n"
                    for place in places[:3]:  # Suggest up to 3 places
                        response += f"• {place.title()}: {self.attractions[place]['description'][:100]}...\n"
                    return response + "\nAsk about any of these for more details!"
            
            # Default suggestion
            popular = list(self.attractions.keys())[:5]
            response = "Here are some popular attractions in Ernakulam:\n\n"
            for place in popular:
                response += f"• {place.title()}\n"
            return response + "\nYou can ask about any of these places for more information!"
        
        # Economy
        if "economy" in user_input or "development" in user_input:
            return """Ernakulam has a diverse economy with:
- IT hubs: InfoPark & Smart City Kochi
- Cochin Port Trust – Major port of India
- Cochin Shipyard – Shipbuilding and repair hub
- Tourism and spice trade
- Metro Rail – Boosting urban connectivity

The district is one of the most developed regions in Kerala."""
        
        # Challenges
        if any(word in user_input for word in ["challenge", "problem", "issue"]):
            return """Ernakulam faces some challenges:
- Industrial pollution from manufacturing zones
- Waste management issues increasing health hazards
- Contamination of water bodies near industrial clusters
- Loss of green cover due to rapid urbanization
- Traffic congestion in commercial and residential areas
- Pollution-related respiratory issues in urban areas

The government is working on solutions to these problems."""
        
        # Default response
        return random.choice([
            "I'm not sure I understand. Could you please rephrase your question?",
            "I'm still learning about Ernakulam. Could you ask about tourist attractions, festivals, or general information?",
            "Try asking about places to visit in Ernakulam or about the district's history and culture.",
            "I can tell you about tourist spots, festivals, or general information about Ernakulam district. What would you like to know?"
        ])


class ChatbotGUI:
    def __init__(self):
        self.chatbot = ErnakulamChatbot()
        
        # Create main window
        self.window = tk.Tk()
        self.window.title("Ernakulam District Tourism Chatbot")
        self.window.geometry("600x700")
        self.window.configure(bg="#f0f0f0")
        
        # Create header
        header_frame = tk.Frame(self.window, bg="#2c3e50", height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="Ernakulam Tourism Chatbot", 
                              font=("Arial", 16, "bold"), fg="white", bg="#2c3e50")
        title_label.pack(pady=20)
        
        subtitle_label = tk.Label(header_frame, text="Queen of the Arabian Sea", 
                                 font=("Arial", 10), fg="#ecf0f1", bg="#2c3e50")
        subtitle_label.pack()
        
        # Create chat display
        self.chat_display = scrolledtext.ScrolledText(self.window, wrap=tk.WORD, 
                                                     width=70, height=25,
                                                     font=("Arial", 10))
        self.chat_display.pack(padx=10, pady=10)
        self.chat_display.configure(state=tk.DISABLED)
        
        # Create input frame
        input_frame = tk.Frame(self.window, bg="#f0f0f0")
        input_frame.pack(padx=10, pady=10, fill=tk.X)
        
        self.user_input = tk.Entry(input_frame, font=("Arial", 12))
        self.user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.user_input.bind("<Return>", lambda event: self.send_message())
        
        send_button = tk.Button(input_frame, text="Send", command=self.send_message,
                               bg="#3498db", fg="white", font=("Arial", 10, "bold"))
        send_button.pack(side=tk.RIGHT)
        
        # Create suggestion buttons frame
        suggestions_frame = tk.Frame(self.window, bg="#f0f0f0")
        suggestions_frame.pack(padx=10, pady=5, fill=tk.X)
        
        tk.Label(suggestions_frame, text="Quick questions:", 
                font=("Arial", 9, "bold"), bg="#f0f0f0").pack(anchor=tk.W)
        
        buttons_frame = tk.Frame(suggestions_frame, bg="#f0f0f0")
        buttons_frame.pack(fill=tk.X, pady=5)
        
        suggestions = [
            "About Ernakulam", "Popular places", "Festivals", 
            "Beaches", "History sites", "Help"
        ]
        
        for i, suggestion in enumerate(suggestions):
            btn = tk.Button(buttons_frame, text=suggestion, 
                           command=lambda s=suggestion: self.quick_question(s),
                           bg="#ecf0f1", font=("Arial", 8))
            btn.pack(side=tk.LEFT, padx=2)
        
        # Welcome message
        self.add_bot_message("Welcome to Ernakulam Tourism Chatbot! I can help you discover the wonders of Ernakulam district. Try asking about places to visit, festivals, or general information about the region.")
    
    def add_message(self, message, is_user=False):
        self.chat_display.configure(state=tk.NORMAL)
        
        if is_user:
            self.chat_display.insert(tk.END, "You: ", "user")
            self.chat_display.insert(tk.END, f"{message}\n\n")
        else:
            self.chat_display.insert(tk.END, "Bot: ", "bot")
            self.chat_display.insert(tk.END, f"{message}\n\n")
        
        self.chat_display.configure(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def add_bot_message(self, message):
        self.add_message(message, False)
    
    def send_message(self):
        user_text = self.user_input.get().strip()
        if user_text:
            self.add_message(user_text, True)
            self.user_input.delete(0, tk.END)
            
            # Get response from chatbot
            response = self.chatbot.get_response(user_text)
            self.add_bot_message(response)
    
    def quick_question(self, question):
        self.user_input.delete(0, tk.END)
        self.user_input.insert(0, question)
        self.send_message()
    
    def run(self):
        # Configure tags for styling
        self.chat_display.tag_config("user", foreground="#2980b9", font=("Arial", 10, "bold"))
        self.chat_display.tag_config("bot", foreground="#27ae60", font=("Arial", 10, "bold"))
        
        self.window.mainloop()


if __name__ == "__main__":
    chatbot_gui = ChatbotGUI()
    chatbot_gui.run()
    def create_widgets(self):
        # Title
        title_label = tk.Label(
            self.root, 
            text="🌴 Ernakulam Tourism Guide 🌴", 
            font=("Arial", 18, "bold"), 
            fg="#2c5aa0", 
            bg="#f0f8ff"
        )
        title_label.pack(pady=10)
        
        # Subtitle
        subtitle_label = tk.Label(
            self.root, 
            text="Queen of the Arabian Sea", 
            font=("Arial", 12, "italic"), 
            fg="#4a6fa5", 
            bg="#f0f8ff"
        )
        subtitle_label.pack(pady=5)
        
        # Chat display area
        chat_frame = tk.Frame(self.root, bg="#e6f2ff")
        chat_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame, 
            wrap=tk.WORD, 
            width=70, 
            height=20,
            font=("Arial", 10),
            bg="#ffffff",
            fg="#333333"
        )
        self.chat_display.pack(pady=5, padx=5, fill=tk.BOTH, expand=True)
        self.chat_display.config(state=tk.DISABLED)
        
        # Input area
        input_frame = tk.Frame(self.root, bg="#f0f8ff")
        input_frame.pack(pady=10, padx=20, fill=tk.X)
        
        self.user_input = tk.Entry(
            input_frame, 
            font=("Arial", 12), 
            bg="#ffffff",
            fg="#333333"
        )
        self.user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.user_input.bind("<Return>", lambda event: self.send_message())
        
        send_button = tk.Button(
            input_frame, 
            text="Send", 
            command=self.send_message,
            bg="#4caf50",
            fg="white",
            font=("Arial", 10, "bold")
        )
        send_button.pack(side=tk.RIGHT)
        
        # Quick buttons frame
        quick_buttons_frame = tk.Frame(self.root, bg="#f0f8ff")
        quick_buttons_frame.pack(pady=10, padx=20, fill=tk.X)
        
        # Quick action buttons
        buttons_info = [
            ("Attractions", self.show_attractions),
            ("Festivals", self.show_festivals),
            ("About Ernakulam", self.about_ernakulam),
            ("Economy", self.show_economy),
            ("Clear Chat", self.clear_chat)
        ]
        
        for text, command in buttons_info:
            button = tk.Button(
                quick_buttons_frame, 
                text=text, 
                command=command,
                bg="#2c5aa0",
                fg="white",
                font=("Arial", 9),
                width=15
            )
            button.pack(side=tk.LEFT, padx=5)
        
        # Display welcome message
        self.display_message("Bot", self.chatbot.greet())
        self.display_message("Bot", "I can help you explore Ernakulam district. Ask me about attractions, festivals, or general information!")
    
    def display_message(self, sender, message):
        self.chat_display.config(state=tk.NORMAL)
        
        if sender == "You":
            self.chat_display.insert(tk.END, "You: ", "user")
            self.chat_display.insert(tk.END, message + "\n\n", "user_msg")
        else:
            self.chat_display.insert(tk.END, "Bot: ", "bot")
            self.chat_display.insert(tk.END, message + "\n\n", "bot_msg")
        
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
        
        # Configure tags for different styles
        self.chat_display.tag_config("user", foreground="#2c5aa0", font=("Arial", 10, "bold"))
        self.chat_display.tag_config("user_msg", foreground="#333333")
        self.chat_display.tag_config("bot", foreground="#d35400", font=("Arial", 10, "bold"))
        self.chat_display.tag_config("bot_msg", foreground="#444444")
    
    def send_message(self):
        user_text = self.user_input.get().strip()
        if user_text:
            self.display_message("You", user_text)
            self.user_input.delete(0, tk.END)
            
            # Process the message in a separate thread to keep the GUI responsive
            threading.Thread(target=self.process_message, args=(user_text,)).start()
    
    def process_message(self, user_text):
        response = self.chatbot.handle_query(user_text)
        self.root.after(0, self.display_message, "Bot", response)
    
    def show_attractions(self):
        attractions_list = "\n".join([f"• {attraction.title()}" for attraction in self.chatbot.attractions])
        self.display_message("Bot", f"Popular attractions in Ernakulam:\n{attractions_list}\n\nAsk me about any specific attraction!")
    
    def show_festivals(self):
        festivals_list = "\n".join([f"• {festival.title()}" for festival in self.chatbot.festivals])
        self.display_message("Bot", f"Major festivals in Ernakulam:\n{festivals_list}\n\nAsk me about any specific festival!")
    
    def about_ernakulam(self):
        self.display_message("Bot", self.chatbot.ernakulam_info["intro"] + " " + self.chatbot.ernakulam_info["location"])
    
    def show_economy(self):
        self.display_message("Bot", self.chatbot.ernakulam_info["economy"])
    
    def clear_chat(self):
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete(1.0, tk.END)
        self.chat_display.config(state=tk.DISABLED)
        self.display_message("Bot", self.chatbot.greet())


class ErnakulamTourismChatbot:
    def __init__(self):
        # Expanded tourist attractions data
        self.attractions = {
            "fort kochi": {
                "description": "A historic area with colonial architecture, Chinese fishing nets, and art galleries.",
                "category": "Historical",
                "best_time": "October to March",
                "highlights": ["Chinese fishing nets", "Santa Cruz Basilica", "Art galleries", "Street art"]
            },
            "marine drive": {
                "description": "A scenic promenade in Kochi along the backwaters, offering beautiful views and boat rides.",
                "category": "Scenic",
                "best_time": "Evenings for sunset views",
                "highlights": ["Sunset views", "Boat rides", "Shopping complex"]
            },
            "mattancherry palace": {
                "description": "Also known as the Dutch Palace, features Kerala murals depicting Hindu temple art.",
                "category": "Historical",
                "best_time": "Any time of year",
                "highlights": ["Kerala murals", "Historical artifacts", "Royal collections"]
            },
            "jewish synagogue": {
                "description": "The oldest active synagogue in the Commonwealth, founded in 1568.",
                "category": "Historical",
                "best_time": "All year (except Saturdays and Jewish holidays)",
                "highlights": ["Chinese tiles", "Ancient scrolls", "Brass railing"]
            },
            "cherai beach": {
                "description": "A beautiful beach near Kochi with golden sands and coconut groves.",
                "category": "Beach",
                "best_time": "October to March",
                "highlights": ["Swimming", "Dolphin sightings", "Kerala cuisine at beach shacks"]
            },
            "hill palace museum": {
                "description": "Kerala's largest archaeological museum, former royal residence of the Kochi Maharaja.",
                "category": "Museum",
                "best_time": "Any time of year",
                "highlights": ["Royal collections", "Archaeological exhibits", "Herbal garden"]
            },
            "bolgatty palace": {
                "description": "A Dutch palace built in 1744 on Bolgatty Island, now a heritage hotel.",
                "category": "Historical",
                "best_time": "All year",
                "highlights": ["Golf course", "Swimming pool", "Traditional Kerala massage"]
            },
            "wonderla": {
                "description": "A popular high-tech water theme park with over 50 rides.",
                "category": "Entertainment",
                "best_time": "October to April",
                "highlights": ["Water rides", "Dry rides", "Wave pool"]
            },
            "mangalavanam bird sanctuary": {
                "description": "An ecologically sensitive area in the heart of Kochi with diverse bird species.",
                "category": "Nature",
                "best_time": "Early morning or late evening",
                "highlights": ["Migratory birds", "Mangrove forest", "Bird watching"]
            },
            "thattekad bird sanctuary": {
                "description": "Known as the 'Bird Paradise of Kerala', home to numerous bird species.",
                "category": "Nature",
                "best_time": "September to March",
                "highlights": ["Hornbills", "Sunbirds", "Jungle night stays"]
            },
            "kerala folklore museum": {
                "description": "A museum showcasing Kerala's cultural heritage through artifacts and performances.",
                "category": "Cultural",
                "best_time": "All year",
                "highlights": ["Traditional architecture", "Cultural performances", "Artifact collection"]
            },
            "david hall": {
                "description": "A restored Dutch bungalow that now serves as an art gallery and cafe.",
                "category": "Cultural",
                "best_time": "All year",
                "highlights": ["Art exhibitions", "Garden cafe", "Cultural events"]
            }
        }
        
        # Festivals data
        self.festivals = {
            "athachamayam": "Held in Thripunithura, marks the beginning of Onam festival with procession",
            "cochin carnival": "Held in Fort Kochi in December, features parade and cultural events",
            "indira gandhi boat race": "Snake boat race held in Kochi backwaters",
            "kochi muziris biennale": "International contemporary art exhibition held every two years",
            "aluva sivarathri": "Religious festival at Aluva Mahadeva Temple",
            "malayattoor perumal": "Christian pilgrimage to Malayattoor Church",
            "feast of st george": "Celebrated at Edappally Church in April/May",
            "feast of st francis xavier": "Celebrated at Basilica in Fort Kochi",
            "passover": "Jewish festival celebrated at Paradesi Synagogue in Mattancherry",
            "eid": "Muslim festivals celebrated widely in Kochi",
            "christmas": "Celebrated especially in Fort Kochi and Ernakulam city"
        }
        
        # General information about Ernakulam
        self.ernakulam_info = {
            "intro": "Ernakulam is the commercial capital of Kerala, often called the 'Queen of Arabian Sea'. "
                    "It's a blend of tradition and modernity, serving as an important hub for trade, IT, and tourism.",
            "location": "Located in Kerala, India. Headquarters at Kakkanad. Major city is Kochi (Cochin).",
            "economy": "Major economic drivers include IT (InfoPark & Smart City Kochi), Cochin Port Trust, "
                      "Cochin Shipyard, tourism, and spice trade. The Kochi Metro boosts urban connectivity.",
            "challenges": "Faces issues like industrial pollution, waste mismanagement, water contamination, "
                         "loss of green cover, traffic congestion, and respiratory health problems."
        }
        
        self.greetings = [
            "Hello! I'm here to help you explore Ernakulam district.",
            "Hi there! Ready to discover the wonders of Ernakulam?",
            "Welcome! I can tell you all about Ernakulam's tourist attractions."
        ]
        
        self.farewells = [
            "Thank you for visiting Ernakulam! Have a great journey.",
            "Hope you enjoy your time in Ernakulam! Safe travels.",
            "Come back soon to explore more of Ernakulam's treasures!"
        ]

    def greet(self):
        return random.choice(self.greetings)
    
    def farewell(self):
        return random.choice(self.farewells)
    
    def handle_query(self, query):
        query = query.lower().strip()
        
        # Greeting detection
        if any(word in query for word in ["hello", "hi", "hey", "greetings"]):
            return self.greet()
        
        # Farewell detection
        if any(word in query for word in ["bye", "goodbye", "see you", "thanks", "thank you"]):
            return self.farewell()
        
        # General information about Ernakulam
        if any(word in query for word in ["introduce", "about", "info", "information", "ernakulam"]):
            return self.ernakulam_info["intro"] + " " + self.ernakulam_info["location"]
        
        # Economy related queries
        if any(word in query for word in ["economy", "business", "industry", "it", "port"]):
            return self.ernakulam_info["economy"]
        
        # Challenges queries
        if any(word in query for word in ["challenges", "problems", "issues"]):
            return self.ernakulam_info["challenges"]
        
        # Festival queries
        if "festival" in query:
            for festival in self.festivals:
                if festival in query:
                    return f"{festival.title()}: {self.festivals[festival]}"
            return "Ernakulam hosts many festivals like Athachamayam, Cochin Carnival, and Kochi-Muziris Biennale. Which festival would you like to know about?"
        
        # Attraction queries
        for attraction in self.attractions:
            if attraction in query:
                info = self.attractions[attraction]
                return (f"{attraction.title()}: {info['description']} "
                       f"Category: {info['category']}. Best time to visit: {info['best_time']}. "
                       f"Highlights: {', '.join(info['highlights'])}.")
        
        # List all attractions
        if any(word in query for word in ["list", "attractions", "places", "visit", "see"]):
            attractions_list = ", ".join([attraction.title() for attraction in self.attractions])
            return f"Popular attractions in Ernakulam include: {attractions_list}. Which one would you like to know more about?"
        
        # Default response
        return ("I'm not sure I understand. You can ask me about Ernakulam's attractions, "
                "festivals, economy, or specific places to visit. Try asking about Fort Kochi, "
                "Marine Drive, or any other attraction!")


if __name__ == "__main__":
    root = tk.Tk()
    app = ErnakulamTourismChatbotGUI(root)
    root.mainloop()