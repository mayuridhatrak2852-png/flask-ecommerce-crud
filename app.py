from flask import Flask, render_template, request, redirect
import pandas as pd
import os

app = Flask(__name__)

# Create CSV file if not exists
if not os.path.exists("products.csv"):
    df = pd.DataFrame(columns=["id", "name", "price", "category"])
    df.to_csv("products.csv", index=False)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        new_id = int(request.form['id'])
        name = request.form['name']
        price = request.form['price']
        category = request.form['category']

        df = pd.read_csv("products.csv")
        df.loc[len(df)] = [new_id, name, price, category]
        df.to_csv("products.csv", index=False)

        return redirect('/')

    df = pd.read_csv("products.csv")
    products = df.to_dict(orient='records')
    return render_template("index.html", products=products)


@app.route('/delete/<int:product_id>')
def delete(product_id):
    df = pd.read_csv("products.csv")
    df = df[df['id'] != product_id]
    df.to_csv("products.csv", index=False)
    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)