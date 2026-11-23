import java.util.Scanner;

public class Main {

    public static void main(String[] args) {

        Scanner input = new Scanner(System.in);

        try {
            System.out.print("Enter your age: ");
            int age = input.nextInt();

            AgeValidator.validateAge(age);

        } catch (CustomException e) {
            System.out.println("Validation Error: " + e.getMessage());

        } catch (Exception e) {
            System.out.println("Invalid input! Please enter a number.");

        } finally {
            input.close();
            System.out.println("Program finished.");
        }
    }
}
