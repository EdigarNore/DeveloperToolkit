import java.util.Scanner;

public class ScannerInput  {

    public static void main(String[] args) {

        Scanner input = new Scanner(System.in);

        System.out.print("Enter your name: ");
        String name = input.nextLine();

        System.out.print("Enter your age: ");
        int age = input.nextInt();

        System.out.println("\nYour Details");
        System.out.println("Name: " + name);
        System.out.println("Age: " + age);

        input.close();
    }
}
