import java.util.HashSet;

public class HashSetExample {

    public static void main(String[] args) {

        HashSet<String> students = new HashSet<>();

        // Adding students
        students.add("Edgar");
        students.add("Brian");
        students.add("Mary");
        students.add("Edgar");

        // Displaying students
        System.out.println("Students: " + students);

        // Checking if a student exists
        System.out.println("Is Brian registered? "
                + students.contains("Brian"));

        // Removing a student
        students.remove("Mary");

        System.out.println("Updated students: " + students);
    }
}
