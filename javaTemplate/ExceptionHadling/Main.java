import java.util.Scanner;

public class Main {

    public static void main(String[] args) {

        Scanner input = new Scanner(System.in);

        try {
            System.out.print("Enter a number: ");
            int number = input.nextInt();

            System.out.println("Your number is: " + number);

        } catch (Exception e) {
            System.out.println("Invalid input! Please enter a number.");

        } finally {
            input.close();
            System.out.println("Program finished.");
        }
    }
}
