import java.sql.Connection;
import java.sql.SQLException;

public class DatabaseConnectionTest {

    public static void main(String[] args) {

        try (Connection connection = DatabaseConnection.connect()) {

            System.out.println("Database connection test successful!");

        } catch (SQLException e) {

            System.out.println("Database connection failed: "
                    + e.getMessage());
        }
    }
}
