"""
Author name: Uri Mendeleev

Program Name: server2-7

Date: 06.12.2025

Description: a server  that connects to the client and
receives commands from a connected client and returns
data according to the command.
the server disconnects from the client for
the command - "EXIT"
"""


import socket
import logging
import functions
import protocol


QUEUE_LEN = 1
IP_ADDRESS = "0.0.0.0"
PORT = 6777


def what_func(cmd,data,sock):
    """
    A function that checks wich
    command has been sent to the server and
    calls to the function that handles 
    the current command.
    """
    if cmd == "DIR":
        protocol.send("DIR_RES " + functions.dir_func(data), sock)
    elif cmd == "DELETE":
        protocol.send("DELETE_RES "+functions.delete(data),sock)
    elif cmd == "COPY":
        protocol.send("COPY_RES "+functions.copy(data),sock)
    elif cmd == "EXECUTE":
        protocol.send("EXECUTE_RES " + functions.execute(data), sock)
    elif cmd == "TAKE_SCREENSHOT":
        protocol.send("TAKE_SCREENSHOT_RES "+ functions.take_screenshot(), sock)
    elif cmd == "SEND_PHOTO":
        protocol.send("SEND_PHOTO_RES ".encode() + functions.send_photo(), sock)
    elif cmd == "NO_CMD":
        protocol.send("NO_CMD"+"Sorry, could not process your request",sock)


def main():
    """
    main function: a server  that connects to the client and receives
    commands from a connected client and returns
    data according to the command from client
    the server disconnects from the client for
    the command - "EXIT"
    """
    my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        my_socket.bind((IP_ADDRESS,PORT))
        my_socket.listen(QUEUE_LEN)
        logging.info("The server is running")
        while True:
            client_socket, client_address = my_socket.accept()
            try:
                while True:
                    request = protocol.recv(client_socket)
                    logging.info("Successfully received cmd and data from the client")
                    cmd = request[0].decode()
                    data = request[1].decode()
                    if cmd == "EXIT":
                        protocol.send("EXIT_RES The server has disconnected",client_socket)
                        break
                    what_func(cmd,data,client_socket)
            except socket.error as err:
                print('received socket error on client socket' + str(err))
            finally:
                client_socket.close()
                logging.info("The server has disconnected from the client")
    except socket.error as err:
        logging.error('received socket error on server socket' + str(err))
        print('received socket error on server socket' + str(err))

if __name__ == "__main__":
    logging.basicConfig(
        filename="server27.log",
        filemode="a",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s")

    main()