function sum() {
    
    let a = Number(document.getElementById("num01").value);
    let b = Number(document.getElementById("num02").value);
    let result = a + b;
    document.getElementById("answer").textContent = "Сума = " + result;
}
