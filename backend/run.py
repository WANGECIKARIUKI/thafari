"""
run.py file
purpose:
i. Start the Thafari application server.
"""

import sys

def _run_checkpoint(message):
    print(f"THAFARI_STARTUP: {message}", file=sys.stderr, flush=True)

_run_checkpoint("run.py started")

# Import the function that creates and configures the Flask application
_run_checkpoint("before importing app.create_app")
from app import create_app
_run_checkpoint("after importing app.create_app")

# Import the Socket.IO instance
_run_checkpoint("before importing extensions.socketio")
from extensions import socketio
_run_checkpoint("after importing extensions.socketio")

# Create the Flask application
_run_checkpoint("before calling create_app")
app = create_app()
_run_checkpoint("after calling create_app")


# Start the server
if __name__ == "__main__":

    # Start the application using Flask-SocketIO
    socketio.run(
        app,
        debug=True
    )
