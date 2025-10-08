public class Question2 {

    public static class Person implements Comparable<Person> {
        private int age;
        private String lastName, firstName;

        public Person(String firstName, String lastName, int age) {
            this.firstName = firstName;
            this.lastName = lastName;
            this.age = age;
        }

        @Override
        public int compareTo(Person other) {
            return Integer.compare(this.age, other.age);
        }

        @Override
        public String toString() {
            return firstName + " " + lastName + " (" + age + ")";
        }
    }

    public static void main(String[] args) {
        // Part 1: Compare two Person objects by age
        Person p1 = new Person("John", "Smith", 25);
        Person p2 = new Person("Jane", "Doe", 30);

        if (p1.compareTo(p2) < 0)
            System.out.println(p1 + " is younger than " + p2);
        else if (p1.compareTo(p2) > 0)
            System.out.println(p1 + " is older than " + p2);
        else
            System.out.println(p1 + " and " + p2 + " are the same age.");

        // Part 2: Check if object p is an instance of Person
        Person p = new Person("John", "Doe", 12);

        if (p instanceof Person) {
            System.out.println("p is an instance of Person");
        } else {
            System.out.println("p is NOT an instance of Person");
        }
    }
}
