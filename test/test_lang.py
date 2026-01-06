def test_char():
    print("\uf704")


def test_dict():
    data = {}
    print("data is None = ", data is None)
    print("data is None = ", len(data) == 0)
    print("data.get('x', None) = ", data.get("x", None))
    print("data.get('x', None) is None = ", data.get("x", None) is None)


def test_timer():
    from slint import Timer

    timer = Timer()
    timer.start()
    print("timer.elapsed() = ", timer.elapsed())


if __name__ == "__main__":
    test_timer()
