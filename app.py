from flask import Flask, render_template, request, jsonify
import pandas as pd
import plotly.express as px
import io, base64
from analysis import process_query
from models import ask_model

app = Flask(__name__)

df_memory = None  # stores uploaded CSV

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/upload', methods=['POST'])
def upload_csv():
    global df_memory
    file = request.files['file']
    df_memory = pd.read_csv(file)
    return jsonify({"status": "success", "message": "CSV uploaded successfully!"})

@app.route('/query', methods=['POST'])
def query():
    global df_memory
    if df_memory is None:
        return jsonify({"status": "error", "message": "Please upload a CSV first."})

    user_query = request.json['query']
    # Step 1: Ask LLM to interpret query
    instructions = ask_model(user_query, df_memory.head().to_dict())
    # Step 2: Run analysis
    result_text, chart = process_query(instructions, df_memory)

    return jsonify({"status": "success", "text": result_text, "chart": chart})

if __name__ == '__main__':
    app.run(debug=True)
