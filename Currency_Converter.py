import requests

API_URL = "https://api.exchangerate-api.com/v4/latest/"

#FETCHING EXCHANGE RATES FROM API
def get_exchange_rates(base_currency):
    
    try:
        response = requests.get(f"{API_URL}{base_currency}", timeout=10)  # Set a timeout of 10 seconds
        response.raise_for_status()  # Raise an error for bad responses
        data = response.json()
        return data['rates']
    except requests.exceptions.RequestException as e:
        print(f"Error fetching exchange rates: {e}")
        return None

def convert_currency(amount, from_currency, to_currency):
    from_currency = from_currency.upper()
    to_currency = to_currency.upper()
    rates = get_exchange_rates(from_currency)
    if rates is None:
        print("Failed to retrieve exchange rates.")
        return None
    try:
         rate = rates[to_currency]  
    except KeyError as e:
       print(f"Unknown currency input: {e}")
       return None

    return amount * rate


       

def ask_currency(prompt,valid_rates):
        while True:
            currency = input(prompt).strip().upper()
            if not currency:
                print("Currency input cannot be empty. Please enter a valid currency code.")
                continue
            if currency not in valid_rates:
                print(f"Invalid currency entered: {currency}. Please enter a valid currency code.")
                continue
            return currency  
                   
            
valid_rates = get_exchange_rates("USD")
if valid_rates is None:
    print("Failed to retrieve exchange rates. Exiting the program.")
    exit(1)

while True: 
    try:
        amount = (float(input("Enter the amount to convert: ")))
        if amount <= 0:
            print("Amount cannot be negative or zero. Please enter a positive value .")
            continue    
    except ValueError:
        print("Invalid amount entered. Please enter a numeric value.")
        continue

    input_currency = ask_currency("Enter the currency to convert from (e.g., usd or eur): ", valid_rates)
    output_currency = ask_currency("Enter the currency to convert to (e.g., gbp or jpy): ", valid_rates)
    results = convert_currency(amount, input_currency, output_currency)
    if results is not None:
            print(f"{amount} {input_currency} is equal to {results:.2f} {output_currency}")
    ask_again = input("Do you want to perform another conversion? (y/n): ").strip()
    if ask_again.lower() != 'y':
        print("Thank you for using the currency converter!")
        break
