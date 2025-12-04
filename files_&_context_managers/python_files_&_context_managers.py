import os

CSV_FILE = 'corona.csv'
NEW_CSV_FILE = 'new_corona.csv'
JSON_FILE = 'corona.json'
OUTPUT_FILE_NAME = 'all_texts.txt'

# 1. Write a program that generates 26 text files named A.txt, B.txt, ..., Z.txt. Inside each file write the name of the letter.
#################################################################################
def generate_text_files():
    for i in range(26):
        letter = chr(ord('A') + i)
        filename = letter + '.txt'
        with open(filename, 'w') as f:
            f.write(letter)

# 2. Write a program that reads the first n lines of a file.
#################################################################################
def read_n_lines():
    filename = input("Enter file name: ")
    n = int(input("Enter number of lines to read: "))
    with open(filename, 'r') as f:
        for i in range(n):
            line = f.readline()
            if line == '':
                break
            print(line, end='')

# 3. Write a program that will present the following statistics from corona.csv:
#################################################################################
def print_min_and_max(list :list, col_name: str):
    list_ = [int(x) for x in list]
    print(f"Min {col_name}: {min(list_)}")
    print(f"Max {col_name}: {max(list_)}")

def print_avg(list :list, col_name: str):
    list_ = [int(x) for x in list]
    print(f"Average {col_name}: {sum(list_) / len(list_)}")

def get_col(target_col :str) -> list:
    column_values = []

    with open(CSV_FILE, 'r') as file:
        lines = file.readlines()

        # Get header and determine the index of the target column
        header = lines[0].strip().split(',')
        col_index = header.index(target_col)

        # Loop through data lines and get the desired column
        for line in lines[1:]:
            values = line.strip().split(',')
            column_values.append(values[col_index])

    return column_values

def get_age_col_by_vaccinated() -> list:
    column_values = []

    is_vacc = input("Vaccinated? (Y/N): ")

    with open(CSV_FILE, 'r') as file:
        lines = file.readlines()

        header = lines[0].strip().split(',')
        age_index = header.index("Age")
        vacc_index = header.index("Is_vaccinated")

        for line in lines[1:]:
            values = line.strip().split(',')

            if values[vacc_index] == is_vacc:
                column_values.append(values[age_index])

    return column_values

def create_file_with_filtered_data():
    gender = input("Gender (M/F/Any): ")
    age_min_str = input("Min age (or Enter for any): ")
    age_max_str = input("Max age (or Enter for any): ")
    vacc = input("Vaccinated? (Y/N/Any): ")

    # Parse min/max age, or set to None if not provided
    age_min = int(age_min_str) if age_min_str.strip() else None
    age_max = int(age_max_str) if age_max_str.strip() else None

    with open(CSV_FILE, 'r') as in_file, open(NEW_CSV_FILE, 'w') as out_file:
        header = in_file.readline().strip().split(',')
        out_file.write(','.join(header) + '\n')

        for line in in_file:
            ok = True
            parts = line.strip().split(',')

            age_val = int(parts[header.index("Age")])
            gender_val = parts[header.index("gender")]
            vacc_val = parts[header.index("Is_vaccinated")]

            if gender != 'Any' and gender_val != gender:
                ok = False
            if age_min is not None and age_val < age_min:
                ok = False
            if age_max is not None and age_val > age_max:
                ok = False
            if vacc != 'Any' and vacc_val != vacc:
                ok = False

            if ok:
                out_file.write(','.join(parts) + '\n')

    print("Filtered data saved in", NEW_CSV_FILE)

# 4. Write a function to convert the corona.csv file into a JSON file.
#################################################################################S
def csv_to_json(csv_file, json_file):
    with open(csv_file, 'r') as in_file:
        header = in_file.readline().strip().split(',')
        rows = []
        for line in in_file:
            values = line.strip().split(',')
            obj = '{' + ', '.join([f"\"{header[i]}\":\"{values[i]}\"" for i in range(len(header))]) + '}'
            rows.append(obj)
    with open(json_file, 'w') as out_file:
        out_file.write('[\n' + ',\n'.join(rows) + '\n]')

# 5. Create a function that merges all text files in a directory into one file.
#################################################################################
def merge_txt_files(output_filename):
    files = [file for file in os.listdir('.') if file.endswith('.txt')]
    with open(output_filename, 'w') as out_file:
        for file in files:
            with open(file, 'r') as in_file:
                for line in in_file:
                    out_file.write(line)
                out_file.write('\n')


if __name__ == '__main__':
    # Exercise 1:
    ##############################
    generate_text_files()

    # Exercise 2:
    ##############################
    read_n_lines()

    # Exercise 3:
    ##############################
    print_min_and_max(get_age_col_by_vaccinated(), "Age")
    print_avg(get_col("Length_of_hospitalization"), "Length of hospitalization")
    create_file_with_filtered_data()

    # Exercise 4:
    ##############################
    csv_to_json(CSV_FILE, JSON_FILE)

    # Exercise 5:
    ##############################
    merge_txt_files(OUTPUT_FILE_NAME)
