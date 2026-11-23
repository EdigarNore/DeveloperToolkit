import java.util.HashMap;

public class HashMapExample {

    public static void main(String[] args) {

        HashMap<Integer, String> students = new HashMap<>();

        // Adding key-value pairs
        students.put(101, "Edgar");
        students.put(102, "Brian");
        students.put(103, "Mary");

        // Displaying all students
        System.out.println("Students: " + students);

        // Accessing a value using its key
        System.out.println("Student 101: " + students.get(101));

        // Checking if a key exists
        System.out.println("Does ID 102 exist? "
                + students.containsKey(102));

        // Removing an entry
        students.remove(103);

        System.out.println("Updated students: " + students);
    }
}
