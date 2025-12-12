function findSum() {
    let num = Number(document.getElementById("num").value);
    let sum = 0;

    for (let i = 1; i <= num; i++) {
        if (i % 2 !== 0 && i % 3 !== 0 && i % 5 !== 0) {
            sum += i;
        }
    }

    document.getElementById("result").innerHTML = 
        "Sum = " + sum;
}
