import requests
import argparse


def convert(amount, from_currency, to_currency):
    url = f"https://open.er-api.com/v6/latest/{from_currency.upper()}"
    response = requests.get(url)
    data = response.json()
    rates = data['rates']
    if to_currency.upper() not in rates:
        raise ValueError(f"Currency {to_currency} not supported.")
    converted = amount * rates[to_currency.upper()]
    return converted


def main():
    parser = argparse.ArgumentParser(description='Convert currencies using open.er-api.com')
    parser.add_argument('amount', type=float, help='Amount to convert')
    parser.add_argument('from_currency', help='Currency to convert from (e.g., USD)')
    parser.add_argument('to_currency', help='Currency to convert to (e.g., EUR)')
    args = parser.parse_args()
    result = convert(args.amount, args.from_currency, args.to_currency)
    print(f"{args.amount} {args.from_currency.upper()} = {result:.2f} {args.to_currency.upper()}")


if __name__ == '__main__':
    main()
