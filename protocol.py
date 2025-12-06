"""
Author name: Uri Mendeleev

Program Name: protocol

Date: 06.12.2025

Description: the protocol that serves
the client and the server both
"""


import logging


def send(cmd_and_data, sock):
    """
    The sending part in the protocol.
    receives socket, cmd and data attached
    (body),puts the len of both
    at the start,"~" after and the
    body, converts it all to
    binary and sends it through
    the socket
    :return: nothing
    """
    if isinstance(cmd_and_data, bytes):
        logging.info("PROTOCOL: data is binary")
        length = len(cmd_and_data)
        header = f"{length}~".encode()
        logging.info("PROTOCOL: converted header to bytes")
        sock.sendall(header + cmd_and_data)
        logging.info("PROTOCOL: sent header and data")
    else:
        body = cmd_and_data.encode()
        logging.info("PROTOCOL: converted data to bytes")
        length = len(body)
        header = f"{length}~".encode()
        logging.info("PROTOCOL: converted header to bytes")
        sock.sendall(header + body)
        logging.info("PROTOCOL: sent header and data")


def recv(sock):
    """
    The receiving part in the protocol.
    receives socket.
    first, receives the len of the
    body through the socket using
    a loop and after it,
    receives all the body through
    the socket using a while loop
    that ensures all the body has been
    received. separates the body to
    cmd and data.
    :return: a tuple that has
    the cmd and data
    """
    length_bytes = b""
    try:
        while True:
            one_byte = sock.recv(1)
            if one_byte == b"~":
                break
            length_bytes += one_byte
        try:
            length = int(length_bytes.decode())
            logging.info("PROTOCOL: received length")
        except ValueError:
            logging.error("PROTOCOL: ValueError")
            return "NO_CMD".encode(),"Sorry, could not process your request".encode()
        data = b""
        while len(data) < length:
            part = sock.recv(length - len(data))
            data += part
        logging.info("PROTOCOL: received body of message")
        parts = data.split(b" ", 1)
        logging.info("PROTOCOL: separated the body to cmd and data")
        if len(parts) == 1:
            logging.info("PROTOCOL: returned cmd with no data")
            return parts[0],b""
        else:
            logging.info("PROTOCOL: returned cmd and data")
            return parts[0],parts[1]
    except ConnectionResetError as err:
        logging.error('PROTOCOL: received connection error' + str(err))
        print('received connection error' + str(err))
        return "",'received connection error' + str(err)


if __name__== "__main__":
    logging.basicConfig(
        filename="protocol.log",
        filemode="a",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s")