import random
import string

def check_strength(password, length, use_complexity):
    """Analyzes the password and returns a visual strength badge."""
    if length >= 12 and use_complexity:
        return "🟢 STRONG (Excellent security)"
    elif length >= 8:
        return "🟡 MEDIUM (Good, but could be longer)"
    else:
        return "🔴 WEAK (Easy for a hacker to crack!)"

def generate_advanced_password(length, use_complexity):
    if not use_complexity:
        return "".join(random.choices(string.ascii_lowercase, k=length))
    
    # 1. Guarantee at least one character from each required set
    mandatory_chars = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]
    
    # 2. Fill the remaining length with a completely random mix
    all_pools = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation
    remaining_length = length - len(mandatory_chars)
    random_pool_chars = random.choices(all_pools, k=remaining_length)
    
    # 3. Combine both lists and shuffle them so the positions are completely random
    final_password_list = mandatory_chars + random_pool_chars
    random.shuffle(final_password_list)
    
    return "".join(final_password_list)

def main():
    print("=" * 50)
    print("    🔒 CODSUB - ADVANCED PASSWORD ENGINE v2.0    ")
    print("=" * 50)
    
    while True:
        try:
            length = int(input("👉 Enter desired password length: "))
            if length < 4:
                print("❌ For advanced security, length must be at least 4.")
                continue
            break
        except ValueError:
            print("❌ Please enter a valid number.")

    complexity_input = input("👉 Enable advanced complexity (Caps/Numbers/Symbols)? (yes/no): ").strip().lower()
    use_complexity = complexity_input in ['y', 'yes']

    # Generate using the advanced shuffling logic
    password = generate_advanced_password(length, use_complexity)
    strength = check_strength(password, length, use_complexity)

    # Output Results
    print("\n" + "─" * 50)
    print(f"🔑 Your Secure Password :  {password}")
    print(f"🛡️ Security Rating     :  {strength}")
    print("─" * 50 + "\n")

if __name__ == "__main__":
    main()