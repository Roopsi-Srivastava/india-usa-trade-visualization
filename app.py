from flask import Flask, render_template
from data import df_exports, df_imports, plot_pie

app = Flask(__name__)

@app.route('/')
def index():
    plots = {
        "exports_fruits": plot_pie(df_exports, "Fruits", "Fruits Exported from India to USA", "exports_fruits.png"),
        "exports_vegetables": plot_pie(df_exports, "Vegetables", "Vegetables Exported from India to USA", "exports_vegetables.png"),
        "exports_dairy": plot_pie(df_exports, "Dairy", "Dairy Exported from India to USA", "exports_dairy.png"),
        "imports_fruits": plot_pie(df_imports, "Fruits", "Fruits Imported to India from USA", "imports_fruits.png"),
        "imports_vegetables": plot_pie(df_imports, "Vegetables", "Vegetables Imported to India from USA", "imports_vegetables.png"),
        "imports_dairy": plot_pie(df_imports, "Dairy", "Dairy Imported to India from USA", "imports_dairy.png"),
    }
    return render_template('index.html', plots=plots)

if __name__ == '__main__':
    app.run(debug=True)
