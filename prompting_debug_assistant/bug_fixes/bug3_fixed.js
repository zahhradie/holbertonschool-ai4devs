function calculateDiscount(price, discountPercent) {
    if (price < 0) {
        return "Invalid price";
    }

    if (discountPercent < 0 || discountPercent > 100) {
        return "Invalid discount";
    }

    const discount = price * discountPercent / 100;
    const finalPrice = price - discount;

    return finalPrice;
}

const productPrice = 100;
const discount = 20;

const result = calculateDiscount(productPrice, discount);

console.log("Final price:", result);
