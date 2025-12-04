from argparse import ArgumentParser
from hashlib import sha1, sha256

######################################## Constants ########################################

ALGORITHMS = {
    "sha1": sha1,
    "sha256": sha256,
}

CHARSETS = {
    "lowercase": "abcdefghijklmnopqrstuvwxyz",
    "digits": "0123456789",
    "uppercase": "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
    "alphanumeric": "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
}

######################################## Utility functions ########################################

def get_arguments() -> ArgumentParser  :
    """Parses command-line arguments.

    Returns:
        Namespace: Parsed command-line arguments.
    """
    parser = ArgumentParser(description="Brute-force hash cracker.")
    parser.add_argument("--hash", type=str, required=True, help="The hash to crack.")
    parser.add_argument("--algorithm", type=str, required=True, choices=["sha1", "sha256"], help="The hashing algorithm used.")
    parser.add_argument("--wordlist", type=str, required=True, help="Path to the wordlist file.")
    parser.add_argument("--length", type=int, required=True, help="The length of the password.")
    parser.add_argument("--charset", type=str, required=True, choices=["lowercase", "digits", "uppercase", "alphanumeric"], help="Character set to use for brute-forcing.")

    return parser.parse_args()

def open_wordlist(file_path: str) -> list:
    """Opens and reads a wordlist file.

    Args:
        file_path (str): Path to the wordlist file.
    Returns:
        list: List of words from the wordlist.
    """
    with open(file_path, "r") as file:
        return [line.strip() for line in file.readlines()]

def generate_hash(password: str, algorithm: str) -> str:
    """Generates a hash for a given password using the specified algorithm.

    Args:
        password (str): The password to hash.
        algorithm (str): The hashing algorithm to use.

    Returns:
        str: The generated hash in hexadecimal format.
    """
    hash_func = ALGORITHMS.get(algorithm)
    if not hash_func:
        raise ValueError(f"Unsupported algorithm: {algorithm}")
    return hash_func(password.encode()).hexdigest()

def commpaire_hashes(target_hash: str, wordlist_hash: str) -> bool:
    """Compares two hashes.

    Args:
        target_hash (str): The target hash to crack.
        wordlist_hash (str): The hash generated from the wordlist.

    Returns:
        bool: True if hashes match, False otherwise.
    """
    return target_hash == wordlist_hash

def set_time(start: float, end: float) -> float:
    """Calculates the elapsed time between start and end.

    Args:
        start (float): Start time.
        end (float): End time.

    Returns:
        float: Elapsed time.
    """
    return end - start

######################################## Password filtering functions ########################################

def length_checker(passwords: list, length: int) -> list:
    """Filters passwords based on the specified length.

    Args:
        passwords (list): List of passwords to filter.
        length (int): Desired password length.

    Returns:
        list: List of passwords that match the specified length.
    """
    return [pwd for pwd in passwords if len(pwd) == length]

def charset_checker(passwords: list, charset: str) -> list:
    """Filters passwords based on the specified character set.
    Args:
        passwords (list): List of passwords to filter.
        charset (str): Character set to validate against.
    Returns:
        list: List of passwords that conform to the specified character set.
    """
    valid_chars = CHARSETS.get(charset)
    if not valid_chars:
        raise ValueError(f"Unsupported charset: {charset}")
    return [pwd for pwd in passwords if all(char in valid_chars for char in pwd)]

######################################## Main function ########################################

def main():
    args = get_arguments()
    wordlist = open_wordlist(args.wordlist)
    filtered_by_length = length_checker(wordlist, args.length)
    filtered_passwords = charset_checker(filtered_by_length, args.charset)

    print("Starting brute-force attack...")
    print(f"Total passwords to try: {len(wordlist)}\n")
    start_time = __import__('time').time()

    for password in filtered_passwords:
        generated_hash = generate_hash(password, args.algorithm)
        if commpaire_hashes(args.hash, generated_hash):
            end_time = __import__('time').time()
            elapsed_time = set_time(start_time, end_time)
            print(f"Time taken: {elapsed_time:.2f} seconds")
            print(f"Password found: {password}")
            return

    print("Password not found.")

if __name__ == "__main__":
    main()

