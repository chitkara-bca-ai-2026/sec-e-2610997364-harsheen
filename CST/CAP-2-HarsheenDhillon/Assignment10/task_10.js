document.getElementById("studentForm").addEventListener(
    "submit", function(event) {
        event.preventDefault();
        if (!confirm("Calculate this report?")) return;
        let name = document.getElementById("studentName").value.trim();
        if (!name) return alert("Enter a name.");
        let studentID = Number(
            document.getElementById("studentID").value
        );
        let course = document.getElementById("course").value;
        let gender = document.querySelector(
            'input[name="gender"]:checked'
        ).value;
        let selectedSubjects = document.querySelectorAll(
            'input[name="subject"]:checked'
        );
        let subjects = [];
        selectedSubjects.forEach(function(item) {
            subjects.push(item.value);
        });
        let python = Number(
            document.getElementById("pythonMarks").value
        );
        let mathematics = Number(
            document.getElementById("mathMarks").value
        );
        let computerScience = Number(
            document.getElementById("csMarks").value
        );
        if (
            document.getElementById("pythonMarks").value === "" ||
            document.getElementById("mathMarks").value === "" ||
            document.getElementById("csMarks").value === "" ||
            python < 0 || python > 100 ||
            mathematics < 0 || mathematics > 100 ||
            computerScience < 0 || computerScience > 100
        ) {
            document.getElementById("result").style.display = "block";
            document.getElementById("report").innerHTML =
                "<p class='error'>Error: Marks must be between 0 and 100 in all subjects.</p>";
            return;
        }
        if (subjects.length !== 3) {
            alert("Please select all three subjects.");
            return;
        }
        let total = python + mathematics + computerScience;
        let average = total / 3;
        let passed =
            python >= 40 &&
            mathematics >= 40 &&
            computerScience >= 40;
        let grade;
        if (average >= 90) {
            grade = "A+";
        }
        else if (average >= 80) {
            grade = "A";
        }
        else if (average >= 70) {
            grade = "B";
        }
        else if (average >= 60) {
            grade = "C";
        }
        else if (average >= 40) {
            grade = "D";
        }
        else {
            grade = "F";
        }
        let semesterResult = passed
            ? "Eligible for Next Semester"
            : "Not Eligible for Next Semester";
        document.getElementById("result").style.display = "block";
        document.getElementById("report").innerHTML =
            "<p><b>Student Name:</b> " + name.replaceAll("&", "&amp;").replaceAll("<", "&lt;") + "</p>" +
            "<p><b>Student ID:</b> " + studentID + "</p>" +
            "<p><b>Course:</b> " + course + "</p>" +
            "<p><b>Gender:</b> " + gender + "</p>" +
            "<p><b>Selected Subjects:</b> " +
            subjects.join(", ") + "</p>" +
            "<p><b>Python Marks:</b> " + python + "</p>" +
            "<p><b>Mathematics Marks:</b> " +
            mathematics + "</p>" +
            "<p><b>Computer Science Marks:</b> " +
            computerScience + "</p>" +
            "<p><b>Total Marks:</b> " + total + " / 300</p>" +
            "<p><b>Average Marks:</b> " +
            average.toFixed(2) + "%</p>" +
            "<p><b>Grade:</b> " + grade + "</p>" +
            "<p class='success'><b>Result:</b> " +
            (passed ? "PASS" : "FAIL") + "</p>" +
            "<p><b>Semester Status:</b> " +
            semesterResult + "</p>";
    }
);
