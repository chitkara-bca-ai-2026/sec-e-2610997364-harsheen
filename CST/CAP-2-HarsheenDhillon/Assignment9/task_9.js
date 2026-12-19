function calculateGrade() {
    let name = document.getElementById("studentName").value.trim();
    let marksInput = document.getElementById("marks").value;
    let marks = Number(marksInput);
    let grade;
    if (name === "") {
        document.getElementById("result").innerHTML =
            "<p class='error'>Please enter the student name.</p>";
        return;
    }
    if (marksInput === "" || !Number.isFinite(marks) ||
        marks < 0 || marks > 100) {
        document.getElementById("result").innerHTML =
            "<p class='error'>Invalid Marks! Please enter marks between 0 and 100.</p>";
        return;
    }
    if (marks >= 90) {
        grade = "A+";
    }
    else if (marks >= 80) {
        grade = "A";
    }
    else if (marks >= 70) {
        grade = "B";
    }
    else if (marks >= 60) {
        grade = "C";
    }
    else if (marks >= 40) {
        grade = "D";
    }
    else {
        grade = "F";
    }
    document.getElementById("result").textContent =
        name + " scored " + marks + " / 100. Grade: " + grade;
}
