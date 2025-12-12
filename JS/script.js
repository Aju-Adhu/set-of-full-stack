let num1 = Number(prompt("Enter the bill amount:"));
let mem = prompt("Do you have any membership card? (yes/no)").toLowerCase();

let discount = 0;
let extra = 0;

// Discount slabs
if (num1 < 1000) {
    document.writeln("No discount for you<br>");
} 
else if (num1 >= 1000 && num1 < 2000) {
    discount = num1 * 0.03;
} 
else if (num1 >= 2000 && num1 < 5000) {
    discount = num1 * 0.05;
} 
else if (num1 >= 5000) {
    discount = num1 * 0.10;
}

// Extra 3% discount for membership card (only if bill ≥ 1000)
if (num1 >= 1000 && mem === "yes") {
    extra = num1 * 0.03;
    document.writeln("Extra membership discount applied: " + extra + "<br>");
}

// Display discount amount
document.writeln("Main discount: " + discount + "<br>");

let finalAmount = num1 - (discount + extra);

document.writeln("Final bill amount: ₹" + finalAmount + "<br>");
console.log("Final bill amount:", finalAmount);
