# SafeTalk Chatbot


A secure and responsive chatbot built with **Groq**, **Flask**, and **Twilio**, designed to provide mental health support via WhatsApp with AI-powered responses. This project leverages Groq's language models for natural language processing, Flask for the web server, and Twilio for WhatsApp integration.

## Table of Contents
- [Features](#features)
- [Technologies](#technologies)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

## Features
- **AI-Powered Responses**: Uses Groq's language models for intelligent and context-aware conversations.
- **WhatsApp Integration**: Communicates with users via WhatsApp using Twilio's API.
- **Web Server**: Built with Flask for handling incoming messages and serving responses.
- **Secure Configuration**: Stores sensitive credentials in environment variables.
- <Add other features, e.g., "Persistent chat history with SQLite", "Customizable response templates">

## Technologies
- **Python 3.8+**: Core programming language.
- **Flask**: Web framework for handling HTTP requests.
- **Groq API**: For natural language processing and chatbot responses.
- **Twilio API**: For WhatsApp messaging integration.
- **SQLite** (optional): For storing chat history or user data.
python-dotenv for environment variables

## Installation
Follow these steps to set up the project locally.

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git
- Accounts with [Groq](https://console.groq.com) and [Twilio](https://www.twilio.com) for API keys

### Steps
1. **Clone the Repository**:
   ```bash
   git clone https://github.com/kiruiian/safetalk_chatbot.git
   cd safetalk_chatbot
