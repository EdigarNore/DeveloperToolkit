import java.util.ArrayList;

public class ArrayListExample {

    public static void main(String[] args) {

        ArrayList<String> students = new ArrayList<>();

        // Adding students
        students.add("Edgar");
        students.add("Brian");
        students.add("Mary");

        // Displaying students
        System.out.println("Students: " + students);

        // Accessing an element
        System.out.println("First student: " + students.get(0));

        // Removing an element
        students.remove("Brian");

        // Displaying updated list
        System.out.println("Updated students: " + students);
    }
}
