"""mini-redis: 직접 만든 해시맵 위에서 도는 명령행 키-값 저장소."""

from hash_map import HashMap

PROMPT = "mini-redis> "


def parse(line):
    """입력 한 줄을 명령어와 인자로 나눈다.

    공백으로 나누되 큰따옴표 안의 공백은 값의 일부로 둔다.
    따옴표 안에서는 \\" 와 \\\\ 만 특수하게 읽는다.
    닫히지 않은 따옴표는 줄 끝까지를 값으로 본다.
    """
    words, current = [], ""
    started = quoted = escaped = False
    for char in line:
        if escaped:
            current += char if char == '"' or char == "\\" else "\\" + char
            escaped = False
        elif quoted and char == "\\":
            escaped = True
        elif char == '"':
            quoted, started = not quoted, True
        elif char.isspace() and not quoted:
            if started:
                words.append(current)
            current, started = "", False
        else:
            current += char
            started = True
    if escaped:
        current += "\\"
    if started:
        words.append(current)
    return words


class Store:
    """명령어를 받아 해시맵을 다루고, 화면에 보일 문자열을 돌려준다."""

    def __init__(self):
        self._data = HashMap()

    def execute(self, words):
        """명령어 하나를 실행한다. 이름은 대소문자를 구분하지 않는다."""
        typed, args = words[0], words[1:]
        name = typed.upper()
        if name == "SET":
            arity, handler = 2, self._set
        elif name == "GET":
            arity, handler = 1, self._get
        elif name == "DEL":
            arity, handler = 1, self._del
        elif name == "EXISTS":
            arity, handler = 1, self._exists
        elif name == "DBSIZE":
            arity, handler = 0, self._dbsize
        elif name == "KEYS":
            arity, handler = 0, self._keys
        else:
            return f"(error) ERR unknown command '{typed}'"
        if len(args) != arity:
            return f"(error) ERR wrong number of arguments for '{typed}' command"
        return handler(*args)

    def _set(self, key, value):
        self._data.put(key, value)
        return "OK"

    def _get(self, key):
        value = self._data.get(key)
        return "(nil)" if value is None else f'"{value}"'

    def _del(self, key):
        return f"(integer) {int(self._data.remove(key))}"

    def _exists(self, key):
        return f"(integer) {int(self._data.contains(key))}"

    def _dbsize(self):
        return f"(integer) {len(self._data)}"

    def _keys(self):
        lines = [f'{number}. "{key}"' for number, key in enumerate(self._data.keys(), 1)]
        return "\n".join(lines) if lines else "(empty array)"


def main():
    """프롬프트를 띄우고 exit, quit 또는 입력 끝(Ctrl+D)까지 반복한다."""
    store = Store()
    while True:
        try:
            words = parse(input(PROMPT))
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if not words:
            continue
        if len(words) == 1 and words[0].lower() in ("exit", "quit"):
            return
        print(store.execute(words))


if __name__ == "__main__":
    main()
