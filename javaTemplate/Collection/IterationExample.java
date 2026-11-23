import java.util.ArrayList;
import java.util.HashSet;
import java.util.HashMap;

public class IterationExample {

    public static void main(String[] args) {

        // ArrayList iteration
        ArrayList<String> names = new ArrayList<>();

        names.add("Edgar");
        names.add("Brian");
        names.add("Mary");

        System.out.println("ArrayList:");

        for (String name : names) {
            System.out.println(name);
        }

        // HashSet iteration
        HashSet<String> cities = new HashSet<>();

        cities.add("Nairobi");
        cities.add("Mombasa");
        cities.add("Kisumu");

        System.out.println("\nHashSet:");

        for (String city : cities) {
            System.out.println(city);
        }

        // HashMap iteration
        HashMap<Integer, String> students = new HashMap<>();

        students.put(101, "Edgar");
        students.put(102, "Brian");
        students.put(103, "Mary");

        System.out.println("\nHashMap:");

        for (Integer id : students.keySet()) {
            System.out.println(id + " : " + students.get(id));
        }
    }
}
