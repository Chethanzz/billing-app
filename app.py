from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def receiver():
    return render_template("receiver.html")




@app.route('/dashboard', methods=['POST'])
def dashboard():

    name = request.form['name']
    mobile = request.form['mobile']
    
    # Validate mobile number
    if not mobile.isdigit() or len(mobile) != 10:
        return "Invalid mobile number. Must be exactly 10 digits.", 400

    # Get multiple items
    items = request.form.getlist('item[]')
    prices = request.form.getlist('price[]')
    gsts = request.form.getlist('gst[]')
    
    # Calculate for each item
    bill_items = []
    grand_total = 0
    
    for i in range(len(items)):
        item = items[i]
        price = float(prices[i])
        gst = float(gsts[i])
        
        gst_amount = price * gst / 100
        total = price + gst_amount
        grand_total += total
        
        bill_items.append({
            'item': item,
            'price': price,
            'gst': gst,
            'gst_amount': gst_amount,
            'total': total
        })

    return render_template(
        "dashboard.html",
        name=name,
        mobile=mobile,
        bill_items=bill_items,
        grand_total=grand_total
    )


if __name__ == "__main__":
    app.run(debug=True)
    