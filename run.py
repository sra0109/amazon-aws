import argparse

def combined_args(args):
    combined = f"ScanType: {args.scan_type}, Email: {args.email}, TeamName: {args.team_name}"
    return combined

def main():
    parser = argparse.ArgumentParser(description="Combine scan type, email, and team name into a single string.")
    parser.add_argument("--scan_type", required=True, help="Type of scan")
    parser.add_argument("--email", required=True, help="Email address")
    parser.add_argument("--team_name", required=True, help="Team name")

    args = parser.parse_args()

    combined = combined_args(args)
    print(combined)

if __name__ == "__main__":
    main()
