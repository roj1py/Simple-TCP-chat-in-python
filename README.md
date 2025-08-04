# Simple-TCP-chat-in-python
🗨️ Python Socket Chat App
A simple multi-client chat application using Python's socket and threading modules. This project demonstrates how to build a basic TCP chat system where a server broadcasts messages to all connected clients in real time.

🛠 Features
Multi-client support

Real-time message broadcasting

User nicknames

Graceful disconnection

Minimal and clean design

🚀 How It Works
The server listens for incoming TCP connections on a specified port.

Each connected client provides a nickname and joins the shared chatroom.

Messages sent by one client are broadcasted to all others via the server.

Threading is used on both ends to handle simultaneous input/output operations.

📦 Files
server.py: The main server script to manage connections and message flow.

client.py: The client-side script for users to join and chat.

▶️ Usage
1. Run the Server
bash
Copy
Edit
python3 server.py
2. Run One or More Clients
bash
Copy
Edit
python3 client.py
Then enter your nickname and start chatting!

📚 Requirements
Python 3.x

No external dependencies

🧠 Ideas to Improve
Add message timestamps

Support private messaging (@username)

Implement user authentication

Save chat logs to file

Add emojis or markdown formatting
