let foodItems = [
    {
        id: 1,
        name: "Paneer pizza",
        price: 250,
        available: true
    },
    {
        id: 2,
        name: "Aloo tikki burger",
        price: 120,
        available: true
    },
    {
        id: 3,
        name: "White sauce pasta",
        price: 180,
        available: true
    },
    {
        id: 4,
        name: "Grilled sandwich",
        price: 100,
        available: true
    },
    {
        id: 5,
        name: "Masala fries",
        price: 150,
        available: true
    }
];
let itemPrice = 250;              // Number
let customerName = "Rahul";       // String
let isAvailable = true;           // Boolean
let orderDetails = null;          // Null
let deliveryTime;                 // Undefined
let restaurant = {                // Object
    name: "After Hours",
    location: "India"
};
let menu = ["Paneer pizza", "Aloo tikki burger", "White sauce pasta"];  // Array
function placeOrder() {
    let name = prompt("Enter your name:");
    if (name === null || name.trim() === "") {
        alert("Please enter a valid customer name.");
        return;
    }
    let quantity = Number(prompt("Enter quantity:"));
    if (!Number.isInteger(quantity) || quantity <= 0) {
        alert("Please enter a valid positive quantity.");
        return;
    }
    let isMember = confirm("Are you a registered member?");
    let itemID = Number(prompt(
        "Enter Food Item ID:\n1. Paneer pizza\n2. Aloo tikki burger\n3. White sauce pasta\n4. Grilled sandwich\n5. Masala fries"
    ));
    let selectedItem = foodItems.find(function(item) {
        return item.id === itemID;
    });
    if (selectedItem === undefined) {
        alert("Invalid Food Item ID.");
        return;
    }
    if (selectedItem.available === false) {
        alert("Sorry! This food item is not available.");
        return;
    }
    let foodNames = foodItems.map(function(item) {
        return item.name;
    });
    console.log("Food Item Names:");
    console.log(foodNames);
    let cheapItems = foodItems.filter(function(item) {
        return item.price < 200;
    });
    console.log("Food Items Below ₹200:");
    console.log(cheapItems);
    console.log("Available Food Items:");
    foodItems.forEach(function(item) {
        if (item.available === true) {
            console.log(item.name + " - ₹" + item.price);
        }
    });
    let totalMenuValue = foodItems.reduce(function(total, item) {
        return total + item.price;
    }, 0);
    console.log("Total Value of All Food Items:");
    console.log("₹" + totalMenuValue);
    let totalAmount = selectedItem.price * quantity;
    let bill = totalAmount;
    
    let eligible = (isMember === true && totalAmount >= 500);
    let nonMemberEligible = (isMember === false && totalAmount >= 500);
    console.log("Registered Member:", isMember);
    console.log("Order Amount:", totalAmount);
    console.log("Member Discount Eligible:", eligible);
    console.log("Non-Member Discount Eligible:", nonMemberEligible);
    let discount = totalAmount >= 500
        ? (isMember ? totalAmount * 0.15 : totalAmount * 0.05)
        : 0;
    bill -= discount;
    let summary =
        "ONLINE FOOD ORDER BILL\n\n" +
        "Customer Name: " + name + "\n" +
        "Food Item: " + selectedItem.name + "\n" +
        "Quantity: " + quantity + "\n" +
        "Price Per Item: ₹" + selectedItem.price + "\n" +
        "Total Amount: ₹" + totalAmount + "\n" +
        "Discount: ₹" + discount.toFixed(2) + "\n" +
        "Final Payable Amount: ₹" + bill.toFixed(2);
    document.getElementById("receipt").textContent = summary;
    alert(summary);
    console.log("FINAL BILL SUMMARY");
    console.log("Customer Name:", name);
    console.log("Food Item:", selectedItem.name);
    console.log("Quantity:", quantity);
    console.log("Total Amount: ₹" + totalAmount);
    console.log("Discount: ₹" + discount.toFixed(2));
    console.log("Final Payable Amount: ₹" + bill.toFixed(2));
}
