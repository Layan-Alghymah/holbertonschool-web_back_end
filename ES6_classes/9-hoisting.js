export default function hoisting() {
  var student = new Student();
  var teacher = new Teacher();

  return {
    student,
    teacher,
  };
}

class Student {
  constructor() {
    this.name = 'Student';
  }
}

class Teacher {
  constructor() {
    this.name = 'Teacher';
  }
}
