"""
Author name: Uri Mendeleev

Program Name: 2-7.client

Date: 06.12.2025

Description: a client that connects
to a server
the client sends command to the server:
DIR,DELETE,COPY,TAKE_SCREENSHOT,SEND_PHOTO,EXECUTE
and receives data from the server according
to the data and command from the input.
the command EXIT disconnects the server
from the client
"""

import protocol
import socket
import logging


FUNC_DICT = {"DIR": " - Prints all of the files in a directory",
             "DELETE":" - Deletes a file",
             "COPY":" - Copies file to another file",
             "EXECUTE":" - Opens an app",
             "TAKE_SCREENSHOT":" - Takes screenshot and saves it in the servers computer",
             "SEND_PHOTO":" - Sends the printscreen to the client",
             "EXIT":" - Disconnects from the server"}
IP_ADDRESS = "127.0.0.1"
PORT = 6777


def main():
    """
    main function: a client that connects to
    the server
    the client sends command to the server
    and receives data from the server according
    to the data and command from the input.
    the command EXIT disconnects the server
    from the client
    """
    print("Welcome to Uri's 2.7 assignment!")
    for key, value in FUNC_DICT.items():
        print(key+value)
    print()
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        my_socket.connect((IP_ADDRESS,PORT))
        logging.info("Successfully connected to the server")
        try:
            while True:
                user_input = input("please enter a command: ")
                while user_input.split(" ",1)[0] not in FUNC_DICT:
                    print("Please select a valid command")
                    user_input = input("please enter a command: ")
                logging.info("User input is: "+user_input)
                protocol.send(user_input,my_socket)
                logging.info("Sent cmd and data to the server")
                response = protocol.recv(my_socket)
                logging.info("Received data from server")
                data = response[1]
                try:
                    data = data.decode()
                    print(data)
                    logging.info("Server sent: " + response[1].decode())
                except UnicodeDecodeError:
                    with open(r"serverscreen.jpg", "wb") as f:
                        f.write(data)
                    print("Photo sent successfully")
                    logging.info("Server sent: Photo sent successfully")
                finally:
                    if user_input == "EXIT":
                        break
        except socket.error as err:
            print('received socket error ' + str(err))
            logging.error('received socket error ' + str(err))
        finally:
            my_socket.close()
            logging.info("Disconnected from the server")
    except socket.error as err:
        print('received socket error ' + str(err))
        logging.error('received socket error ' + str(err))


if __name__ == "__main__":
    logging.basicConfig(
        filename="client27.log",
        filemode="a",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    main()