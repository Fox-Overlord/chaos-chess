CHAOS CHESS ONLINE
==================
Requires Python 3. No extra packages.

1. Extract all files from Chaos_Chess_Online.zip into one folder.
2. Open Command Prompt in that folder.
3. Run: py chaos_server.py
   (On macOS/Linux: python3 chaos_server.py)
4. Open http://localhost:8000 in your browser.
5. Click Create room and share the room code or invite link.

FOR FRIENDS ON DIFFERENT NETWORKS:
The Python server must be hosted on a publicly accessible server, or you can use a trusted tunnel service to expose port 8000. Merely sending the HTML file will NOT connect players. Do not expose your personal computer to the internet without understanding the security implications.

The server allows anyone with a room code to move pieces and reset games. There is no account system. Rooms are stored in memory and disappear when the server stops. All moves are unrestricted; capturing a king ends the game.
