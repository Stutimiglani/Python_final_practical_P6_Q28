import csv

class InvalidPhoneError(Exception):
    pass


def create_csv_files():

    data_a = [
        ["name", "phone", "tag"],
        ["priya sharma", "+91 98160-12345", "python"],
        ["RAHUL verma", "9876543210", "ml"],
        ["anu", "12345", "python"],
        ["Deepak Negi", "0 94180 55555", "data"]
    ]

    data_b = [
        ["name", "phone", "tag"],
        ["Priya Sharma", "9816012345", "ml"],
        ["kiran thakur", "7018-222-333", "python"],
        ["Rahul Verma", "+919876543210", "python"],
        ["Sanya", "5551234567", "ml"]
    ]

    for filename, data in [
        ("counsellor_a.csv", data_a),
        ("counsellor_b.csv", data_b)
    ]:
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(data)


def normalize_phone(phone):

    phone = phone.replace(" ", "").replace("-", "")

    if phone.startswith("+91"):
        phone = phone[3:]
    elif phone.startswith("0"):
        phone = phone[1:]

    if (len(phone) != 10 or
            not phone.isdigit() or
            phone[0] not in "6789"):

        raise InvalidPhoneError("Invalid phone number")

    return phone


def process_contacts():

    contacts = {}
    read_count = 0
    rejected_count = 0
    duplicate_count = 0

    with open("rejected.txt", "w") as rejected_file:

        for filename in ["counsellor_a.csv", "counsellor_b.csv"]:

            with open(filename, "r", newline="") as file:

                reader = csv.DictReader(file)

                for row in reader:

                    read_count += 1
                    name = row["name"].title()
                    tag = row["tag"].strip()

                    try:
                        phone = normalize_phone(row["phone"])

                        if phone in contacts:
                            duplicate_count += 1
                            contacts[phone]["tags"].add(tag)

                        else:
                            contacts[phone] = {
                                "name": name,
                                "phone": phone,
                                "tags": {tag}
                            }

                    except InvalidPhoneError as error:
                        rejected_count += 1
                        rejected_file.write(
                            f"{filename}: {row} - {error}\n"
                        )

    return contacts, read_count, rejected_count, duplicate_count


def export_contacts(contacts):

    sorted_contacts = sorted(
        contacts.values(),
        key=lambda contact: contact["name"]
    )

    with open("contacts_clean.csv", "w", newline="") as file:

        writer = csv.writer(file)
        writer.writerow(["name", "phone", "tags"])

        for contact in sorted_contacts:
            writer.writerow([
                contact["name"],
                contact["phone"],
                ";".join(sorted(contact["tags"]))
            ])

    return len(sorted_contacts)


def main():

    create_csv_files()

    contacts, read_count, rejected_count, duplicate_count = process_contacts()

    exported_count = export_contacts(contacts)

    print("CONTACT BOOK RESULTS")
    print("--------------------")
    print("Contacts read:", read_count)
    print("Rejected:", rejected_count)
    print("Duplicates merged:", duplicate_count)
    print("Contacts exported:", exported_count)


if __name__ == "__main__":
    main()