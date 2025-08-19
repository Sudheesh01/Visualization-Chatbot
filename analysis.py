import pandas as pd
import plotly.express as px
import io, base64, json

def process_query(instructions, df):
    try:
        instr = json.loads(instructions)
    except:
        return "Model failed to return valid JSON.", None

    chart_type = instr.get("chart_type", "bar")
    cols = instr.get("columns", [])
    summary = instr.get("summary", "")

    # Generate chart
    fig = None
    if chart_type == "bar" and len(cols) >= 2:
        fig = px.bar(df, x=cols[0], y=cols[1])
    elif chart_type == "line" and len(cols) >= 2:
        fig = px.line(df, x=cols[0], y=cols[1])
    elif chart_type == "pie" and len(cols) >= 2:
        fig = px.pie(df, names=cols[0], values=cols[1])

    chart_base64 = None
    if fig:
        buf = io.BytesIO()
        fig.write_image(buf, format="png")
        chart_base64 = base64.b64encode(buf.getvalue()).decode()

    return summary, chart_base64
