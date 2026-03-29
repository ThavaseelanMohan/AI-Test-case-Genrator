from flask import Flask, render_template, request
from app.services import summarizer, test_generator, sql_generator, validator, suggestion_engine, alert_engine
from app.evaluation.metrics import calculate
from app.utils.logger import log

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    try:
        file = request.files["file"]
        action = request.form["action"]

        text = file.read().decode()

        if action == "test":
            output = test_generator.generate_test_cases(text)

        elif action == "sql":
            output = sql_generator.generate_sql(text)

        elif action == "summary":
            output = summarizer.summarize(text)

        elif action == "validate":
            test_cases = test_generator.generate_test_cases(text)
            output = validator.validate(test_cases, text)

            alert = alert_engine.check_alert(output)
            output += "\n\n" + alert

            metrics = calculate(test_cases, output)

        elif action == "suggest":
            test_cases = test_generator.generate_test_cases(text)
            validation = validator.validate(test_cases, text)
            metrics = calculate(test_cases, validation)

            output = suggestion_engine.suggest(metrics, validation)

        else:
            output = "Invalid action"

        log(f"Action executed: {action}")

        return render_template("index.html", output=output)

    except Exception as e:
        log(str(e))
        return render_template("index.html", output=str(e))

if __name__ == "__main__":
    app.run(debug=True)