from globals import *

def main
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

def language_menu(interface_language):
    keyboard = {
        "keyboard": [
            [{"text": BTN_LANG_UZ[interface_language]}],
            [{"text": BTN_LANG_RU[interface_language]}],
            [{"text": BTN_LANG_EN[interface_language]}],
            [{"text": BTN_BACK[interface_language]}],
        ],
        "resize_keyboard": True,
        "on_time_keyboard": True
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
    if BTN_ABOUT_BOT == interface_language:
        keyboard = [
            [{"text": ABOUT_BOT[interface_language]}],
            [{"text": ABOUT_BOT[interface_language]}],
            [{"text": ABOUT_BOT[interface_language]}],
            [{"text": BTN_BACK[interface_language]}],
        ],
    return keyboard(interface_language)

def back_menu(interface_language):

    keyboard = {
        "keyboard": [
            [{"text": BTN_BACK[interface_language]}]
        ],
        "resize_keyboard": True
    }

    return keyboard