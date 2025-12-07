from flask import Flask, render_template, request

app = Flask(__name__)


def compute(a: float, b: float, op: str) -> float:
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    if op == "mul":
        return a * b
    if op == "div":
        if b == 0:
            raise ZeroDivisionError
        return a / b
    raise ValueError("Unsupported operation")


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    a_raw = ""
    b_raw = ""
    op = "add"

    if request.method == "POST":
        a_raw = request.form.get("a", "").strip()
        b_raw = request.form.get("b", "").strip()
        op = request.form.get("op", "add")

        try:
            a_val = float(a_raw)
            b_val = float(b_raw)
            result = compute(a_val, b_val, op)
        except ValueError:
            error = "Будь ласка, введіть коректні числа."
        except ZeroDivisionError:
            error = "Ділення на нуль неможливе."
        except Exception:
            error = "Сталася помилка. Перевірте введені дані."

    return render_template(
        "web_index.html", result=result, error=error, a=a_raw, b=b_raw, op=op
    )


if __name__ == "__main__":
    app.run(debug=True, port=5002)

