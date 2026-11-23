import java.sql.Connection;
import java.sql.SQLException;

public class DatabaseConnectionTest {

    public static void main(String[] args) {

        Connection connection = DatabaseConnection.connect();

        if (connection != null) {

            try {
                connection.close();

                System.out.println("Database connection closed.");

            } catch (SQLException e) {
                System.out.println("Error closing connection: "
                        + e.getMessage());
            }
        }
    }
}
