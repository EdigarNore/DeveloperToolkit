import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;

public class DatabaseConnection {

    private static final String URL =
            "jdbc:mysql://localhost:3306/my_database";

    private static final String USER = "your_username";

    private static final String PASSWORD = "your_password";

    public static Connection connect() {

        try {
            Connection connection = DriverManager.getConnection(
                    URL, USER, PASSWORD);

            System.out.println("Database connected successfully!");

            return connection;

        } catch (SQLException e) {

            System.out.println("Database connection failed: "
                    + e.getMessage());

            return null;
        }
    }
}
