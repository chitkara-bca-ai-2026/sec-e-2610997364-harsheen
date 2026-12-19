let students = [
    {
        id: 1,
        name: "Aman",
        marks: 98,
        attendance: 90
    },
    {
        id: 2,
        name: "Riya",
        marks: 92,
        attendance: 95
    },
    {
        id: 3,
        name: "Karan",
        marks: 75,
        attendance: 85
    },
    {
        id: 4,
        name: "Simran",
        marks: 55,
        attendance: 70
    },
    {
        id: 5,
        name: "Arjun",
        marks: 68,
        attendance: 80
    }
];
function showRecords() {
    console.clear();
    console.log("UNIVERSITY STUDENT RECORD MANAGEMENT SYSTEM");
    let student = students.find(function(s) {
        return s.id === 3;
    });
    console.log("Student with ID 3:");
    console.log(student);
    let names = students.map(function(s) {
        return s.name;
    });
    console.log("All Student Names:");
    console.log(names);
    let passedStudents = students.filter(function(s) {
        return s.marks >= 60;
    });
    console.log("Students Scoring 60 or More:");
    console.log(passedStudents);
    console.log("Student Names and Marks:");
    students.forEach(function(s) {
        console.log(s.name + " - " + s.marks);
    });
    let totalMarks = students.reduce(function(total, s) {
        return total + s.marks;
    }, 0);
    console.log("Total Marks:");
    console.log(totalMarks);
    let averageMarks = totalMarks / students.length;
    console.log("Average Marks:");
    console.log(averageMarks);
    let rows = "";
    for (const s of students) {
        rows += "<tr><td>" + s.id + "</td><td>" + s.name + "</td><td>" +
            s.marks + "</td><td>" + s.attendance + "%</td></tr>";
    }
    document.getElementById("result").innerHTML =
        "<table><tr><th>ID</th><th>Name</th><th>Marks</th><th>Attendance</th></tr>" +
        rows + "</table><p>Average: " + averageMarks.toFixed(1) +
        " / 100</p><p>Scored 60 or above: " + passedStudents.length + "</p>";
}
