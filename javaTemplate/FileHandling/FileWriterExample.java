import java.io.FileWriter;
import java.io.IOException;

public class FileWriterExample {

    public static void writeFile() {

        try {
            FileWriter writer = new FileWriter("notes.txt");

            writer.write("Welcome to Java File Handling!\n");
            writer.write("This is my first file.");

            writer.close();

            System.out.println("File created and written successfully.");

        } catch (IOException e) {
            System.out.println("An error occurred: " + e.getMessage());
        }
    }
}
