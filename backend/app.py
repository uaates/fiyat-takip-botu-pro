from flask import Flask, request, jsonify
from flask_cors import CORS
from scraper import get_price
from mailer import send_email

app = Flask(__name__)
CORS(app)

@app.route("/api/check_price", methods=["POST"])
def check_price():
    data = request.get_json()
    product_name = data.get("name")
    site = data.get("site")
    email = data.get("email")
    password = data.get("password")
    last_price = data.get("last_price")

    price, link = get_price(product_name, site)
    if not price:
        return jsonify({"error": "Fiyat alınamadı"}), 400

    if last_price and price != last_price:
        send_email(
            f"{site} Fiyat Değişimi!",
            f"{product_name} ürününün fiyatı değişti:\nEski Fiyat: {last_price} TL\nYeni Fiyat: {price} TL\nLink: {link}",
            email, password
        )

    return jsonify({"price": price, "link": link})
    

if __name__ == "__main__":
    app.run(debug=True)
