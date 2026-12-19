function generateBill() {
    let customerName = prompt("Enter customer name:");
    if (customerName === null || customerName.trim() === "") {
        alert("Please enter a valid customer name.");
        return;
    }
    const amount = prompt("Purchase amount in rupees");
    if (amount === null || amount.trim() === "") return;
    let purchaseAmount = Number(amount);
    if (!Number.isFinite(purchaseAmount) || purchaseAmount < 0) {
        alert("Please enter a valid purchase amount.");
        return;
    }
    let isPremium = confirm(
        "Are you a Premium Member?"
    );
    let discountAmount = 0;
    let finalAmount = purchaseAmount;
    let storeName = "Campus Shelf"; // String
    let isValid = true; // Boolean
    let paymentMethod = null; // Null
    let deliveryDate; // Undefined
    let customer = {
        name: customerName,
        premium: isPremium
    }; // Object
    let products = [
        "Electronics",
        "Clothing",
        "Accessories"
    ]; // Array
    let isEligible = purchaseAmount >= 2000;
    let eligibleCustomer =
        isPremium && isEligible;
    let discountRate = isEligible
        ? (isPremium ? 0.20 : 0.10)
        : 0;
    discountAmount = purchaseAmount * discountRate;
    finalAmount -= discountAmount;
    let membershipStatus = isPremium
        ? "Premium Member"
        : "Regular Member";
    let summary =
        "CAMPUS SHELF\n\n" +
        "Customer Name: " + customer.name + "\n" +
        "Purchase Amount: ₹" + purchaseAmount + "\n" +
        "Membership: " + membershipStatus + "\n" +
        "Discount: ₹" + discountAmount.toFixed(2) + "\n" +
        "Final Payable: ₹" + finalAmount.toFixed(2);
    alert(summary);
    document.getElementById("result").textContent = summary;
    console.log(storeName);
    console.log(isValid);
    console.log(paymentMethod);
    console.log(deliveryDate);
    console.log(customer);
    console.log(products);
    console.log(eligibleCustomer);
}
