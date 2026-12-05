from globals import *

def welcome_message(interface_language):
    message = {
        1: WELCOME_UZ,
        2: WELCOME_RU,
        3: WELCOME_EN
    }
    return message[interface_language]

def choose_language_message(interface_language):
    return CHOOSE_LANG[interface_language]

def language_menu():
    keyboard = {
        "keyboard": [
            [{"text":BTN_LANG_UZ}],
            [{"text": BTN_LANG_RU}],
            [{"text": BTN_LANG_EN}],
        ],
        "resize_keyboard": True,
        "one_time_keyboard": True,
    }
    return keyboard

def first_name(interface_language):
    return TEXT_ENTER_FIRST_NAME[interface_language]

def last_name(interface_language):
    return TEXT_ENTER_LAST_NAME[interface_language]

def main_menu(interface_language):

    keyboard = {
        "keyboard": [
            [{"text": BTN_TRANSLATE[interface_language]}],
            [{"text": BTN_HISTORY[interface_language]}],
            [{"text": BTN_SETTINGS[interface_language]}],
            [{"text": BTN_ABOUT_BOT[interface_language]}]
        ],
        "resize_keyboard": True,
    }

    return keyboard

def translate_menu(interface_language):

    keyboard = {
        "keyboard": [
            [{"text": BTN_TRANSLATE_UZ[interface_language]}],
            [{"text": BTN_TRANSLATE_RU[interface_language]}],
            [{"text": BTN_TRANSLATE_EN[interface_language]}],
            [{"text": BTN_BACK[interface_language]}],
        ],
        "resize_keyboard": True,
    }
    return keyboard

def settings_menu(interface_language):
    keyboard = {
        "keyboard": [
            [{"text": BTN_LANG_UZ[interface_language]}],
            [{"text": BTN_LANG_RU[interface_language]}],
            [{"text": BTN_LANG_EN[interface_language]}],
            [{"text": BTN_BACK[interface_language]}],
        ],
        "resize_keyboard": True,
    }
    return keyboard

def about_menu(interface_language):
    return ABOUT_BOT[interface_language]

def translation_result(target_language,insterface_language):

    result_table = {
        "uz": CHOOSE_TRANSLATE_UZ,
        "ru": CHOOSE_TRANSLATE_RU,
        "en": CHOOSE_TRANSLATE_EN
    }
    return result_table[target_language][insterface_language]

def choose_target_message(interface_language):
    return TEXT_CHOOSE_TARGET[interface_language]

def send_text_message(interface_language):
    return TEXT_SEND_TEXT[interface_language]

def translation_message(interface_language):
    return TEXT_TRANSLATING[interface_language]

def registered_message(interface_language):
    return TEXT_REGISTERED[interface_language]

def empty_history_message(interface_language):
    return TEXT_EMPTY_HISTORY[interface_language]

def settings_message(interface_language):
    return TEXT_SETTINGS[interface_language]

def back_menu(interface_language):

    keyboard = {
        "keyboard": [
            [{"text": BTN_BACK[interface_language]}]
        ],
        "resize_keyboard": True
    }

    return keyboard