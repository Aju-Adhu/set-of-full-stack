
function displayTable() {
    let m = Number(document.getElementById("m").value);
    let n = Number(document.getElementById("n").value);

    let i = 1;
    let output = "";

    while (i <= n) {
        output += `${m} × ${i} = ${m * i} <br>`;
        i++;
    }

    document.getElementById("result").innerHTML = output;
}
