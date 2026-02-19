import java.util.Scanner;

public class GradeAnalyzer {
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        System.out.print("Enter the number of students: ");
        int numStudents = input.nextInt();

        double[] grades = new double[numStudents];
        double sum = 0;

        // Input Loop
        for (int i = 0; i < numStudents; i++) {
            System.out.print("Enter grade for student " + (i + 1) + ": ");
            grades[i] = input.nextDouble();
            sum += grades[i];
        }

        // Calculations
        double average = sum / numStudents;
        double highest = grades[0];
        double lowest = grades[0];

        for (double g : grades) {
            if (g > highest) highest = g;
            if (g < lowest) lowest = g;
        }

        // Output Results
        System.out.println("\n--- grade Analysis Results ---");
        System.out.printf("Average Score: %.2f%n", average);
        System.out.println("Highest Score: " + highest);
        System.out.println("Lowest Score:  " + lowest);
        
        System.out.println("\nGrade Breakdown:");
        for (int i = 0; i < numStudents; i++) {
            System.out.println("Student " + (i + 1) + ": " + grades[i] + " (" + getLetterGrade(grades[i]) + ")");
        }
    }

    // Helper method for grading logic
    public static String getLetterGrade(double score) {
        if (score >= 90) return "A";
        if (score >= 80) return "B";
        if (score >= 70) return "C";
        if (score >= 60) return "D";
        return "F";
    }

}
