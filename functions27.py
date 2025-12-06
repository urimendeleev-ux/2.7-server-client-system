"""
Author name: Uri Mendeleev

Program Name: functions27

Date: 01.11.2025

Description: functions
that serve the server in executing
the client's commands.
"""


import glob
import os
import shutil
import subprocess
from shutil import SameFileError
import pyautogui
import logging


ASSERT_FILE1_PATH = os.path.join(r"./assert_directory","useless_file1.txt")
ASSERT_FILE2_PATH = os.path.join(r"./assert_directory","useless_file2.txt")
ASSERT_FAKE_FILE1_PATH = os.path.join(r"./assert_directory","imaginary_file1.txt")
ASSERT_FAKE_FILE2_PATH = os.path.join(r"./assert_directory","imaginary_file2.txt")


def dir_func(directory):
    """
    receives directory and puts
    all of its files in a list
    :return: files_list - the list with
    all the files in the directory
    """
    if not os.path.exists(directory):
        logging.error("This directory doesn't exist")
        return "This directory doesn't exist"
    if not os.path.isdir(directory):
        logging.error(directory + " is not a directory")
        return directory + " is not a directory"
    files_list = glob.glob(rf"{directory}\*.*")
    files_list = "\n".join(files_list)
    logging.info("Dir completed successfully")
    return files_list


def delete(file_name):
    """
    receives file and deletes it  
    :return: a messege that informs
    that the file has been deleted/
    type of error
    """
    try:
        os.remove(file_name)
        logging.info("The file has been deleted")
        return "The file has been deleted"
    except FileNotFoundError:
        logging.error("Could not delete file because it does not exist")
        return "This file does not exist"
    except PermissionError:
        logging.error("Could not delete file due to a permission error")
        return "Do not have permission to delete this file"
    except IsADirectoryError:
        logging.error("Could not delete file because it is a dictionary")
        return "Can not remove a directory"


def copy(file_to_copy_file_to_paste):
    """
    receives 2 file attached and copies
    the first one to the second 
    :return: a messege that informs
    that the files have been copied
    to each other/type of error
    """
    try:
        file_to_copy = file_to_copy_file_to_paste.split(" ")[0]
        file_to_paste = file_to_copy_file_to_paste.split(" ")[1]
        if not os.path.exists(file_to_copy) and not os.path.exists(file_to_paste):
            logging.error("both files does not exists")
            return "both files does not exists"
        elif not os.path.exists(file_to_copy):
            logging.error("The file '"+file_to_copy+"' does not exists")
            return "The file '"+file_to_copy+"' does not exists"
        elif not os.path.exists(file_to_paste):
            logging.error("The file '"+file_to_paste+"' does not exists")
            return "The file '"+file_to_paste+"' does not exists"
        else:
            shutil.copy(file_to_copy,file_to_paste)
            logging.info("The file has been copied successfully")
            return "The file has been copied successfully"
    except SameFileError:
        logging.error("Both files are the same")
        return "Both files are the same"


def execute(app_name):
    """
    receives and app and opens it.
    :return: a messege that informs
    that the app has been
    opened/type of error
    """
    try:
        subprocess.call(app_name)
        logging.info("The app has been opened successfully")
        return "The app has been opened successfully"
    except FileNotFoundError:
        logging.error("This app doesn't exists")
        return "This app doesn't exists"


def take_screenshot():
    """
    takes screenshot and saves it
    :return: a messege that informs
    that the screenshot has been
    taken/type of error
    """
    try:
        image = pyautogui.screenshot()
        image.save(r"screen.jpg")
        logging.info("Screenshot has been saved successfully")
        return "Screenshot has been saved successfully"
    except OSError:
        logging.error("The screenshot has failed due to OSError")
        return "The screenshot has failed"


def send_photo():
    """
    part of sending the screenshot
    :return: binary_photo - the
    binary data of the screenshot
    """
    if os.path.exists(r"screen.jpg"):
        with open(r"screen.jpg", "rb") as f:
            binary_photo = f.read()
        logging.info("Returned the binary photo")
        return binary_photo
    else:
        logging.error("The screenshot does not exist")
        return "The screenshot does not exist".encode()


def assertions():
    """
    Automatic checks of the file -
    assertions
    :return: it does not return.
    """
    if not os.path.exists("assert_directory"):
        os.makedirs("assert_directory")
        if not os.path.exists(ASSERT_FILE1_PATH) or not os.path.exists(ASSERT_FILE2_PATH):
            open(ASSERT_FILE1_PATH,"w").close()
            with open(ASSERT_FILE2_PATH,"w") as f2:
                f2.write("COPIED SUCCESSFULLY")
            assert copy(ASSERT_FILE2_PATH+" "+ASSERT_FILE1_PATH) == "The file has been copied successfully"
            with open(ASSERT_FILE1_PATH, "r") as f1:
                file2_data = f1.read()
            assert file2_data == "COPIED SUCCESSFULLY"
        else:
            logging.info("Could not execute previous asserts because the existing"
                         " file may impact the asserts results")
        if not os.path.exists(ASSERT_FAKE_FILE1_PATH):
            assert execute(ASSERT_FAKE_FILE1_PATH) == "This app doesn't exists"
            assert copy(ASSERT_FAKE_FILE1_PATH + " " + ASSERT_FILE1_PATH) == "The file '" + ASSERT_FAKE_FILE1_PATH + "' does not exists"
        else:
            logging.info("Could not execute previous asserts because the existing"
                         " file may impact the asserts results")
        if not os.path.exists(ASSERT_FAKE_FILE2_PATH):
            assert copy(ASSERT_FILE2_PATH + " " + ASSERT_FAKE_FILE2_PATH) == "The file '" + ASSERT_FAKE_FILE2_PATH + "' does not exists"
        else:
            logging.info("Could not execute previous asserts because the existing"
                         " file may impact the asserts results")
        if not os.path.exists(ASSERT_FAKE_FILE1_PATH) and not os.path.exists(ASSERT_FAKE_FILE2_PATH):
            assert copy(ASSERT_FAKE_FILE1_PATH+" "+ASSERT_FAKE_FILE2_PATH) == "both files does not exists"
        else:
            logging.info("Could not execute previous asserts because the existing"
                         " file may impact the asserts results")
        assert copy(ASSERT_FILE1_PATH+" "+ASSERT_FILE1_PATH) == "Both files are the same"
        delete(ASSERT_FILE2_PATH)
        assert dir_func(r"./assert_directory") == r"./assert_directory\useless_file1.txt"
        shutil.rmtree(r"./assert_directory")
    else:
        logging.info("Could not execute assertions due to"
                     " a problem caused by attempting to override an"
                     " existing directory")

if __name__== "__main__":
    logging.basicConfig(
        filename="functions27.log",
        filemode="a",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s")
    assertions()
    logging.info("Assertions completed successfully")