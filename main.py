from models.student import Student
from services.savings_service import SavingsService
from payments.cash_payment import CashPayment
from payments.mobile_money import MobileMoneyPayment
from payments.bank_payment import BankPayment


def main():
    service = SavingsService()
    print("\n===== STUDENT SAVINGS GROUP MANAGEMENT SYSTEM =====")

    while True:
        print("\n1. Register student")
        print("2. Create savings group")
        print("3. Join savings group")
        print("4. Make contribution")
        print("5. View all groups")
        print("6. View group members and contributions")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                student_id = input("Student ID: ").strip()
                name = input("Full name: ").strip()
                email = input("Email: ").strip()
                student = service.register_student(student_id, name, email)
                print(f"Student registered: {student.name} ({student.student_id})")

            elif choice == "2":
                student_id = input("Your registered student ID: ").strip()
                name = input("Group name: ").strip()
                description = input("Description: ").strip()
                target = float(input("Savings target (UGX): "))
                amount = float(input("Contribution amount (UGX): "))
                frequency = input("Frequency (Weekly/Monthly): ").strip().title()
                limit = int(input("Maximum members: "))
                group = service.create_group(
                    student_id, name, description, target, amount, frequency, limit
                )
                print(f"Group created successfully. Group ID: {group.group_id}")

            elif choice == "3":
                student_id = input("Student ID: ").strip()
                group_id = int(input("Group ID: "))
                service.join_group(student_id, group_id)
                print("Student joined the group successfully.")

            elif choice == "4":
                student_id = input("Student ID: ").strip()
                group_id = int(input("Group ID: "))
                amount = float(input("Contribution amount (UGX): "))
                method_name = input("Payment method (Cash/Mobile/Bank): ").strip().lower()

                if method_name == "cash":
                    method = CashPayment()
                elif method_name == "mobile":
                    phone = input("Mobile money phone number: ").strip()
                    method = MobileMoneyPayment(phone)
                elif method_name == "bank":
                    account = input("Bank reference/account: ").strip()
                    method = BankPayment(account)
                else:
                    raise ValueError("Unsupported payment method.")

                contribution = service.make_contribution(
                    student_id, group_id, amount, method
                )
                print(
                    f"Contribution recorded. Reference: {contribution.reference}"
                )

            elif choice == "5":
                groups = service.list_groups()
                if not groups:
                    print("No savings groups have been created.")
                for group in groups:
                    print(
                        f"{group.group_id}: {group.name} | "
                        f"Target UGX {group.target:,.0f} | "
                        f"Saved UGX {group.total_saved:,.0f} | "
                        f"Members {len(group.members)}/{group.max_members}"
                    )

            elif choice == "6":
                group_id = int(input("Group ID: "))
                group = service.get_group(group_id)
                print(f"\n{group.name} — Administrator: {group.admin.name}")
                print("Members:")
                for member in group.members:
                    print(f"- {member.name} ({member.student_id})")
                print("Contributions:")
                for item in group.contributions:
                    print(
                        f"- {item.student.name}: UGX {item.amount:,.0f} "
                        f"via {item.payment_method.method_name} "
                        f"({item.reference})"
                    )
                print(f"Total saved: UGX {group.total_saved:,.0f}")

            elif choice == "0":
                print("Thank you for using the system.")
                break
            else:
                print("Invalid option. Please choose again.")

        except (ValueError, KeyError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
