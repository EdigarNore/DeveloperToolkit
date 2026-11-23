public class AgeValidator {

    public static void validateAge(int age) throws CustomException {

        if (age < 18) {
            throw new CustomException("Age must be 18 or above.");
        }

        System.out.println("Age accepted!");
    }
}
