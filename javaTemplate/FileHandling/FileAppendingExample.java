import java.io.FileWriter;
import java.io.IOException;

public class FileAppendExample {

    public static void appendFile() {

        try {
            FileWriter writer = new FileWriter("notes.txt", true);

            writer.write("\nThis is additional information.");
            writer.close();

            System.out.println("Information appended successfully.");

        } catch (IOException e) {
            System.out.println("Could not append to file: " + e.getMessage());
        }
    }
}
