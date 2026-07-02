import io
import contextlib


def execute_python(code: str):

    buffer = io.StringIO()

    try:

        with contextlib.redirect_stdout(buffer):

            exec(code)

        return buffer.getvalue()

    except Exception as e:

        return str(e)