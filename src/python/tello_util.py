import socket
import threading
import keyboard
import sys


class Drone:
    def __init__(self):
        """
        Initializes the drone with all of the information needed to
        open and connect a socket for sending/receiving UDP packets.
        """
        # Create and bind socket
        self._open_socket()

        # Create mapping for keystrokes-commands
        self._init_actions()

        # Create a thread for Tello
        recvThread = threading.Thread(target=self.recv)
        recvThread.start()

        # Initialize flying information
        self.speed = 10  # initial speed
        self.distance = 20  # initial distance on movements
        self.degrees = 10  # initial degrees on turns

        # Set Tello to SDK mode and set speed to initial value
        self.send_msg("command")
        self.send_msg(f"speed {self.speed}")

    def recv(self):
        """
        Continuously listens for incoming UDP packets from the drone
        and prints the contents of the package.
        """
        while True:
            try:
                data, server = self.sock.recvfrom(1518)
                print(data.decode(encoding="utf-8"))
            except Exception:
                print("\nExit . . .\n")
                break

    def send_msg(self, msg):
        """
        Sends commands to the drone through the open socket.

        :param (str) msg: Command being send to the drone.
        """
        if not msg:
            msg = "land"

        if "end" in msg:
            print("...")
            self.sock.close()

        # Send data
        msg = msg.encode(encoding="utf-8")
        self.sock.sendto(msg, self.telloaddr)

    def read_command(self):
        """
        Function designed to read input from the keyboard
        and send the command to the drone.
        """
        for key, action in self.actions.items():
            # When a key is pressed...
            if keyboard.is_pressed(key):
                # Check for distance command
                if action.startswith("distance"):
                    if key == "h":
                        self.distance += 10
                        print("distance +10")
                    elif key == "j":
                        self.distance -= 10
                        print("distance -10")
                # Check for speed command
                elif action.startswith("speed"):
                    if key == "f":
                        self.speed += 10
                        msg = action
                        print(msg)
                    elif key == "g":
                        self.speed -= 10
                        msg = action
                        print(msg)
                # Check for program quit
                elif action == "quit":
                    print("quit")
                    self.send_msg("land")
                    sys.exit()
                # Otherwise, send standard command
                else:
                    msg = action
                    print(msg)
                break
        # Send the message to Tello
        if msg:
            self.send_msg(msg)

    def _open_socket(self):
        """
        Helper function to initialize and bind a socket to the drone.
        """
        host = ""
        port = 9000
        self.telloaddr = ("192.168.10.1", 8889)
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind((host, port))

    def _init_actions(self):
        """
        Helper function to clean up __init__ and define (keystroke, action)
        pairs.
        """
        self.actions = {
            "t": "takeoff",
            "l": "land",
            "x": f"up {self.distance}",
            "c": f"down {self.distance}",
            "w": f"forward {self.distance}",
            "a": f"left {self.distance}",
            "s": f"back {self.distance}",
            "d": f"right {self.distance}",
            "f": f"speed {self.speed}",
            "g": f"speed {self.speed}",
            "h": "distance +10",
            "j": "distance -10",
            "b": "battery?",
            "q": "quit",
        }
