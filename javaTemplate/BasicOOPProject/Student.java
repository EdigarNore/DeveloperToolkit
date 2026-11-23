public class Student {

    // Attributes
    private String name;
    private int marks;

    // Constructor
    public Student(String name, int marks) {
        this.name = name;
        this.marks = marks;
    }

    // Method
    public void displayDetails() {
        System.out.println("Student Name: " + name);
        System.out.println("Student Marks: " + marks);
    }
}
