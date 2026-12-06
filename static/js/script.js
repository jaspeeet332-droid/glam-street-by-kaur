let cart = [];

function addToCart(name, price) {
    cart.push({
        name: name,
        price: price
    });

    showCart();
}

function showCart() {
    let cartDiv = document.getElementById("cart");

    let total = 0;
    let html = "";

    cart.forEach((item, index) => {
        total += item.price;

        html += `
            <p>
                ${item.name} - ₹${item.price}
                <button onclick="removeItem(${index})">Remove</button>
            </p>
        `;
    });

    html += `<h3>Total: ₹${total}</h3>`;

    cartDiv.innerHTML = html;
}

function removeItem(index) {
    cart.splice(index, 1);
    showCart();
}

function orderOnInstagram() {

    if (cart.length === 0) {
        alert("Please add products to your cart!");
        return;
    }

    let message = "Hello Glam Street by Kaur! ♡\n\n";
    let total = 0;

    cart.forEach(item => {
        message += item.name + " - ₹" + item.price + "\n";
        total += item.price;
    });

    message += "\nTotal Amount: ₹" + total;
    message += "\nI want to place this order!";

    navigator.clipboard.writeText(message).then(() => {
        alert("Your order details are copied! Paste them in our Instagram DM.");
        window.open("https://www.instagram.com/glamstreet.by_kaur/", "_blank");
    });
}