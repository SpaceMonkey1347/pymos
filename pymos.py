from pynput.keyboard import Key, KeyCode, Controller, Listener
import time

_controller = Controller()

_listeners = {}

def _key_to_string(key: Key | KeyCode | str) -> str | None:
    if isinstance(key, Key):
        return key.name
    if isinstance(key, KeyCode):
        return key.char
    if isinstance(key, str):
        return key.lower()


def _keys_equal(key_a: str | Key | KeyCode, key_b: str | Key | KeyCode) -> bool:
    if _key_to_string(key_a) == _key_to_string(key_b):
        return True
    return False


def _is_typeable(key):
    return isinstance(key, KeyCode) and key.char is not None


def add_alias(
        typed_text: str,
        replacement_text: str,
        timeout: float | None = 2,
        match_prefix: bool = False,
        trigger: str | Key | KeyCode | None = Key.space
) -> None:
    buffer = ''
    last_press = -1
    def process_key(key):
        nonlocal buffer
        nonlocal last_press
        curr_press = time.time()
        if timeout and curr_press - last_press > timeout:
            buffer = ''
        last_press = curr_press

        if _is_typeable(key):
            buffer += key.char

        if trigger and not _keys_equal(key, trigger):
            return

        if buffer == typed_text or (match_prefix and buffer.endswith(typed_text)):
            buffer = ''
            if _is_typeable(trigger):
                _controller.tap(Key.backspace)
            for _ in range(len(typed_text)):
                _controller.tap(Key.backspace)
            _controller.type(replacement_text)

        if trigger:
            buffer = ''
    _listeners[process_key] = process_key


def _on_press(key, injected):
    if injected:
        return
    for listener in _listeners:
        listener(key)


_listener = Listener(
    on_press=_on_press,
)
_listener.start()
