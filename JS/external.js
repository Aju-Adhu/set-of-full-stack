let stud = {
    name: "manu",
    marks: 67,
    sub: "AI"
};

console.log("stud object:", stud);
console.log(typeof(stud));

console.log("name:", stud.name);

stud.name = "pulchadi babu";
console.log("stud object after update:", stud);

stud.grade = "A+";
console.log("stud object after addition:", stud);

delete stud.sub;
console.log("stud object after deletion:", stud);
