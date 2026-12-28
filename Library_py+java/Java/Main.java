import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        LocalDate today = LocalDate.of(2026, 12, 1);
        LibraryItem[] items = { new Book("B1", "Clean Code"),
                                new Magazine("M1", "Tech Monthly"),
                                new DVD("D1", "Intro to OOP") };
        for (LibraryItem it : items) {                       // Polymorphism
            System.out.println(it.getClass().getSimpleName()
                + " due=" + today.plusDays(it.loanPeriodDays())
                + " fine(3 days)=" + it.calculateFine(3));
        }
        System.out.println("DVD fine(20 days)=" + items[2].calculateFine(20));

        Member s = new Student("Ghada");
        items[0].markBorrowed();
        s.addItem(items[0]);
        try {
            items[0].markBorrowed();
        } catch (LibraryException e) {
            System.out.println("Error: " + e.getMessage());
        }
        System.out.println("Student max=" + s.maxLoans() + ", Teacher max="
            + new Teacher("Taqwa").maxLoans());
    }
}

class LibraryException extends RuntimeException {
    LibraryException(String msg) { super(msg); }
}

abstract class LibraryItem {
    private final String itemId;
    private final String title;
    private boolean available = true;

    LibraryItem(String itemId, String title) {
        this.itemId = itemId;
        this.title = title;
    }

    public String getItemId() { return itemId; }
    public String getTitle() { return title; }
    public boolean isAvailable() { return available; }

    public void markBorrowed() {
        if (!available) throw new LibraryException(title + " is already borrowed");
        available = false;
    }
    public void markReturned() { available = true; }

    public abstract int loanPeriodDays();
    public abstract double dailyFine();

    public double calculateFine(int daysLate) {
        return Math.max(0, daysLate) * dailyFine();
    }
}

class Book extends LibraryItem {
    Book(String id, String title) { super(id, title); }
    @Override public int loanPeriodDays() { return 14; }
    @Override public double dailyFine() { return 0.50; }
}

class Magazine extends LibraryItem {
    Magazine(String id, String title) { super(id, title); }
    @Override public int loanPeriodDays() { return 7; }
    @Override public double dailyFine() { return 0.25; }
}

class DVD extends LibraryItem {
    private static final double MAX_FINE = 20.0;
    DVD(String id, String title) { super(id, title); }
    @Override public int loanPeriodDays() { return 3; }
    @Override public double dailyFine() { return 2.00; }
    @Override public double calculateFine(int daysLate) {
        return Math.min(super.calculateFine(daysLate), MAX_FINE);
    }
}

abstract class Member {
    private final String name;
    private final List<LibraryItem> borrowed = new ArrayList<>();

    Member(String name) { this.name = name; }
    public String getName() { return name; }
    public boolean canBorrow() { return borrowed.size() < maxLoans(); }
    public void addItem(LibraryItem item) {
        if (!canBorrow()) throw new LibraryException(name + " reached the loan limit");
        borrowed.add(item);
    }
    public abstract int maxLoans();
    public abstract double fineFactor();
}

class Student extends Member {
    Student(String name) { super(name); }
    @Override public int maxLoans() { return 3; }
    @Override public double fineFactor() { return 1.0; }
}

class Teacher extends Member {
    Teacher(String name) { super(name); }
    @Override public int maxLoans() { return 5; }
    @Override public double fineFactor() { return 0.5; }
}

