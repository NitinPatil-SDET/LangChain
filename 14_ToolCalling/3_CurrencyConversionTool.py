import os
import csv
import json
import math
import requests

from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
from langchain_core.tools import tool


# ==================================================
# STEP 1: CONFIGURATION
# ==================================================

# Exact location of your .env file
ENV_PATH = Path(r"C:\Nitin\LangChain\.env")

# Load environment variables
load_dotenv(dotenv_path=ENV_PATH, override=True)

# Retrieve API key
API_KEY = os.getenv("FREECURRENCY_API_KEY")

# FreeCurrencyAPI endpoint
API_URL = "https://api.freecurrencyapi.com/v1/latest"

# Store conversion history in the same project folder
HISTORY_FILE = ENV_PATH.parent / "conversion_history.csv"

# Debugging without exposing API key
print("ENV File Exists:", ENV_PATH.is_file())
print("API Key Loaded:", bool(API_KEY))


# ==================================================
# STEP 2: CREATE LANGCHAIN CURRENCY CONVERTER TOOL
# ==================================================

@tool
def currency_converter(
    amount: float,
    from_currency: str,
    to_currency: str
) -> dict:
    """
    Convert an amount from one currency to another
    using the latest exchange rates from FreeCurrencyAPI.

    Args:
        amount: Amount to convert.
        from_currency: Source currency code, e.g. USD.
        to_currency: Target currency code, e.g. INR.

    Returns:
        Dictionary containing the conversion result or error.
    """

    try:
        if not API_KEY:
            return {
                "error": "API key not found. Check your .env file."
            }

        if not math.isfinite(amount) or amount <= 0:
            return {
                "error": "Amount must be a finite number greater than zero."
            }

        from_currency = from_currency.strip().upper()
        to_currency = to_currency.strip().upper()

        # Validate currency code format
        for currency in (from_currency, to_currency):
            if len(currency) != 3 or not currency.isascii() or not currency.isalpha():
                return {
                    "error": f"Invalid currency code: {currency}"
                }

        # Same currency conversion
        if from_currency == to_currency:
            exchange_rate = 1.0

        else:
            # API request parameters
            params = {
                "base_currency": from_currency,
                "currencies": to_currency
            }

            # API authentication
            headers = {
                "apikey": API_KEY
            }

            # Call currency API
            response = requests.get(
                API_URL,
                params=params,
                headers=headers,
                timeout=15
            )

            # Handle API errors
            if response.status_code == 401:
                return {
                    "error": "Invalid API key or unauthorized access."
                }

            if response.status_code == 422:
                return {
                    "error": "Unsupported or invalid currency code."
                }

            if response.status_code == 429:
                return {
                    "error": "API rate limit exceeded. Try again later."
                }

            response.raise_for_status()

            # Extract exchange rate
            data = response.json()

            exchange_rate = data.get(
                "data", {}
            ).get(to_currency)

            if exchange_rate is None:
                return {
                    "error": f"Exchange rate not found for {to_currency}."
                }

        exchange_rate = float(exchange_rate)

        if not math.isfinite(exchange_rate) or exchange_rate <= 0:
            return {
                "error": "Invalid exchange rate returned by API."
            }

        # Calculate conversion
        converted_amount = amount * exchange_rate

        if not math.isfinite(converted_amount):
            return {
                "error": "Converted amount is too large."
            }

        # Return result
        return {
            "from_currency": from_currency,
            "to_currency": to_currency,
            "amount": amount,
            "exchange_rate": exchange_rate,
            "converted_amount": round(converted_amount, 2)
        }

    except requests.exceptions.Timeout:
        return {
            "error": "API request timed out."
        }

    except requests.exceptions.RequestException as error:
        return {
            "error": f"Currency API request failed: {error}"
        }

    except (ValueError, TypeError, KeyError) as error:
        return {
            "error": f"Conversion failed: {error}"
        }


# ==================================================
# STEP 3: SAVE CONVERSION HISTORY
# ==================================================

def save_history(result):
    """Save successful currency conversions to a CSV file."""

    try:
        HISTORY_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        file_exists = (
            HISTORY_FILE.exists()
            and HISTORY_FILE.stat().st_size > 0
        )

        with open(
            HISTORY_FILE,
            mode="a",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            # Write header only for a new or empty file
            if not file_exists:
                writer.writerow([
                    "Date",
                    "Time",
                    "From Currency",
                    "To Currency",
                    "Amount",
                    "Exchange Rate",
                    "Converted Amount"
                ])

            now = datetime.now()

            writer.writerow([
                now.strftime("%Y-%m-%d"),
                now.strftime("%H:%M:%S"),
                result["from_currency"],
                result["to_currency"],
                result["amount"],
                result["exchange_rate"],
                result["converted_amount"]
            ])

        print("\nConversion saved to history successfully!")

    except OSError as error:
        print(f"\nUnable to save conversion history: {error}")


# ==================================================
# STEP 4: VIEW CONVERSION HISTORY
# ==================================================

def view_history():
    """Display previously saved currency conversions."""

    if not HISTORY_FILE.exists():
        print("\nNo conversion history available.")
        return

    print("\n========== CONVERSION HISTORY ==========\n")

    try:
        with open(
            HISTORY_FILE,
            mode="r",
            encoding="utf-8",
            newline=""
        ) as file:

            reader = csv.DictReader(file)
            rows = list(reader)

        if not rows:
            print("No conversion history available.")
            return

        for index, row in enumerate(rows, start=1):

            print(f"Conversion #{index}")
            print(f"Date: {row['Date']}")
            print(f"Time: {row['Time']}")

            print(
                f"Conversion: {row['From Currency']} "
                f"to {row['To Currency']}"
            )

            print(f"Amount: {row['Amount']}")
            print(f"Exchange Rate: {row['Exchange Rate']}")
            print(f"Converted Amount: {row['Converted Amount']}")
            print("-" * 40)

    except (OSError, csv.Error, KeyError) as error:
        print(f"\nUnable to read conversion history: {error}")


# ==================================================
# STEP 5: GET USER INPUT AND CONVERT
# ==================================================

def convert_currency():
    """Ask user for currencies and amount, then convert."""

    print("\n========== CURRENCY CONVERTER ==========")

    from_currency = input(
        "Enter FROM currency (USD, INR, EUR): "
    ).strip().upper()

    to_currency = input(
        "Enter TO currency (INR, USD, GBP): "
    ).strip().upper()

    # Validate currency codes
    for currency in (from_currency, to_currency):
        if (
            len(currency) != 3
            or not currency.isascii()
            or not currency.isalpha()
        ):
            print("\nPlease enter valid 3-letter currency codes.")
            return

    # Get amount
    try:
        amount = float(
            input("Enter amount to convert: ")
        )

        if not math.isfinite(amount) or amount <= 0:
            print("\nAmount must be a finite number greater than zero.")
            return

    except ValueError:
        print("\nInvalid amount. Please enter a valid number.")
        return

    print("\nConverting currency...")

    # Invoke LangChain tool
    result = currency_converter.invoke({
        "amount": amount,
        "from_currency": from_currency,
        "to_currency": to_currency
    })

    # Handle serialized tool response if necessary
    if isinstance(result, str):
        try:
            result = json.loads(result)

        except json.JSONDecodeError:
            print("\nUnexpected tool response:", result)
            return

    if not isinstance(result, dict):
        print("\nUnexpected tool response format.")
        return

    # Handle conversion errors
    if "error" in result:
        print("\nError:", result["error"])
        return

    # Display conversion result
    print("\n========== CONVERSION RESULT ==========")

    print(
        f"{result['amount']:.2f} "
        f"{result['from_currency']} = "
        f"{result['converted_amount']:.2f} "
        f"{result['to_currency']}"
    )

    print(f"Exchange Rate: {result['exchange_rate']}")

    # Save conversion history
    save_history(result)


# ==================================================
# STEP 6: MAIN APPLICATION MENU
# ==================================================

def main():
    """Run interactive currency converter application."""

    if not API_KEY:
        print("\nERROR: FreeCurrencyAPI key is missing.")
        print(f"Check your environment file: {ENV_PATH}")
        print("Expected variable: FREECURRENCY_API_KEY")
        return

    while True:

        print("\n====================================")
        print("       CURRENCY CONVERTER TOOL")
        print("====================================")

        print("1. Convert Currency")
        print("2. View Conversion History")
        print("3. Exit")

        choice = input(
            "\nEnter your choice (1-3): "
        ).strip()

        if choice == "1":
            convert_currency()

        elif choice == "2":
            view_history()

        elif choice == "3":
            print("\nThank you for using Currency Converter!")
            break

        else:
            print("\nInvalid choice. Please select 1, 2, or 3.")


# ==================================================
# STEP 7: RUN APPLICATION
# ==================================================

if __name__ == "__main__":
    main()
