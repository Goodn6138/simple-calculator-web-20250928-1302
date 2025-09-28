// Simple addition function provided in the task
function calculateSum(a, b) {
    return a + b;
}

document.addEventListener('DOMContentLoaded', function () {
    const btn = document.getElementById('calcBtn');
    btn.addEventListener('click', function () {
        const a = parseFloat(document.getElementById('numA').value) || 0;
        const b = parseFloat(document.getElementById('numB').value) || 0;
        const sum = calculateSum(a, b);
        document.getElementById('result').innerText = `Result: ${sum}`;
    });
});