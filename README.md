Our Daily Bread – AI Devotional Companion 🙏

An AI-powered spiritual companion that combines Our Daily Bread's daily devotionals with OpenAI to provide personalized, compassionate, and biblically grounded encouragement.

This project automatically retrieves the latest daily devotional from Our Daily Bread, then uses it as spiritual context for an AI conversation. Users can share their thoughts, feelings, struggles, or reflections and receive thoughtful responses grounded in the day's Scripture and devotional message.

✨ Features

Automated Web Scraping – Retrieves the daily devotional content from Our Daily Bread using a custom Python web-scraping module.

AI-Powered Conversations – Integrates with the OpenAI API to generate personalized spiritual encouragement.

Context-Aware Responses – Provides the AI with both the scraped devotional and the user's personal input.

Biblically Grounded Guidance – Connects the day's Scripture, devotional themes, and reflections to the user's situation.

Compassionate AI Persona – Uses a carefully designed system prompt to guide the AI toward empathetic, Christ-centered, and encouraging conversations.

Interactive User Input – Allows users to share their daily thoughts and receive tailored reflections, encouragement, or prayers.

🧠 How It Works

The application follows a simple workflow:

Environment Configuration

Loads environment variables using python-dotenv.

Retrieves and validates the OpenAI API key.

Daily Devotion Scraping

Initializes the custom WebScrape class.

Retrieves the daily devotional content from Our Daily Bread.

Stores the scraped content in devotion_text.

User Interaction

Prompts the user to share their thoughts, feelings, or experiences for the day.

AI Context Preparation

Combines the user's input with the scraped devotional.

Passes both to the OpenAI API alongside a custom system prompt.

AI Response Generation

The AI interprets the devotional and identifies relevant biblical themes.

Connects the devotional message to the user's personal situation.

Generates empathetic encouragement, practical reflection, or a personalized prayer.

🔄 Application Workflow

       Our Daily Bread
         (odb.org)
             |
             v
      Python Web Scraper
         (WebScrape)
             |
             v
      Daily Devotional
        (devotion_text)
             |
             |
             v
       User Input <--------- User shares thoughts
             |
             v
      Prompt Preparation
             |
             v
        OpenAI API
             |
       System Prompt
     + User's Thoughts
     + Daily Devotion
             |
             v
      AI Processing
             |
             v
   Personalized Spiritual
       Encouragement
             |
             v
      Display Response

🛠️ Technologies Used

Technology

Purpose

Python

Core application logic

Jupyter Notebook

Interactive development and execution

Web Scraping

Retrieving daily devotional content

OpenAI API

AI-powered conversational responses

OpenAI Python SDK

Communication with OpenAI models

python-dotenv

Environment variable management

📂 Project Structure

our-daily-bread/
│
├── our_daily_bread.ipynb   # Main application notebook
├── scrape.py               # Our Daily Bread web scraper
├── .env                    # Environment variables
├── .gitignore              # Git ignored files
└── README.md               # Project documentation

⚙️ Getting Started

1. Clone the Repository

git clone https://github.com/rychdguzman/our_daily_bread_ai_devotional_companion.git

cd our-daily-bread

2. Create a Virtual Environment

python -m venv .venv

Activate the environment:

Windows:

.venv\Scripts\activate

macOS / Linux:

source .venv/bin/activate

3. Install Dependencies

pip install openai python-dotenv

Install any additional dependencies required by scrape.py.

4. Configure Environment Variables

Create a .env file in the project root:

OPENAI_API_KEY=your_openai_api_key

Replace the placeholder with your OpenAI API key.

Important: Never commit your .env file or expose your API key in a public repository.

5. Run the Notebook

Start Jupyter Notebook:

jupyter notebook

Open our_daily_bread.ipynb and execute the cells in sequence.

💬 Example Interaction

User Input:

I've been feeling overwhelmed lately.
There are so many things I want to accomplish,
but I feel like I'm falling behind.
I'm trying to trust God's timing,
but sometimes it's difficult.

AI Response:

The AI uses the scraped devotional as its spiritual reference and responds by:

Acknowledging the user's feelings without judgment.

Connecting the user's experience to the day's devotional message.

Offering a relevant biblical perspective.

Providing practical encouragement.

Ending with a thoughtful reflection or a short personalized prayer.

Actual responses will vary depending on the day's devotional and the user's input.

🤖 AI System Prompt & Personality

The application uses a custom system prompt to establish the AI's role as a compassionate, encouraging, and biblically grounded spiritual companion.

Its response guidelines include:

Empathy First: Acknowledge the user's feelings before offering advice or encouragement.

Scripture-Based Reflection: Use the daily devotional's title, key verse, and central message as spiritual context.

Relevant Application: Connect biblical principles to real-life experiences without forcing unrelated connections.

Authentic Encouragement: Avoid toxic positivity and recognize that faith can coexist with grief, doubt, and uncertainty.

Personalized Prayer: Offer a short prayer or an open-ended reflection when appropriate.

Responsible Guidance: Encourage professional, pastoral, or emergency support when users express serious mental health concerns, abuse, self-harm, or medical emergencies.

🎯 Project Purpose

The goal of this project is to explore how web scraping, prompt engineering, and Large Language Models (LLMs) can work together to create a meaningful, context-aware AI application.

Rather than generating generic motivational messages, the application uses real daily devotional content as context, helping users reflect on Scripture and relate its message to their everyday experiences.

It is also a practical exploration of integrating external data sources with AI-powered applications using Python and the OpenAI API.

🔮 Future Improvements

Add a graphical user interface for a more accessible experience.

Implement conversation history and multi-turn memory.

Add automatic daily devotional scheduling.

Store previous devotional readings and conversations.

Support multiple devotional sources and Bible translations.

Add voice-based interaction.

Improve error handling for scraping failures and API connectivity.

Add fallback handling when the daily devotional cannot be retrieved.
