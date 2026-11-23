import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;

public class StudentReader {

    public void getStudents() {

        String sql = "SELECT * FROM students";

        try (Connection connection = DatabaseConnection.connect();
             PreparedStatement statement =
                     connection.prepareStatement(sql);
             ResultSet result = statement.executeQuery()) {

            while (result.next()) {

                int id = result.getInt("id");
                String name = result.getString("name");
                int age = result.getInt("age");

                System.out.println("ID: " + id);
                System.out.println("Name: " + name);
                System.out.println("Age: " + age);
                System.out.println("-------------------");
            }

        } catch (SQLException e) {
            System.out.println("Error retrieving students: "
                    + e.getMessage());
        }
    }
}
